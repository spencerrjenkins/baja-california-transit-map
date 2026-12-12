"""Step 11 - Probabilistic appraisal, H7 test and budget-constrained portfolios.

Monte Carlo (N draws, common random numbers across candidates):
  * cost: costs.CostSampler (all unit costs, discount rate, horizon, optimism bias)
  * supply bound: lambda ~ U(0,1); benefit = lambda*B_L + (1-lambda)*B_U
  * VTTS: vtts_mxn_per_hour draw
  * forecast error: multiplicative demand factor by reference class
    (assumptions.json["appraisal"]["forecast_factor"]).

Corridor mode tier (algorithmic): peak-hour peak-direction load
  pphpd = (pkm_day / length) * peak_hour_share * directional_split * peak_to_mean
  -> bus service (< t1), bus lanes + stations (t1..t2), full BRT (>= t2),
  thresholds from the cost library's capacity ranges.

Benefits start after a construction lag by type and run to the horizon.
Economic BCR = PV(benefit) / PV(cost). Equity-weighted BCR uses origin
weights w_i = 1 + marg_i / mean(marg). Fare integration (G5) is assessed from
the public-budget perspective (fares forgone are a transfer), giving a
cost-effectiveness ratio used in H7.

Portfolios: maximize expected equity-weighted benefit subject to the P80 cost
budget (0-1 integer program, PuLP/CBC), for each pre-registered budget.

Outputs: results/appraisal.json, results/portfolios.json, results/h7.json
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd
import pulp

from config import RESULTS, SEED, load_assumptions, save_json
from costs import CostSampler

N = 10000


def main() -> None:
    A = load_assumptions()
    P = A["appraisal"]
    ev = pd.DataFrame(json.loads((RESULTS / "evaluation.json").read_text()))
    meta = {c["cand_id"]: c for c in json.loads((RESULTS / "candidates.json").read_text())}
    cs = CostSampler(N, SEED)
    rng = np.random.default_rng(SEED + 1)
    lam = rng.uniform(0, 1, N)
    vtts = cs.d["vtts_mxn_per_hour"]
    days = A["cost_model"]["annual_equiv_days"]
    r = cs.d["discount_rate"]
    H = np.round(cs.d["horizon_years"]).astype(int)
    ff = {k: rng.triangular(*v, N) for k, v in P["forecast_factor"].items()}

    def pv_from(lag):
        out = np.zeros(N)
        for i in range(N):
            t = np.arange(lag + 1, H[i] + 1)
            out[i] = np.sum(1 / (1 + r[i]) ** t)
        return out
    pvf_lag = {lag: pv_from(lag) for lag in set(P["construction_lag_years"].values())}

    rows, draws = [], {}
    for cid, g in ev.groupby("cand_id"):
        c = meta[cid]
        e = {s: g[g.scenario == s].iloc[0] for s in ("L", "U")}
        mix = lambda k: lam * e["L"][k] + (1 - lam) * e["U"][k]
        ben_min = mix("benefit_min_day")
        ben_eq_min = mix("benefit_eq_min_day")
        kind = c["kind"]
        detail = {}
        if kind == "corridor":
            pkm = np.nanmean([e["L"].get("pkm_day", np.nan), e["U"].get("pkm_day", np.nan)])
            load = pkm / max(c["length_km"], 1e-6)
            pphpd = load * P["peak_hour_share"] * P["directional_split"] * P["peak_to_mean_section"]
            t1, t2 = P["tier_thresholds_pphpd"]
            tier = "bus_service" if pphpd < t1 else ("bus_lane" if pphpd < t2 else "brt")
            cost = cs.candidate_pv(tier, c["length_km"], n_stations=int(c["length_km"] / 0.5), headway_min=6.0)
            ref = "bus"
            detail.update({"Peak-hour peak-direction load (pphpd)": f"{pphpd:,.0f}", "Tier rule": f"<{t1:,} bus service; {t1:,}–{t2:,} bus lanes; ≥{t2:,} BRT"})
        elif kind == "feeder":
            tier = "bus_service"
            cost = cs.candidate_pv("bus_service", c["length_km"], n_stations=int(c["length_km"] / 0.4), headway_min=10.0)
            ref = "bus"
            detail.update({"Cluster population in robust gap": f"{c['cluster_pop']:,.0f}", "Mean walk to any documented route": f"{c['mean_walk_min_L']:.1f} min"})
        elif kind == "cable":
            tier = "cable"
            cost = cs.candidate_pv("cable", c["length_km"], n_stations=c["n_stations"])
            ref = "cable"
            detail.update({"Vertical difference": f"{c['vertical_m']:.0f} m", "Walk detour ratio": f"{c['detour_ratio']:.2f}", "Stations": str(c["n_stations"]),
                           "Seed-cluster population": f"{c['cluster_pop']:,.0f}"})
        elif kind == "rail":
            tier = "rail"
            cost = cs.candidate_pv("rail", c["length_km"], n_stations=c["n_stations"], headway_min=30.0)
            ref = "rail"
            detail.update({"Stations": str(c["n_stations"]), "Population within 1 km of stations": f"{c['pop_within_1km_of_stations']:,.0f}"})
        elif kind == "fare_integration":
            tier = "fare_integration"
            V = A["validation"]
            transfers_year = (V["system_boardings_per_day"] - V["daily_transit_trips"]) * days
            cost = cs.candidate_pv("fare_integration", 0, extra={"fleet_total": A["appraisal"]["fleet_total"],
                                                                "transfer_boardings_per_year": transfers_year,
                                                                "discount_mxn": A["service_classes"]["microbus"]["fare_mxn"] * c["discount"]})
            ref = "bus"
            detail.update({"Transfer boardings per year (IMOS-derived)": f"{transfers_year/1e6:,.0f} M", "Discount on 2nd+ boarding": f"{100*c['discount']:.0f}%"})
        lag = P["construction_lag_years"][tier]
        fac = ff[ref]
        hours_year = ben_min / 60 * days * fac
        hours_eq_year = ben_eq_min / 60 * days * fac
        pvb = hours_year * vtts * pvf_lag[lag]
        pvb_eq = hours_eq_year * vtts * pvf_lag[lag]
        hours_eq_pv = hours_eq_year * pvf_lag[lag]
        budget_cost = cost.get("total_fiscal", cost["total"])
        bcr = pvb / cost["total"]
        eqbcr = pvb_eq / cost["total"]
        if kind == "fare_integration":
            # Fixed-demand generalized-cost gains are mostly fare savings, a transfer.
            # Economic BCR is not reported; see paper.
            bcr = np.full(N, np.nan)
            eqbcr = np.full(N, np.nan)
        ce = hours_eq_pv / budget_cost * 1e6   # equity-weighted generalized hours per MXN million
        draws[cid] = dict(cost=budget_cost, eqben=pvb_eq, ben=pvb, ce=ce)
        q = lambda x, p: float(np.nanpercentile(x, p))
        boards = np.nanmean([e["L"].get("boardings_day", np.nan), e["U"].get("boardings_day", np.nan)])
        # Decision robustness: is the funding decision (equity-weighted BCR above
        # or below 1, at the median) the same with benefits from scenario L
        # alone and from scenario U alone?
        if kind == "fare_integration":
            robust = True
        else:
            eb = lambda s_: np.median(e[s_]["benefit_eq_min_day"] / 60 * days * fac * vtts * pvf_lag[lag] / cost["total"])
            robust = bool((eb("L") > 1) == (eb("U") > 1))
        rows.append(dict(
            id=cid, kind=kind, tier=tier, length_km=c.get("length_km", 0.0),
            cost_mean=float(budget_cost.mean()), cost_p5=q(budget_cost, 5), cost_p50=q(budget_cost, 50), cost_p80=q(budget_cost, 80), cost_p95=q(budget_cost, 95),
            capital_p50=q(cost["capital"], 50), operating_p50=q(cost["operating"], 50),
            fiscal_transfer_p50=q(cost["fiscal_transfer"], 50) if "fiscal_transfer" in cost else None,
            benefit_p50=q(pvb, 50), eqbenefit_mean=float(pvb_eq.mean()), eqbenefit_p50=q(pvb_eq, 50),
            bcr_p5=q(bcr, 5) if kind != "fare_integration" else None, bcr_p50=q(bcr, 50) if kind != "fare_integration" else None, bcr_p95=q(bcr, 95) if kind != "fare_integration" else None,
            eqbcr_p50=q(eqbcr, 50) if kind != "fare_integration" else None,
            p_bcr_gt1=float(np.mean(bcr > 1)) if kind != "fare_integration" else None,
            ce_p50=q(ce, 50), boardings_day=None if np.isnan(boards) else float(boards),
            d_jobs60=float(np.mean([e["L"]["d_jobs60_popmean"], e["U"]["d_jobs60_popmean"]])),
            d_jobs60_q5=float(np.mean([e["L"]["d_jobs60_q5_popmean"], e["U"]["d_jobs60_q5_popmean"]])),
            pop_improved=float(np.mean([e["L"]["pop_improved"], e["U"]["pop_improved"]])),
            benefit_min_day_L=float(e["L"]["benefit_min_day"]), benefit_min_day_U=float(e["U"]["benefit_min_day"]),
            robust_sign=robust, detail=detail,
            hist=dict(zip(["counts", "edges"], [x.tolist() for x in np.histogram(budget_cost, bins=40, range=(q(budget_cost, 0.5), q(budget_cost, 99.5)))])),
        ))
    res = pd.DataFrame(rows)

    # ---- H7: fare integration vs median infrastructure cost-effectiveness
    infra = [k for k in draws if meta[k]["kind"] != "fare_integration"]
    fare = [k for k in draws if meta[k]["kind"] == "fare_integration"]
    ce_infra = np.vstack([draws[k]["ce"] for k in infra])
    med_infra = np.median(ce_infra, axis=0)
    h7 = {}
    for k in fare:
        p = float(np.mean(draws[k]["ce"] > med_infra))
        h7 = {"candidate": k, "P_fare_CE_gt_median_infra": p, "supported": p > 0.8,
              "fare_ce_p50": float(np.median(draws[k]["ce"])), "median_infra_ce_p50": float(np.median(med_infra)),
              "share_infra_beaten_p50": float(np.mean(np.median(draws[k]["ce"]) > np.median(ce_infra, axis=1)))}
    # Post hoc (labeled as such in the paper): money-metric bound. Forgone
    # transfer fares return to riders peso for peso; valued at the routing
    # value of time and weighted by the rider-weighted mean equity weight,
    # each MXN million of subsidy yields wbar * 1e6 / VOT equity-weighted hours.
    import geopandas as gpd
    from config import PROC
    z = gpd.read_file(PROC / "zones.gpkg", layer="ageb")
    z = z[z.POBTOT.fillna(0) > 0].reset_index(drop=True)
    mg = z.marg.fillna(z.marg.median()).values
    w = 1 + mg / mg.mean()
    Qm = 0.5 * (np.load(PROC / "T_L_transit.npy") + np.load(PROC / "T_U_transit.npy"))
    wbar = float((Qm.sum(axis=1) * w).sum() / Qm.sum())
    h7["post_hoc_money_metric"] = {"rider_weighted_equity_weight": wbar,
                                   "ce_eq_hours_per_mxn_million": wbar * 1e6 / A["routing"]["vot_transit_mxn_h"],
                                   "note": "Post hoc bound; not the pre-registered test."}
    save_json(h7, RESULTS / "h7.json")

    # ---- Portfolios (exclude fare integration from the capital budget: it is
    # an operating subsidy program; it is reported alongside).
    port = {}
    cand = res[res.kind != "fare_integration"].reset_index(drop=True)
    for B in P["budgets_mxn"]:
        prob = pulp.LpProblem("portfolio", pulp.LpMaximize)
        x = {i: pulp.LpVariable(f"x{i}", cat="Binary") for i in cand.index}
        prob += pulp.lpSum(x[i] * cand.loc[i, "eqbenefit_mean"] for i in cand.index)
        prob += pulp.lpSum(x[i] * cand.loc[i, "cost_p80"] for i in cand.index) <= B
        # Mutually exclusive alternatives: candidates sharing > 50% alignment
        for a, b in P.get("exclusive_pairs", []):
            ia = cand.index[cand.id == a]; ib = cand.index[cand.id == b]
            if len(ia) and len(ib):
                prob += x[ia[0]] + x[ib[0]] <= 1
        prob.solve(pulp.PULP_CBC_CMD(msg=False))
        sel = [cand.loc[i, "id"] for i in cand.index if x[i].value() > 0.5]
        tot_cost = sum(draws[k]["cost"] for k in sel) if sel else np.zeros(N)
        tot_ben = sum(draws[k]["eqben"] for k in sel) if sel else np.zeros(N)
        port[str(int(B))] = {"budget": B, "ids": sel, "cost_mean": float(np.mean(tot_cost)), "cost_p80": float(np.percentile(tot_cost, 80)),
                             "eqbenefit_sum": float(np.mean(tot_ben)), "p_positive": float(np.mean(tot_ben > tot_cost)), "status": pulp.LpStatus[prob.status]}
    save_json(port, RESULTS / "portfolios.json")
    save_json(res.to_dict(orient="records"), RESULTS / "appraisal.json")
    show = res[["id", "tier", "length_km", "cost_p50", "bcr_p50", "eqbcr_p50", "p_bcr_gt1", "ce_p50", "boardings_day", "d_jobs60", "robust_sign"]]
    with pd.option_context("display.width", 200, "display.max_columns", 20):
        print(show.sort_values("eqbcr_p50", ascending=False).to_string())
    print("H7", h7)
    print(json.dumps(port, indent=1))


if __name__ == "__main__":
    main()
