"""Step 9 - Network evaluation of every candidate under both supply bounds.

For candidate c and supply scenario s in {L, U}:
  1. Rebuild the multimodal network with the candidate added (or, for G5,
     with the transfer discount).
  2. Recompute zone-to-zone generalized cost G1 and travel time T1.
  3. User benefit (fixed demand, conservative: no induced or mode-shifted
     trips) = sum_ij Q_ij * max(G0_ij - G1_ij, 0) [pairs beyond the search
     cutoff at baseline use the cutoff, a lower bound] plus a block-level
     first-mile benefit: residents x per-capita transit trip rate x walk-time
     saving to the nearest boarding point, net of the tract centroid's own
     saving (already in the OD term). Q is the calibrated
     transit-segment trip matrix of scenario s, scaled from modeled
     home-to-work trips to all daily transit trips (IMOS: ~500,000 riders/day,
     ~2 trips each). Equity-weighted benefit multiplies by w_origin.
  4. Accessibility change: population-weighted change in jobs reachable
     within 60 minutes, overall and for the most marginalized quintile.
  5. Candidate boardings: all-or-nothing assignment of Q on generalized cost,
     then the common-lines frequency split, scaled to daily system boardings
     as calibrated in step 7.

Outputs: results/evaluation.json
"""
from __future__ import annotations

import ast
import json
import multiprocessing as mp
import time

import geopandas as gpd
import numpy as np
import pandas as pd
from shapely import wkb

from config import PROC, RESULTS, load_assumptions, save_json
from network import Network, Line
from assign import assign, common_line_sets, common_lines_split
from s06_access import documented_lines, latent_lines

KIND_PARAMS = {
    # headway (min), speed (km/h), fare (MXN), service class, station rule
    "corridor": dict(headway=6.0, speed=18.0, fare=18.0, cls="cand_corridor", stations=None),
    "feeder": dict(headway=10.0, speed=17.0, fare=18.0, cls="cand_feeder", stations=None),
    "cable": dict(headway=0.5, speed=16.0, fare=18.0, cls="cand_cable", stations="given"),
    "rail": dict(headway=30.0, speed=36.0, fare=30.0, cls="cand_rail", stations="given"),
}

_G = {}


def _init(scen):
    A = load_assumptions()
    zones = gpd.read_file(PROC / "zones.gpkg", layer="ageb")
    zones = zones[zones.POBTOT.fillna(0) > 0].reset_index(drop=True)
    doc, _ = documented_lines(A)
    lines = doc if scen == "L" else doc + latent_lines(A, zones)[0]
    zp = pd.read_parquet(PROC / "zone_points.parquet")
    dem = json.loads((RESULTS / f"demand_{scen}.json").read_text())
    Q = np.load(PROC / f"T_{scen}_transit.npy").astype(float)
    trip_scale = A["validation"]["daily_transit_trips"] / Q.sum()
    marg = zones.marg.fillna(zones.marg.median()).values
    w = 1 + marg / marg.mean()
    D = zones.jobs.values.astype(float)
    pop = zones.POBTOT.fillna(0).values
    q5 = marg >= np.quantile(marg, 0.8)
    # First-mile (block-level) access: baseline walk time from every street
    # node to the nearest general-public boarding point of this scenario.
    R = A["routing"]
    net0 = Network(A, spacing=R["spacing_m"], snap_max=R["snap_max_m"])
    for L in lines:
        net0.add_line(L)
    net0.build(R["vot_transit_mxn_h"], R["board_penalty_min"], R["max_wait_min"], exclude_classes=("restricted",))
    W0 = net0.walk_time_to_nearest_line(classes={L.service_class for L in lines} - {"restricted"}, limit=60.0)
    blocks = pd.read_parquet(PROC / "blocks.parquet")
    blocks = blocks[blocks["pop"] > 0].reset_index(drop=True)
    b_node, _ = net0.snap(np.c_[blocks.x, blocks.y])
    z_node, _ = net0.snap(np.c_[zp.px, zp.py])
    zidx = pd.Series(np.arange(len(zones)), index=zones.CVEGEO.values)
    b_zone = blocks.AGEB.map(zidx).values
    okb = (b_node >= 0) & ~pd.isna(b_zone)
    Qs = Q * trip_scale
    rate = np.where(pop > 0, Qs.sum(axis=1) / np.maximum(pop, 1), 0.0)   # home-end transit trips/resident/day
    _G.update(dict(A=A, lines=lines, zp=zp, Q=Q, trip_scale=trip_scale, w=w, D=D, pop=pop, q5=q5,
                   board_scale=dem["scale_to_system_boardings"], G0=np.load(PROC / f"od_{scen}_gcost.npy"),
                   T0=np.load(PROC / f"od_{scen}_time.npy"), scen=scen, W0=W0, Mwalk_T=net0.Mwalk.T.tocsr(),
                   b_node=b_node[okb], b_zone=b_zone[okb].astype(int), b_pop=blocks["pop"].values[okb],
                   z_node=z_node, rate=rate))
    del net0


