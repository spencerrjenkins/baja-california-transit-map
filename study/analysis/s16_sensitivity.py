"""Step 16 - One-at-a-time sensitivity of the headline accessibility results.

Each uncertain routing parameter is moved to a low and a high value taken
from its documented range (assumptions.json), holding all else at baseline.
For every variant we recompute, on the lower-bound network (scenario L):

  * jobs reachable within 60 min by transit (time and fare-weighted cost),
    population-weighted mean;
  * car / transit accessibility ratio (car OD recomputed for the congestion
    variants only);
  * the H3 statistic: Spearman rho between marginalization and log transit
    accessibility across census tracts;
  * the most-/least-marginalized quintile accessibility ratio (Q5 / Q1).

A finding is called parameter-robust if its sign and significance survive
every variant. Outputs: results/sensitivity.json
"""
from __future__ import annotations

import json
import time

import geopandas as gpd
import numpy as np
import pandas as pd
import scipy.stats as st

from config import PROC, RESULTS, load_assumptions, save_json
from network import Network, Line
from s06_access import documented_lines

BATCH = 64


def variants(A):
    R = A["routing"]
    return [
        ("baseline", "Baseline", {}),
        ("walk_slow", "Walk speed 4.0 km/h (flat)", {"walk_kmh": 4.0}),
        ("walk_fast", "Walk speed 5.4 km/h (flat)", {"walk_kmh": 5.4}),
        ("headway_short", "All headways x 0.67", {"headway_x": 0.67}),
        ("headway_long", "All headways x 1.5", {"headway_x": 1.5}),
        ("speed_slow", "Transit speeds x 0.8", {"speed_x": 0.8}),
        ("speed_fast", "Transit speeds x 1.2", {"speed_x": 1.2}),
        ("board0", "Boarding penalty 0 min", {"board": 0.0}),
        ("board6", "Boarding penalty 6 min", {"board": 6.0}),
        ("wait15", "Max. expected wait 15 min", {"maxwait": 15.0}),
        ("wait60", "Max. expected wait 60 min", {"maxwait": 60.0}),
        ("vot50", "Value of time MXN 50/h", {"vot": 50.0}),
        ("vot104", "Value of time MXN 104/h", {"vot": 104.0}),
        ("cong_low", "Car congestion factor 0.45", {"cong": 0.45}),
        ("cong_high", "Car congestion factor 0.65", {"cong": 0.65}),
    ]


def main() -> None:
    A = load_assumptions()
    R = A["routing"]
    zones = gpd.read_file(PROC / "zones.gpkg", layer="ageb")
    zones = zones[zones.POBTOT.fillna(0) > 0].reset_index(drop=True)
    zp = pd.read_parquet(PROC / "zone_points.parquet")
    jobs = pd.read_parquet(PROC / "jobs_points.parquet")
    acc0 = pd.read_parquet(RESULTS / "access_baseline.parquet")
    doc, _ = documented_lines(A)
    pop = zones.POBTOT.fillna(0).values
    marg = zones.marg.values
    ok = np.isfinite(marg) & (pop >= 100)
    q = pd.qcut(marg[ok], 5, labels=False)
    base_cong = json.loads((PROC / "street_graph_info.json").read_text())["congestion_factor"]
    car60_base = acc0["jobs_car_60"].values
    rows = []
    for key, label, v in variants(A):
        t0 = time.time()
        net = Network(A, spacing=R["spacing_m"], snap_max=R["snap_max_m"])
        if "walk_kmh" in v:
            f = A["walk_speed_flat_kmh"] / v["walk_kmh"]
            net.walk_tf = net.walk_tf * f
            net.walk_tb = net.walk_tb * f
        for L in doc:
            net.add_line(Line(L.line_id, L.geometry, L.headway_min * v.get("headway_x", 1.0),
                              L.speed_kmh * v.get("speed_x", 1.0), L.fare_mxn, L.service_class))
        net.build(v.get("vot", R["vot_transit_mxn_h"]), v.get("board", R["board_penalty_min"]),
                  v.get("maxwait", R["max_wait_min"]), exclude_classes=("restricted",))
        zo, _ = net.snap(np.c_[zp.px, zp.py])
        jo, _ = net.snap(np.c_[jobs.x, jobs.y])
        out = {}
        weights = ("time", "gcost") if "cong" not in v else ()
        for w in weights:
            a = np.zeros(len(zo))
            for i in range(0, len(zo), BATCH):
                D = net.sssp(zo[i:i + BATCH], w, limit=R["limit_min"])
                a[i:i + BATCH] = (D[:, jo] <= 60) @ jobs.jobs.values
            out[w] = a
        if "cong" in v:
            out["time"] = acc0["jobs_L_time_60"].values
            out["gcost"] = acc0["jobs_L_gcost_60"].values
            # Car times scale with 1/congestion factor (terminal time fixed).
            s = base_cong / v["cong"]
            Md = net.Mdrive.copy()
            Md.data = Md.data * s
            net.Mdrive = Md
            a = np.zeros(len(zo))
            for i in range(0, len(zo), BATCH):
                D = net.sssp(zo[i:i + BATCH], "drive", limit=R["limit_min"]) + R["car_terminal_min"]
                a[i:i + BATCH] = (D[:, jo] <= 60) @ jobs.jobs.values
            car60 = a
        else:
            car60 = car60_base
        t60, g60 = out["time"], out["gcost"]
        rho, p = st.spearmanr(marg[ok], np.log1p(t60[ok]))
        tq = pd.Series(t60[ok] * pop[ok]).groupby(q).sum() / pd.Series(pop[ok]).groupby(q).sum()
        row = dict(key=key, label=label,
                   jobs60_transit=float((t60 * pop).sum() / pop.sum()),
                   jobs60_transit_gcost=float((g60 * pop).sum() / pop.sum()),
                   jobs60_car=float((car60 * pop).sum() / pop.sum()),
                   car_transit_ratio=float((car60 * pop).sum() / max((t60 * pop).sum(), 1)),
                   h3_spearman_rho=float(rho), h3_spearman_p=float(p),
                   q5_q1_ratio=float(tq.iloc[-1] / tq.iloc[0]), seconds=time.time() - t0)
        rows.append(row)
        print({k: (round(x, 4) if isinstance(x, float) else x) for k, x in row.items()}, flush=True)
        save_json({"variants": rows}, RESULTS / "sensitivity.json")
    base = rows[0]
    summary = {
        "jobs60_transit_range": [min(r["jobs60_transit"] for r in rows), max(r["jobs60_transit"] for r in rows)],
        "car_transit_ratio_range": [min(r["car_transit_ratio"] for r in rows), max(r["car_transit_ratio"] for r in rows)],
        "h3_rho_range": [min(r["h3_spearman_rho"] for r in rows), max(r["h3_spearman_rho"] for r in rows)],
        "h3_sign_stable": all(np.sign(r["h3_spearman_rho"]) == np.sign(base["h3_spearman_rho"]) and r["h3_spearman_p"] < 0.05 for r in rows),
        "q5_q1_range": [min(r["q5_q1_ratio"] for r in rows), max(r["q5_q1_ratio"] for r in rows)],
    }
    save_json({"variants": rows, "summary": summary}, RESULTS / "sensitivity.json")
    print(summary)


if __name__ == "__main__":
    main()
