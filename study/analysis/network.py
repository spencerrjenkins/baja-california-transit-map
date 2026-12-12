"""Multimodal frequency-based routing engine (walk + hail-anywhere transit).

Tijuana's concessioned services (taxis de ruta, calafias, buses) board and
alight anywhere along the route ("hail anywhere"); there are no published
timetables. We therefore model each route as a chain of virtual boarding
points every ``spacing`` meters along its geometry, each snapped to the walk
network. Lines with fixed stations (cable car, rail, BRT) instead board only
at their stations. Boarding costs half the headway (random-arrival expected
wait, capped) plus a boarding penalty. Riding costs distance / commercial speed.

Fares: there is no fare integration in Tijuana, so by default every boarding
pays the full fare (converted to minutes by the value of time in the
generalized-cost weighting). The optional ``transfer_discount`` builds a
two-layer graph (layer 0 = nothing paid yet, layer 1 = a fare already paid on
this trip) so that second and later boardings pay (1 - discount) x fare.

Two weightings are carried on the same topology:
  * time  - minutes (walk + wait + in-vehicle + boarding penalty)
  * gcost - generalized minutes = time + fare / VOT per boarding

All graphs are scipy CSR matrices; shortest paths use Dijkstra with a cutoff.
"""
from __future__ import annotations

from dataclasses import dataclass

import geopandas as gpd
import numpy as np
import pandas as pd
import shapely
from scipy import sparse
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
from shapely.geometry import LineString

from config import PROC, RAW, CRS_METRIC


@dataclass
class Line:
    line_id: str
    geometry: object           # shapely (Multi)LineString in metric CRS
    headway_min: float
    speed_kmh: float
    fare_mxn: float
    service_class: str
    bidirectional: bool = True
    stations: list | None = None   # distances (m) along geometry; None = hail anywhere


def load_street(bc_only: bool = True):
    G = np.load(PROC / "street_graph.npz", allow_pickle=True)
    nodes = pd.read_parquet(PROC / "street_nodes.parquet")
    keep = np.ones(len(nodes), bool)
    cache = PROC / "street_keep_bc.npy"
    if bc_only and cache.exists():
        return G, nodes, np.load(cache)
    if bc_only:
        # Pedestrians cannot walk through the US side; remove US nodes. The
        # border line is approximated by the BC state polygon.
        bc = gpd.read_file(RAW / "inegi" / "mg" / "conjunto_de_datos" / "02ent.shp").to_crs(CRS_METRIC).geometry.union_all()
        keep = shapely.contains_xy(bc.buffer(5), nodes.x.values, nodes.y.values)
        np.save(cache, keep)
    return G, nodes, keep


def _parts(geom):
    return [geom] if isinstance(geom, LineString) else list(getattr(geom, "geoms", []))


