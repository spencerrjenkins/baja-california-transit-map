"""Step 7 - Commute demand model, calibration and validation (H6).

Two-segment doubly constrained gravity model of home-to-work trips:
    T^s_ij = A^s_i O^s_i B_j D_j exp(-beta_s c^s_ij),   s in {transit, car}
with one shared destination constraint sum_s sum_i T^s_ij = D_j.

Origins  O_i: employed residents (census POCUPADA), net of the metro-level
          shares working in the US and not commuting (census microdata).
Segments: O^transit_i = O_i * k * (1 - car_i)^gamma ... we use gamma = 1 and
          solve k so the metro transit share equals the census public-transport
          share (any public leg, 24.1%). Staff-bus commuters (code 07) are a
          separate private segment and are excluded from both.
Destinations D_j: DENUE job estimates, rescaled to total origins.
Costs:   transit: modeled door-to-door minutes (scenario L or U); car: modeled.
Calibration: Hyman's method; beta_s is iterated until the modeled mean trip
          time equals the census mean for that mode (bin midpoints).
Validation (H6): (a) total-variation distance between modeled and census
          transit commute-time bins; (b) modeled daily boardings on the
          Corredor Agua Caliente vs. observed 70-73k/day after scaling total
          system boardings to IMOS's ~2.0 M/day; (c) boardings per route-km on
          SITT vs. Agua Caliente.

Outputs: data/processed/T_{scen}_{seg}.npy, results/demand_{scen}.json,
         data/processed/line_loads_{scen}.parquet, data/processed/desire_nodes_{scen}.npy
"""
from __future__ import annotations

import json

import geopandas as gpd
import numpy as np
import pandas as pd

from config import PROC, RESULTS, load_assumptions, save_json
from network import Network, Line
from assign import assign, common_line_sets, common_lines_split
from s06_access import documented_lines, latent_lines

BINS = [(0, 15), (15, 30), (30, 60), (60, 120), (120, 1e9)]
LAB = ["<=15", "16-30", "31-60", "61-120", ">120"]


def intrazonal(C):
    C = C.astype(float).copy()
    np.fill_diagonal(C, np.inf)
    nn = np.min(C, axis=1)
    np.fill_diagonal(C, np.where(np.isfinite(nn), 0.5 * nn, 10.0))
    return C


def furness(O: dict, D: np.ndarray, F: dict, iters=200, tol=1e-6):
    B = np.ones_like(D)
    for _ in range(iters):
        A = {s: 1.0 / np.maximum(F[s] @ (B * D), 1e-300) for s in O}
        Tcol = sum((A[s] * O[s])[:, None] * F[s] for s in O).sum(axis=0) * B * D
        ratio = np.where(Tcol > 0, D / np.maximum(Tcol, 1e-300), 1.0)
        B = B * ratio
        if np.max(np.abs(ratio[D > 0] - 1)) < tol:
            break
    return {s: (A[s] * O[s])[:, None] * F[s] * (B * D)[None, :] for s in O}


def calibrate(O, D, C, target_mean, iters=60):
    beta = {s: 1.0 / target_mean[s] for s in O}
    for _ in range(iters):
        F = {s: np.where(np.isfinite(C[s]), np.exp(-beta[s] * np.where(np.isfinite(C[s]), C[s], 0)), 0.0) for s in O}
        T = furness(O, D, F)
        means = {s: np.sum(T[s] * np.where(np.isfinite(C[s]), C[s], 0)) / T[s].sum() for s in O}
        done = True
        for s in O:
            r = means[s] / target_mean[s]
            if abs(r - 1) > 1e-4:
                done = False
            beta[s] *= r ** 1.5
        if done:
            break
    return beta, T, means


