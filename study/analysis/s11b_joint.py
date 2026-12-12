"""Step 11b - Joint evaluation of each recommended portfolio.

Stand-alone benefits do not add: two corridors that serve the same trips
compete, and a feeder plus the trunk it feeds may complement each other.
For each budget's portfolio we rebuild the network with *all* selected
projects at once, under both supply bounds, and recompute the equity-
weighted generalized-cost benefit (minutes/day). The interaction ratio

    r = joint benefit / sum of stand-alone benefits      (mean over L and U)

rescales the portfolio's Monte Carlo benefit: eqbenefit_joint = r * eqbenefit_sum.

Outputs: results/portfolios.json (adds eqbenefit_joint, interaction_ratio,
joint_minutes_day), results/portfolio_joint.json
"""
from __future__ import annotations

import json
import multiprocessing as mp
import sys

import geopandas as gpd
import numpy as np

from config import PROC, RESULTS, save_json
import s09_evaluate as ev


def _run(task):
    scen, label, members = task
    ev._init(scen)
    r = ev._evaluate_set((label, "portfolio", members, None))
    r["scenario"] = scen
    return r


def main(workers: int = 3) -> None:
    port = json.loads((RESULTS / "portfolios.json").read_text())
    evals = json.loads((RESULTS / "evaluation.json").read_text())
    meta = {c["cand_id"]: c for c in json.loads((RESULTS / "candidates.json").read_text())}
    cands = gpd.read_file(PROC / "candidates.gpkg", layer="candidates")
    standalone = {(e["cand_id"], e["scenario"]): e["benefit_eq_min_day"] for e in evals}
    tasks = []
    for b, p in port.items():
        members = []
        for cid in p["ids"]:
            row = cands[cands.cand_id == cid].iloc[0]
            members.append((cid, meta[cid]["kind"], row.geometry.wkb, meta[cid].get("stations")))
        for scen in ("L", "U"):
            tasks.append((scen, b, members))
    ctx = mp.get_context("fork")
    with ctx.Pool(workers) as pool:
        res = pool.map(_run, tasks)
    out = {}
    for b, p in port.items():
        ratios, joint = [], {}
        for scen in ("L", "U"):
            r = next(x for x in res if x["cand_id"] == b and x["scenario"] == scen)
            s = sum(standalone[(cid, scen)] for cid in p["ids"])
            joint[scen] = r["benefit_eq_min_day"]
            ratios.append(r["benefit_eq_min_day"] / s if s > 0 else np.nan)
            joint[f"{scen}_d_jobs60"] = r["d_jobs60_popmean"]
            joint[f"{scen}_d_jobs60_q5"] = r["d_jobs60_q5_popmean"]
            joint[f"{scen}_pop_improved"] = r["pop_improved"]
        ratio = float(np.nanmean(ratios))
        p["interaction_ratio"] = ratio
        p["eqbenefit_joint"] = p["eqbenefit_sum"] * ratio
        p["joint_minutes_day"] = joint
        out[b] = {"ids": p["ids"], "ratio_L": ratios[0], "ratio_U": ratios[1], **joint}
        print(b, p["ids"], "interaction ratio", round(ratio, 3), flush=True)
    save_json(port, RESULTS / "portfolios.json")
    save_json(out, RESULTS / "portfolio_joint.json")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