class Network:
    """Holds the walk graph plus any number of transit lines."""

    def __init__(self, A: dict, spacing: float = 250.0, snap_max: float = 150.0):
        self.A = A
        self.spacing = spacing
        self.snap_max = snap_max
        G, nodes, keep = load_street()
        self.nodes = nodes
        self.keep = keep
        u, v = G["u"], G["v"]
        m = G["walk_ok"] & keep[u] & keep[v]
        self.walk_u, self.walk_v = u[m], v[m]
        self.walk_tf, self.walk_tb = G["t_walk_fwd"][m] / 60.0, G["t_walk_bwd"][m] / 60.0  # minutes
        dm = G["drive_ok"] & keep[u] & keep[v]
        self.drive = (u[dm], v[dm], G["t_drive"][dm] / 60.0, G["oneway"][dm])
        self.n_street = len(nodes)
        walk_nodes = np.unique(np.concatenate([self.walk_u, self.walk_v]))
        self.walk_nodes = walk_nodes
        self.tree = cKDTree(np.c_[nodes.x.values[walk_nodes], nodes.y.values[walk_nodes]])
        self.lines: list[Line] = []
        self.layers = 1

    # ---------------------------------------------------------------- utils
    def snap(self, xy: np.ndarray, max_d: float | None = None):
        d, i = self.tree.query(xy)
        idx = self.walk_nodes[i]
        if max_d is not None:
            idx = np.where(d <= max_d, idx, -1)
        return idx, d

    def add_line(self, line: Line):
        line.geometry = shapely.force_2d(line.geometry)
        self.lines.append(line)

    def boarding_points(self, L: Line):
        """Yield (part_geometry, distances) for each part of a line."""
        for geom in _parts(L.geometry):
            if geom.length < 2:
                continue
            if L.stations is not None:
                dists = np.array(sorted(s for s in L.stations if 0 <= s <= geom.length + 1))
                if len(dists) < 2:
                    continue
            else:
                if geom.length < self.spacing:
                    continue
                k = int(geom.length // self.spacing) + 1
                dists = np.linspace(0, geom.length, k)
            yield geom, dists

    # ---------------------------------------------------------------- build
    def build(self, vot_mxn_per_hour: float, board_penalty_min: float, max_wait_min: float,
              exclude_classes=(), transfer_discount: float | None = None):
        ns = self.n_street
        self.layers = 2 if transfer_discount is not None else 1
        rows, cols, tt = [], [], []
        for layer in range(self.layers):
            off = layer * ns
            rows += [self.walk_u + off, self.walk_v + off]
            cols += [self.walk_v + off, self.walk_u + off]
            tt += [self.walk_tf, self.walk_tb]
        n = ns * self.layers
        route_line = []
        brow, bcol, bt, bg = [], [], [], []
        for li, L in enumerate(self.lines):
            if L.service_class in exclude_classes:
                continue
            for geom, dists in self.boarding_points(L):
                k = len(dists)
                pts = np.array([geom.interpolate(d).coords[0] for d in dists])
                snap, _ = self.snap(pts, self.snap_max if L.stations is None else 400.0)
                ok = snap >= 0
                if ok.sum() < 2:
                    continue
                ids = np.arange(n, n + k)
                n += k
                route_line.extend([li] * k)
                ride = np.diff(dists) / (L.speed_kmh / 3.6) / 60.0
                brow += list(ids[:-1]); bcol += list(ids[1:]); bt += list(ride); bg += list(ride)
                if L.bidirectional:
                    brow += list(ids[1:]); bcol += list(ids[:-1]); bt += list(ride); bg += list(ride)
                wait = min(L.headway_min / 2.0, max_wait_min)
                fare_min = L.fare_mxn / vot_mxn_per_hour * 60.0
                bw = wait + board_penalty_min
                s, r = snap[ok], ids[ok]
                # first boarding (layer 0): full fare
                brow += list(s); bcol += list(r); bt += [bw] * len(s); bg += [bw + fare_min] * len(s)
                if self.layers == 2:
                    # subsequent boardings (layer 1): discounted fare; alight into layer 1
                    brow += list(s + ns); bcol += list(r); bt += [bw] * len(s); bg += [bw + fare_min * (1 - transfer_discount)] * len(s)
                    brow += list(r); bcol += list(s + ns)
                else:
                    brow += list(r); bcol += list(s)
                bt += [0.0] * len(s); bg += [0.0] * len(s)
        self.n = n
        self.route_node_line = np.array(route_line, dtype=np.int64)
        self.route_offset = ns * self.layers
        R = np.concatenate(rows + [np.array(brow, dtype=np.int64)])
        C = np.concatenate(cols + [np.array(bcol, dtype=np.int64)])
        Wt = np.maximum(np.concatenate(tt + [np.array(bt, dtype=float)]), 1e-4)
        Wg = np.maximum(np.concatenate(tt + [np.array(bg, dtype=float)]), 1e-4)
        self.Mt = sparse.csr_matrix((Wt, (R, C)), shape=(n, n))
        self.Mg = sparse.csr_matrix((Wg, (R, C)), shape=(n, n))
        wr = np.concatenate([self.walk_u, self.walk_v]); wc = np.concatenate([self.walk_v, self.walk_u])
        self.Mwalk = sparse.csr_matrix((np.maximum(np.concatenate([self.walk_tf, self.walk_tb]), 1e-4), (wr, wc)), shape=(ns, ns))
        du, dv, dt, ow = self.drive
        dr = np.concatenate([du, dv[~ow]]); dc = np.concatenate([dv, du[~ow]]); dw = np.concatenate([dt, dt[~ow]])
        self.Mdrive = sparse.csr_matrix((np.maximum(dw, 1e-4), (dr, dc)), shape=(ns, ns))
        return self

    # ---------------------------------------------------------------- query
    def sssp(self, origins: np.ndarray, weight: str = "time", limit: float = 120.0):
        """Costs from origins to every street node (min over fare layers)."""
        M = {"time": self.Mt, "gcost": self.Mg, "walk": self.Mwalk, "drive": self.Mdrive}[weight]
        D = dijkstra(M, directed=True, indices=origins, limit=limit)
        ns = self.n_street
        if weight in ("time", "gcost") and self.layers == 2:
            return np.minimum(D[:, :ns], D[:, ns:2 * ns])
        return D[:, :ns]

    def walk_time_to_nearest_line(self, classes=None, limit: float = 60.0):
        """Minutes of walking from every street node to the nearest boarding
        point of any line (optionally restricted to service classes). Uses the
        reversed graph so that uphill walking toward the stop is respected."""
        targets = []
        for L in self.lines:
            if classes is not None and L.service_class not in classes:
                continue
            for geom, dists in self.boarding_points(L):
                pts = np.array([geom.interpolate(d).coords[0] for d in dists])
                s, _ = self.snap(pts, self.snap_max)
                targets.extend(s[s >= 0].tolist())
        targets = np.unique(targets)
        if len(targets) == 0:
            return np.full(self.n_street, np.inf)
        WT = self.Mwalk.T.tocsr()
        return dijkstra(WT, directed=True, indices=targets, limit=limit, min_only=True)
