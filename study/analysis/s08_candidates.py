"""Step 8 - Algorithmic generation of expansion candidates.

No alignment in this study is drawn by hand. Five generators, each fully
specified by the parameters in assumptions.json["candidates"]:

G1 Trunk corridors (demand-driven). Districts = population+jobs-weighted
   k-means of tract points. District-to-district transit-segment flows come from
   the calibrated gravity model (mean of scenarios L and U). For the top district
   pairs, the arterial-preferring shortest street path is a candidate alignment,
   scored by the modeled demand it can serve (both trip ends within the
   catchment, separated by >= 2 km along the path) per km. A greedy
   non-overlap filter keeps the best non-redundant corridors (Baaj and
   Mahmassani-style candidate route generation).
G2 Coverage feeders (gap-driven). Blocks more than T minutes' terrain-aware walk
   from any route under BOTH supply scenarios are robust gaps. DBSCAN clusters
   them; each cluster with population >= P gets a feeder from its farthest
   populated block, through the cluster, to the nearest frequent documented
   service by street.
G3 Aerial cable (terrain-driven). Clusters of populated, marginalized blocks with
   high walk times and a steep or circuitous approach are linked in a straight
   line (cableways cannot turn without an angle station) to the nearest point on
   a frequent documented line, subject to length and vertical-gain rules.
G4 Rail on the existing Tijuana-Tecate freight track. The OSM railway is
   extracted; stations are placed greedily at local maxima of population within
   1 km with a minimum spacing.
G5 Fare integration (policy). A discount on second and later boardings within a
   trip, applied network-wide.

Outputs: data/processed/candidates.gpkg, results/candidates.json
"""
from __future__ import annotations

import geopandas as gpd
import numpy as np
import osmium
import pandas as pd
import rasterio
from pyproj import Transformer
from scipy.sparse.csgraph import dijkstra
from shapely.geometry import LineString, Point
from shapely.ops import linemerge, nearest_points
from sklearn.cluster import DBSCAN, KMeans

from config import PROC, RAW, RESULTS, CRS_METRIC, SEED, load_assumptions, save_json
from network import load_street


def street_drive_graph(arterial_bias: float):
    """Drive graph where minor streets are penalized so paths follow arterials."""
    from scipy import sparse
    G, nodes, keep = load_street()
    u, v, t, ow, hw = G["u"], G["v"], G["t_drive"] / 60.0, G["oneway"], G["hwclass"]
    m = G["drive_ok"] & keep[u] & keep[v]
    minor = np.isin(hw, ["residential", "living_street", "service", "unclassified", "road"])
    w = np.where(minor, t * arterial_bias, t)
    u, v, w, ow = u[m], v[m], w[m], ow[m]
    # Transit corridors are two-way services: ignore one-way restrictions for
    # alignment search (couplets are within the catchment tolerance).
    R = np.concatenate([u, v]); C = np.concatenate([v, u]); W = np.concatenate([w, w])
    M = sparse.csr_matrix((np.maximum(W, 1e-4), (R, C)), shape=(len(nodes), len(nodes)))
    dn = np.unique(np.concatenate([u, v]))
    return M, nodes, dn


def path_nodes(pred, target):
    seq = []
    v = target
    while v >= 0:
        seq.append(v)
        v = pred[v]
    return seq[::-1]


def line_from_nodes(nodes, seq):
    return LineString(np.c_[nodes.x.values[seq], nodes.y.values[seq]])