def _evaluate(task):
    cid, kind, geom_wkb, stations, extra = task
    if kind == "fare_integration":
        return _evaluate_set((cid, kind, [], extra["discount"]))
    return _evaluate_set((cid, kind, [(cid, kind, geom_wkb, stations)], None))


def _evaluate_set(task):
    """Evaluate one candidate or a set of candidates added together (used by
    the joint portfolio evaluation in s11b). task = (label, kind, members,
    transfer_discount) with members = [(cid, kind, geom_wkb, stations), ...]."""
    cid, kind, members, disc = task
    g = _G
    A, R = g["A"], g["A"]["routing"]
    t0 = time.time()
    net = Network(A, spacing=R["spacing_m"], snap_max=R["snap_max_m"])
    for L in g["lines"]:
        net.add_line(Line(L.line_id, L.geometry, L.headway_min, L.speed_kmh, L.fare_mxn, L.service_class, L.bidirectional, L.stations))
    cand_idx = None
    for mid, mkind, mwkb, mst in members:
        p = KIND_PARAMS[mkind]
        net.add_line(Line(mid, wkb.loads(mwkb), p["headway"], p["speed"], p["fare"], p["cls"], True, mst if p["stations"] else None))
    if len(members) == 1:
        cand_idx = len(net.lines) - 1
    net.build(R["vot_transit_mxn_h"], R["board_penalty_min"], R["max_wait_min"], exclude_classes=("restricted",), transfer_discount=disc)
    zo, _ = net.snap(np.c_[g["zp"].px, g["zp"].py])
    n = len(zo)
    G1 = np.empty((n, n), dtype=np.float32)
    T1 = np.empty((n, n), dtype=np.float32)
    for i in range(0, n, 32):
        G1[i:i + 32] = net.sssp(zo[i:i + 32], "gcost", limit=R["limit_min"])[:, zo]
        T1[i:i + 32] = net.sssp(zo[i:i + 32], "time", limit=R["limit_min"])[:, zo]
    G0, T0 = g["G0"], g["T0"]
    big = 1e4
    # Paths are searched up to the cutoff (limit_min). A pair beyond the cutoff
    # at baseline has an unknown cost >= cutoff, so its benefit is bounded
    # below by (cutoff - G1): the conservative value is used.
    lim = R["limit_min"]
    G0c = np.where(np.isfinite(G0), G0, lim)
    dG = np.where(np.isfinite(G1), np.clip(G0c - G1, 0, None), 0.0)
    Q = g["Q"] * g["trip_scale"]
    od_min_day = float((Q * dG).sum())
    od_eq_min_day = float(((Q * dG).sum(axis=1) * g["w"]).sum())
    # First-mile benefit at block level, net of the tract centroid's own change
    # (already inside the OD benefit), so nothing is counted twice.
    targets = []
    for L in net.lines[len(g["lines"]):]:
        for geom, dists in net.boarding_points(L):
            pts = np.array([geom.interpolate(d).coords[0][:2] for d in dists])
            sn, _ = net.snap(pts, net.snap_max if L.stations is None else 400.0)
            targets.extend(sn[sn >= 0].tolist())
    acc_min_day = acc_eq_min_day = 0.0
    if targets:
        from scipy.sparse.csgraph import dijkstra as _dij
        Wc = _dij(g["Mwalk_T"], directed=True, indices=np.unique(targets), limit=60.0, min_only=True)
        W0 = g["W0"]
        gain = lambda nd: np.clip(np.where(np.isfinite(W0[nd]), W0[nd], 60.0) - Wc[nd], 0, None)
        gb = gain(g["b_node"])
        gz = gain(g["z_node"])
        net_gain = np.clip(gb - gz[g["b_zone"]], 0, None)
        trips = g["b_pop"] * g["rate"][g["b_zone"]]
        acc_min_day = float((trips * net_gain).sum())
        acc_eq_min_day = float((trips * net_gain * g["w"][g["b_zone"]]).sum())
    ben_min_day = od_min_day + acc_min_day
    ben_eq_min_day = od_eq_min_day + acc_eq_min_day
    acc0 = (np.where(np.isfinite(T0), T0, big) <= 60) @ g["D"]
    acc1 = (np.where(np.isfinite(T1), T1, big) <= 60) @ g["D"]
    dacc = acc1 - acc0
    pop = g["pop"]
    res = dict(cand_id=cid, kind=kind, scenario=g["scen"], benefit_min_day=ben_min_day, benefit_eq_min_day=ben_eq_min_day,
               od_benefit_min_day=od_min_day, access_benefit_min_day=acc_min_day,
               d_jobs60_popmean=float((dacc * pop).sum() / pop.sum()),
               d_jobs60_q5_popmean=float((dacc * pop * g["q5"]).sum() / (pop * g["q5"]).sum()),
               zones_improved=int((dacc > 0).sum()), pop_improved=float(pop[dacc > 0].sum()),
               trips_benefiting_day=float(Q[dG > 0.5].sum()))
    if cand_idx is not None and net.layers == 1:
        boards, pkm, _ = assign(net.Mg, net.n_street, net.route_node_line, len(net.lines), zo, g["Q"], zo,
                                R["spacing_m"] / 1000.0, limit=R["limit_min"])
        # Common-lines frequency split, as in the validated base assignment
        # (step 7): a candidate running alongside existing routes shares the
        # riders of the common section in proportion to frequency.
        CL = A["common_lines"]
        nl = len(net.lines)
        sets = common_line_sets([L.geometry for L in net.lines], CL["overlap_share"], CL["buffer_m"],
                                eligible=[L.service_class != "restricted" for L in net.lines])
        b_cl = common_lines_split(boards[:nl], [L.headway_min for L in net.lines], sets)
        share = b_cl[cand_idx] / boards[cand_idx] if boards[cand_idx] > 0 else 0.0
        res["boardings_day_aon"] = float(boards[cand_idx] * g["board_scale"])
        res["boardings_day"] = float(b_cl[cand_idx] * g["board_scale"])
        res["pkm_day"] = float(pkm[cand_idx] * share * g["board_scale"])
    res["seconds"] = time.time() - t0
    return res


def main(workers: int = 4) -> None:
    A = load_assumptions()
    cands = gpd.read_file(PROC / "candidates.gpkg", layer="candidates")
    meta = json.loads((RESULTS / "candidates.json").read_text())
    tasks = []
    for c in meta:
        if c["kind"] == "fare_integration":
            tasks.append((c["cand_id"], c["kind"], None, None, {"discount": c["discount"]}))
            continue
        row = cands[cands.cand_id == c["cand_id"]].iloc[0]
        st = c.get("stations")
        tasks.append((c["cand_id"], c["kind"], row.geometry.wkb, st, {}))
    out = []
    ctx = mp.get_context("fork")
    for scen in ("L", "U"):
        _G.clear()
        _init(scen)                       # once, in the parent; workers inherit via fork
        with ctx.Pool(workers) as pool:
            for r in pool.imap_unordered(_evaluate, tasks):
                print(scen, r["cand_id"], round(r["benefit_min_day"]), r.get("boardings_day"), round(r["seconds"]), flush=True)
                out.append(r)
        save_json(out, RESULTS / "evaluation.json")


if __name__ == "__main__":
    import sys
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 4)