def main() -> None:
    A = load_assumptions()
    comm = json.loads((RESULTS / "commute_stats.json").read_text())["metro"]
    acc = pd.read_parquet(RESULTS / "access_baseline.parquet")
    zones = gpd.read_file(PROC / "zones.gpkg", layer="ageb")
    zones = zones[zones.POBTOT.fillna(0) > 0].reset_index(drop=True)
    assert (zones.CVEGEO.values == acc.CVEGEO.values).all()
    zp = pd.read_parquet(PROC / "zone_points.parquet")

    share_us = comm["share_workers_in_usa"]["estimate"]
    share_public = comm["share_any_public"]["estimate"]
    share_staff = comm["share_school_transport"]["estimate"]
    workers = zones.POCUPADA.fillna(zones.POBTOT * zones.POCUPADA.sum() / zones.POBTOT.sum()).values * (1 - share_us)
    car = zones.share_hh_car.fillna(zones.share_hh_car.mean()).values
    k = share_public * workers.sum() / np.sum(workers * (1 - car))
    O_t = workers * np.clip(k * (1 - car), 0, 1)
    O_c = workers * (1 - share_staff) - O_t
    O_c = np.clip(O_c, 0, None)
    D = zones.jobs.values.astype(float)
    D = D / D.sum() * (O_t.sum() + O_c.sum())
    tm = {"transit": comm["mean_time_public"]["estimate"], "car": comm["mean_time_car"]["estimate"]}
    census_bins = pd.read_csv(PROC / "commute_time_distribution.csv")
    cb = census_bins[census_bins["mode"] == "public"].set_index("bin").share.reindex(LAB).values

    Ccar = intrazonal(np.load(PROC / "od_car_time.npy"))
    R = A["routing"]
    out_all = {}
    for scen in ("L", "U"):
        Ct = intrazonal(np.load(PROC / f"od_{scen}_time.npy"))
        O = {"transit": O_t, "car": O_c}
        beta, T, means = calibrate(O, D, {"transit": Ct, "car": Ccar}, tm)
        for s in T:
            np.save(PROC / f"T_{scen}_{s}.npy", T[s].astype(np.float32))
        # H6a: commute-time distribution of the transit segment
        Tt = T["transit"]
        cfin = np.where(np.isfinite(Ct), Ct, 1e9)
        mb = np.array([Tt[(cfin > lo) & (cfin <= hi)].sum() if lo > 0 else Tt[cfin <= hi].sum() for lo, hi in BINS]) / Tt.sum()
        tvd = 0.5 * np.abs(mb - cb).sum()

        # Assignment of the transit segment on the transit network (gcost).
        doc, _ = documented_lines(A)
        lines = doc if scen == "L" else doc + latent_lines(A, zones)[0]
        net = Network(A, spacing=R["spacing_m"], snap_max=R["snap_max_m"])
        for L in lines:
            net.add_line(L)
        net.build(R["vot_transit_mxn_h"], R["board_penalty_min"], R["max_wait_min"], exclude_classes=("restricted",))
        zo, _ = net.snap(np.c_[zp.px, zp.py])
        boards, pkm, node_flow = assign(net.Mg, net.n_street, net.route_node_line, len(net.lines), zo, Tt, zo,
                                        R["spacing_m"] / 1000.0, limit=R["limit_min"])
        CL = A["common_lines"]
        sets = common_line_sets([L.geometry for L in net.lines], CL["overlap_share"], CL["buffer_m"],
                                eligible=[L.service_class != "restricted" for L in net.lines])
        boards_cl = common_lines_split(boards[:len(net.lines)], [L.headway_min for L in net.lines], sets)
        info = pd.DataFrame({"line_id": [L.line_id for L in net.lines], "service_class": [L.service_class for L in net.lines],
                             "length_km": [L.geometry.length / 1000 for L in net.lines], "boardings_aon": boards[:len(net.lines)],
                             "boardings_model": boards_cl, "common_set_size": [len(S) for S in sets],
                             "pkm_model": pkm[:len(net.lines)]})
        model_trips = Tt.sum()
        # Scale: model = one-way home-to-work transit trips in the transit
        # segment. Daily system boardings = trips * scale; scale is solved so
        # that total boardings equal IMOS's reported ~2.0 M/day.
        obs_total = A["validation"]["system_boardings_per_day"]
        scale = obs_total / max(info.boardings_model.sum(), 1)
        info["boardings_day"] = info.boardings_model * scale
        routes = gpd.read_file(PROC / "routes.gpkg", layer="documented")
        info = info.merge(routes[["pattern_id", "route_id", "name"]], left_on="line_id", right_on="pattern_id", how="left")
        info.to_parquet(PROC / f"line_loads_{scen}.parquet")
        np.save(PROC / f"transit_node_flow_{scen}.npy", node_flow[: net.n_street].astype(np.float32))

        ac = info[info.service_class == "corridor_bus"]
        sitt = info[info.service_class == "trunk"]
        ac_b = float(ac.boardings_day.sum())
        sitt_per_km = float(sitt.boardings_day.sum() / max(sitt.length_km.sum(), 1e-9)) if len(sitt) else None
        ac_per_km = float(ac.boardings_day.sum() / max(ac.length_km.sum(), 1e-9)) if len(ac) else None
        boardings_per_trip = info.boardings_model.sum() / model_trips
        obs_ac = A["validation"]["agua_caliente_riders_per_day"]
        out = {
            "beta": beta, "model_mean_time": means, "target_mean_time": tm,
            "k_transit_propensity": float(k), "trips_transit_segment": float(model_trips), "trips_car_segment": float(T["car"].sum()),
            "H6a_model_bins": dict(zip(LAB, mb.tolist())), "H6a_census_bins": dict(zip(LAB, cb.tolist())), "H6a_tvd": float(tvd),
            "H6a_pass": bool(tvd < 0.10),
            "boardings_per_trip_model": float(boardings_per_trip),
            "scale_to_system_boardings": float(scale),
            "H6b_agua_caliente_model_boardings_day": ac_b,
            "H6b_agua_caliente_aon_boardings_day": float(ac.boardings_aon.sum() * scale), "H6b_observed": obs_ac,
            "H6b_ratio": ac_b / obs_ac[1], "H6b_pass": bool(0.5 <= ac_b / obs_ac[1] <= 2.0),
            "H6c_sitt_boardings_per_km": sitt_per_km, "H6c_ac_boardings_per_km": ac_per_km,
            "H6c_pass": bool(sitt_per_km is not None and ac_per_km is not None and sitt_per_km < ac_per_km),
            "top_lines": info.sort_values("boardings_day", ascending=False).head(15)[["line_id", "name", "service_class", "boardings_day"]].to_dict(orient="records"),
        }
        save_json(out, RESULTS / f"demand_{scen}.json")
        out_all[scen] = out
        print(scen, {k_: v for k_, v in out.items() if k_ != "top_lines"})


if __name__ == "__main__":
    main()