def g1_corridors(C, zones, T, M, nodes, dn, docs):
    from scipy.spatial import cKDTree
    km = KMeans(n_clusters=C["k_districts"], n_init=10, random_state=SEED)
    X = np.c_[zones.px, zones.py]
    wts = zones.POBTOT.fillna(0).values + zones.jobs.values
    lab = km.fit_predict(X, sample_weight=wts)
    K = C["k_districts"]
    F = np.zeros((K, K))
    for a in range(K):
        ia = lab == a
        F[a] = np.bincount(lab, weights=T[ia].sum(axis=0), minlength=K)
    F = F + F.T
    np.fill_diagonal(F, 0)
    cent = np.array([np.average(X[lab == a], axis=0, weights=np.maximum(wts[lab == a], 1)) for a in range(K)])
    tree = cKDTree(np.c_[nodes.x.values[dn], nodes.y.values[dn]])
    _, ci = tree.query(cent)
    cnode = dn[ci]
    pairs = []
    iu = np.triu_indices(K, 1)
    order = np.argsort(-F[iu])
    for o in order[: C["top_pairs"]]:
        a, b = iu[0][o], iu[1][o]
        dist = np.hypot(*(cent[a] - cent[b]))
        if C["min_len_km"] * 1000 <= dist <= C["max_len_km"] * 1000:
            pairs.append((a, b, F[a, b]))
    srcs = np.unique([p[0] for p in pairs])
    D, P = dijkstra(M, directed=True, indices=cnode[srcs], return_predecessors=True)
    srow = {s: i for i, s in enumerate(srcs)}
    zpts = gpd.GeoSeries(gpd.points_from_xy(zones.px, zones.py), crs=CRS_METRIC)
    cands = []
    for a, b, f in pairs:
        seq = path_nodes(P[srow[a]], cnode[b])
        if len(seq) < 3:
            continue
        geom = line_from_nodes(nodes, seq).simplify(10)
        buf = geom.buffer(C["catchment_m"])
        inside = zpts.within(buf).values
        idx = np.where(inside)[0]
        pos = np.array([geom.project(zpts.iloc[i]) for i in idx])
        sub = T[np.ix_(idx, idx)]
        sep = np.abs(pos[:, None] - pos[None, :]) >= 2000
        served = float((sub * sep).sum())
        L = geom.length / 1000
        cands.append(dict(kind="corridor", a=int(a), b=int(b), district_flow=float(f), served=served, length_km=L,
                          score=served / L, geometry=geom))
    cands.sort(key=lambda c: -c["score"])
    chosen = []
    existing = [g for g, cls in zip(docs.geometry, docs.service_class) if cls in ("corridor_bus", "trunk")]
    for c in cands:
        g = c["geometry"]
        others = [x["geometry"] for x in chosen] + existing
        overl = max([g.intersection(o.buffer(C["overlap_buffer_m"])).length / g.length for o in others] + [0])
        if overl < C["max_overlap"]:
            c["overlap_with_selected"] = overl
            chosen.append(c)
        if len(chosen) >= C["max_corridors"]:
            break
    for i, c in enumerate(chosen, 1):
        c["cand_id"] = f"G1-{i:02d}"
    return chosen, lab


def frequent_targets(docs, nodes, dn, classes, max_headway):
    from scipy.spatial import cKDTree
    tree = cKDTree(np.c_[nodes.x.values[dn], nodes.y.values[dn]])
    pts = []
    for g, cls, h in zip(docs.geometry, docs.service_class, docs.headway_min):
        if cls in classes and h <= max_headway:
            for part in ([g] if g.geom_type == "LineString" else g.geoms):
                for d in np.arange(0, part.length, 250):
                    pts.append(part.interpolate(d).coords[0][:2])
    _, i = tree.query(np.array(pts))
    return np.unique(dn[i])


def g2_feeders(C, blocks, docs, M, nodes, dn, zones):
    gap = blocks[(blocks.walk_min_L > C["gap_walk_min"]) & (blocks.walk_min_U > C["gap_walk_min"]) & (blocks["pop"] > 0)].copy()
    lab = DBSCAN(eps=C["dbscan_eps_m"], min_samples=1).fit_predict(np.c_[gap.x, gap.y])
    gap["cl"] = lab
    pops = gap.groupby("cl")["pop"].sum()
    keep = pops[pops >= C["min_cluster_pop"]].sort_values(ascending=False).head(C["max_feeders"]).index
    targets = frequent_targets(docs, nodes, dn, {"route_taxi", "microbus", "bus", "corridor_bus", "trunk"}, C["target_max_headway"])
    # Reverse search from all targets: nearest target for every node.
    MT = M.T.tocsr()
    D, P, S = dijkstra(MT, directed=True, indices=targets, min_only=True, return_predecessors=True)
    from scipy.spatial import cKDTree
    tree = cKDTree(np.c_[nodes.x.values[dn], nodes.y.values[dn]])
    out = []
    for i, cl in enumerate(keep, 1):
        g = gap[gap.cl == cl]
        _, bi = tree.query(np.c_[g.x, g.y])
        bn = dn[bi]
        dd = D[bn]
        if not np.isfinite(dd).any():
            continue
        far = bn[np.nanargmax(np.where(np.isfinite(dd), dd, -1))]
        # path from far block to nearest target in reversed graph: follow predecessors
        seq = []
        v = far
        while v >= 0 and len(seq) < 100000:
            seq.append(v)
            v = P[v]
        if len(seq) < 3:
            continue
        geom = line_from_nodes(nodes, seq).simplify(10)
        if geom.length < 800:
            continue
        cent = (np.average(g.x, weights=g["pop"]), np.average(g.y, weights=g["pop"]))
        ageb = g.AGEB.value_counts().index[0]
        out.append(dict(kind="feeder", cand_id=f"G2-{i:02d}", cluster_pop=float(g["pop"].sum()), n_blocks=int(len(g)),
                        mean_walk_min_L=float(np.average(np.minimum(g.walk_min_L, 60), weights=g["pop"])), length_km=geom.length / 1000,
                        main_ageb=ageb, cx=cent[0], cy=cent[1], geometry=geom))
    return out


def dem_sampler():
    srcs = [rasterio.open(p) for p in sorted((RAW / "dem").glob("*.tif"))]
    tr = Transformer.from_crs(CRS_METRIC, "EPSG:4326", always_xy=True)

    def z(x, y):
        lon, lat = tr.transform(np.atleast_1d(x), np.atleast_1d(y))
        out = np.full(len(lon), np.nan)
        for s in srcs:
            b = s.bounds
            m = (lon >= b.left) & (lon < b.right) & (lat > b.bottom) & (lat <= b.top)
            if m.any():
                out[m] = [v[0] for v in s.sample(zip(lon[m], lat[m]))]
        return out
    return z


def g3_cable(C, blocks, docs, zones):
    z = dem_sampler()
    marg = zones.set_index("CVEGEO").marg
    b = blocks[(blocks["pop"] > 0)].copy()
    b["marg"] = b.AGEB.map(marg)
    b["z"] = z(b.x.values, b.y.values)
    thr = np.nanquantile(zones.marg, C["marg_quantile"])
    seed = b[(b.walk_min_L > C["seed_walk_min"]) & (b.marg >= thr)]
    lab = DBSCAN(eps=C["dbscan_eps_m"], min_samples=1).fit_predict(np.c_[seed.x, seed.y])
    seed = seed.assign(cl=lab)
    pops = seed.groupby("cl")["pop"].sum()
    keep = pops[pops >= C["min_cluster_pop"]].sort_values(ascending=False).index
    hi = docs[docs.service_class.isin(["corridor_bus", "trunk", "bus", "microbus", "route_taxi"]) & (docs.headway_min <= C["target_max_headway"])]
    hiu = hi.geometry.union_all()
    out = []
    for cl in keep:
        g = seed[seed.cl == cl]
        top = Point(np.average(g.x, weights=g["pop"]), np.average(g.y, weights=g["pop"]))
        bot = nearest_points(top, hiu)[1]
        L = top.distance(bot)
        if not (C["min_len_m"] <= L <= C["max_len_m"]):
            continue
        dz = float(z(top.x, top.y)[0] - z(bot.x, bot.y)[0])
        detour = float(np.average(g.walk_min_L, weights=g["pop"]) * (4.8 / 3.6 * 60) / max(L, 1))
        if abs(dz) < C["min_vertical_m"] and detour < C["min_detour_ratio"]:
            continue
        geom = LineString([bot.coords[0], top.coords[0]])
        nst = max(2, int(round(L / C["station_spacing_m"])) + 1)
        stations = list(np.linspace(0, geom.length, nst))
        out.append(dict(kind="cable", cluster_pop=float(g["pop"].sum()), length_km=L / 1000, vertical_m=dz, detour_ratio=detour,
                        n_stations=nst, stations=stations, geometry=geom,
                        mean_marg=float(np.average(g.marg, weights=g["pop"]))))
    # Avoid near-duplicate gondolas: keep the larger cluster if top stations < 1.5 km apart.
    out.sort(key=lambda c: -c["cluster_pop"])
    final = []
    for c in out:
        if all(Point(c["geometry"].coords[-1]).distance(Point(f["geometry"].coords[-1])) > 1500 for f in final):
            final.append(c)
        if len(final) >= C["max_cables"]:
            break
    for i, c in enumerate(final, 1):
        c["cand_id"] = f"G3-{i:02d}"
    return final


class Rail(osmium.SimpleHandler):
    def __init__(self):
        super().__init__()
        self.lines = []

    def way(self, w):
        if w.tags.get("railway") == "rail" and w.tags.get("service") not in ("yard", "siding", "spur", "crossover"):
            try:
                self.lines.append(([(n.lon, n.lat) for n in w.nodes], w.tags.get("name", "")))
            except osmium.InvalidLocationError:
                pass


def g4_rail(C, blocks):
    h = Rail()
    h.apply_file(str(RAW / "tj_metro.osm.pbf"), locations=True, idx="flex_mem")
    tr = Transformer.from_crs("EPSG:4326", CRS_METRIC, always_xy=True)
    segs = [LineString(np.c_[tr.transform(*np.array(c).T)]) for c, _ in h.lines if len(c) > 1]
    gdf = gpd.GeoDataFrame(geometry=segs, crs=CRS_METRIC)
    bc = gpd.read_file(RAW / "inegi" / "mg" / "conjunto_de_datos" / "02ent.shp").to_crs(CRS_METRIC).geometry.union_all()
    gdf = gdf[gdf.within(bc.buffer(20))]
    merged = linemerge(gdf.geometry.union_all())
    parts = [merged] if merged.geom_type == "LineString" else list(merged.geoms)
    # Build a graph over rail parts and take the shortest path between the
    # points nearest the two termini (Tijuana centro rail yard, Tecate station).
    import networkx as nx
    Gx = nx.Graph()
    for p in parts:
        cs = list(p.coords)
        for a, b in zip(cs[:-1], cs[1:]):
            Gx.add_edge(tuple(np.round(a, 1)), tuple(np.round(b, 1)), w=float(np.hypot(a[0] - b[0], a[1] - b[1])))
    nodes = np.array(list(Gx.nodes))
    ends = {}
    for k, (lon, lat) in C["termini"].items():
        x, y = tr.transform(lon, lat)
        ends[k] = tuple(nodes[np.argmin(np.hypot(nodes[:, 0] - x, nodes[:, 1] - y))])
    comp = nx.node_connected_component(Gx, ends["tijuana"])
    if ends["tecate"] not in comp:
        return []
    path = nx.shortest_path(Gx, ends["tijuana"], ends["tecate"], weight="w")
    geom = LineString(path)
    # Stations: greedy local maxima of population within 1 km, min spacing.
    pts = gpd.GeoDataFrame(blocks[["pop"]], geometry=gpd.points_from_xy(blocks.x, blocks.y), crs=CRS_METRIC)
    samples = np.arange(0, geom.length, 250)
    sp = gpd.GeoSeries([geom.interpolate(d) for d in samples], crs=CRS_METRIC)
    from scipy.spatial import cKDTree
    t = cKDTree(np.c_[blocks.x, blocks.y])
    popw = np.array([blocks["pop"].values[t.query_ball_point((p.x, p.y), 1000)].sum() for p in sp])
    chosen = [0.0, geom.length]
    for i in np.argsort(-popw):
        if popw[i] < C["min_station_pop"]:
            break
        d = samples[i]
        if all(abs(d - c) >= C["min_station_spacing_m"] for c in chosen):
            chosen.append(d)
    chosen = sorted(chosen)
    return [dict(kind="rail", cand_id="G4-01", length_km=geom.length / 1000, n_stations=len(chosen), stations=chosen, geometry=geom,
                 pop_within_1km_of_stations=float(sum(blocks["pop"].values[t.query_ball_point(tuple(geom.interpolate(d).coords[0]), 1000)].sum() for d in chosen)))]


def main() -> None:
    A = load_assumptions()
    C = A["candidates"]
    zones = gpd.read_file(PROC / "zones.gpkg", layer="ageb")
    zones = zones[zones.POBTOT.fillna(0) > 0].reset_index(drop=True)
    zp = pd.read_parquet(PROC / "zone_points.parquet")
    zones["px"], zones["py"] = zp.px.values, zp.py.values
    T = 0.5 * (np.load(PROC / "T_L_transit.npy") + np.load(PROC / "T_U_transit.npy"))
    blocks = pd.read_parquet(PROC / "block_walk_access.parquet")
    docs = gpd.read_file(PROC / "routes.gpkg", layer="documented")
    docs = docs[docs.general_public]
    M, nodes, dn = street_drive_graph(C["arterial_bias"])

    g1, district = g1_corridors(C["G1"], zones, T, M, nodes, dn, docs)
    print("G1", len(g1))
    g2 = g2_feeders(C["G2"], blocks, docs, M, nodes, dn, zones)
    print("G2", len(g2))
    g3 = g3_cable(C["G3"], blocks, docs, zones)
    print("G3", len(g3))
    g4 = g4_rail(C["G4"], blocks)
    print("G4", len(g4))
    g5 = [dict(kind="fare_integration", cand_id="G5-01", length_km=0.0, geometry=None, discount=C["G5"]["transfer_discount"])]
    allc = g1 + g2 + g3 + g4
    gdf = gpd.GeoDataFrame([{k: (v if not isinstance(v, list) else str(v)) for k, v in c.items()} for c in allc], geometry=[c["geometry"] for c in allc], crs=CRS_METRIC)
    gdf.to_file(PROC / "candidates.gpkg", layer="candidates", driver="GPKG")
    zones.assign(district=district)[["CVEGEO", "district"]].to_parquet(PROC / "districts.parquet")
    meta = [{k: v for k, v in c.items() if k != "geometry"} for c in allc + g5]
    save_json(meta, RESULTS / "candidates.json")
    for c in meta:
        print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in c.items() if k not in ("stations",)})


if __name__ == "__main__":
    main()
