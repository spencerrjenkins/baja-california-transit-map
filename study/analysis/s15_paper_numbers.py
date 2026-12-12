"""Step 15 - Generate the paper's numbers and tables from the result files.

Writes study/paper/numbers.tex (one LaTeX macro per reported quantity) and
study/paper/tables/*.tex, so that no number in the paper is typed by hand.
US conventions: comma thousands separators, period decimals, "percent" via \\%.
"""
from __future__ import annotations

import json

import numpy as np

from config import STUDY, RESULTS, PROC, RESEARCH

P = STUDY / "paper"
TAB = P / "tables"
TAB.mkdir(parents=True, exist_ok=True)
J = lambda n: json.loads((RESULTS / n).read_text())
TIER = {"bus_service": "Frequent bus", "bus_lane": "Bus lanes", "brt": "Full BRT", "feeder": "Minibus feeder", "cable": "Aerial cable",
        "rail": "Commuter rail", "fare_integration": "Fare integration"}


def pct(x, d=1):
    return f"{100 * x:.{d}f}\\%"


def num(x, d=0):
    return f"{x:,.{d}f}"


def k(x):
    return f"{x / 1000:,.0f},000" if x >= 10000 else num(x)


def mxn(x):
    a = abs(x)
    if a >= 1e9:
        return f"{x / 1e9:.2f}~B"
    return f"{x / 1e6:,.0f}~M"


def tex_escape(s: str) -> str:
    for a, b in (("&", "\\&"), ("%", "\\%"), ("#", "\\#"), ("_", "\\_")):
        s = s.replace(a, b)
    return s


def main() -> None:
    comm = J("commute_stats.json")["metro"]
    sup = J("supply_completeness.json")
    h1 = J("h1_staff_transport.json")
    acc = J("access_summary.json")
    hyp = J("hypotheses.json")
    dem = {s: J(f"demand_{s}.json") for s in "LU"}
    appr = J("appraisal.json")
    port = J("portfolios.json")
    h7 = J("h7.json")
    labels = J("candidate_labels.json")
    sens = J("sensitivity.json") if (RESULTS / "sensitivity.json").exists() else None
    zs = json.loads((PROC / "zones_summary.json").read_text())
    gi = json.loads((PROC / "street_graph_info.json").read_text())
    fx = json.loads((RESEARCH / "cost_parameters.json").read_text())["fx_mxn_per_usd"]
    e = lambda key: comm[key]["estimate"]
    c = lambda key: comm[key]["ci95"]
    holm = hyp["holm_adjusted_p"]
    eqp = hyp["equity_profile"]
    H5, H8 = hyp["H5"], hyp["H8"]
    tL, tU = acc["jobs_L_time_60_popweighted_mean"], acc["jobs_U_time_60_popweighted_mean"]
    car = acc["jobs_car_60_popweighted_mean"]
    gL = acc["jobs_L_gcost_60_popweighted_mean"]
    q1, q5 = eqp["L"]["Q1 (least)"], eqp["L"]["Q5 (most)"]
    byid = {r["id"]: r for r in appr}
    infra = [r for r in appr if r["kind"] != "fare_integration"]
    fare = next(r for r in appr if r["kind"] == "fare_integration")

    M = {}
    M["NPop"] = num(zs["pop_urban_ageb"])
    M["NZones"] = num(zs["n_ageb_populated"])
    M["NBlocks"] = num(zs["n_blocks"])
    M["NJobs"] = num(zs["denue_jobs_estimate"])
    M["NEstab"] = num(zs["denue_establishments"])
    M["NStreetNodes"] = num(gi["nodes"])
    M["NCongFactor"] = f"{gi['congestion_factor']:.2f}"
    M["NStaffShare"] = pct(e("share_school_transport"), 1)
    M["NStaffShareCI"] = f"{100 * c('share_school_transport')[0]:.1f}--{100 * c('share_school_transport')[1]:.1f}\\%"
    M["NPublicShare"] = pct(e("share_any_public"), 1)
    M["NPublicShareCI"] = f"{100 * c('share_any_public')[0]:.1f}--{100 * c('share_any_public')[1]:.1f}\\%"
    M["NBusShare"] = pct(e("share_bus_combi_colectivo"), 1)
    M["NCarShare"] = pct(e("share_car"), 1)
    M["NWalkShare"] = pct(e("share_walk"), 1)
    M["NMeanTimePublic"] = f"{e('mean_time_public'):.1f}"
    M["NMeanTimeCar"] = f"{e('mean_time_car'):.1f}"
    M["NOverSixtyPublic"] = pct(e("share_over_60_public"), 1)
    M["NOverSixtyCar"] = pct(e("share_over_60_car"), 1)
    M["NUSWorkers"] = num(round(e("workers_in_usa"), -2))
    M["NNCommuters"] = num(comm["n_unweighted_commuters"])
    M["NHoneN"] = num(h1["municipal_n"])
    M["NHoneNatN"] = num(h1["national"]["n_adult_commuters_unweighted"])
    M["NHoneR"] = f"{h1['weighted_pearson_r']:.2f}"
    M["NHoneRho"] = f"{h1['spearman_rho']:.2f}"
    M["NHoneSlope"] = f"{h1['wls_slope']:.2f}"
    M["NHoneSlopeCI"] = f"{h1['wls_slope_ci95'][0]:.2f}--{h1['wls_slope_ci95'][1]:.2f}"
    M["NHoneFE"] = f"{h1['fe_slope']:.2f}"
    M["NHoneFECI"] = f"{h1['fe_slope_ci95'][0]:.2f}--{h1['fe_slope_ci95'][1]:.2f}"
    M["NHoneRtwo"] = f"{h1['wls_r2']:.2f}"
    M["NHoneConc"] = f"{h1['national']['H1a_concentration_ratio']:.1f}"
    M["NHoneManufCodeSeven"] = pct(h1["national"]["share_manuf_among_code07"], 0)
    M["NHoneManufAll"] = pct(h1["national"]["share_manuf_among_all"], 0)
    M["NHoneRank"] = str(h1["tijuana_rank_among_large"])
    M["NHoneLarge"] = str(h1["large_municipalities"])
    M["NComplMass"] = pct(sup["route_count_completeness_mass"], 0)
    M["NComplTaxi"] = pct(sup["route_count_completeness_taxi"], 0)
    M["NComplKmMass"] = pct(sup["route_km_completeness_mass"], 0)
    M["NComplKmTaxi"] = pct(sup["route_km_completeness_taxi"], 0)
    M["NDocMass"] = str(sup["tijuana_documented_mass_routes"])
    M["NDocTaxi"] = str(sup["tijuana_documented_taxi_routes"])
    M["NDocPatterns"] = str(sup["documented_patterns_metro"])
    M["NCovDoc"] = pct(sup["coverage200_documented"]["any_general_public"], 0)
    M["NCovDocTaxi"] = pct(sup["coverage200_documented"]["route_taxi"], 0)
    M["NCovDocMicro"] = pct(sup["coverage200_documented"]["microbus"], 0)
    M["NCovOffTaxi"] = pct(sup["coverage200_official"]["route_taxi"], 0)
    M["NCovOffMicro"] = pct(sup["coverage200_official"]["microbus"], 0)
    M["NAccCarSixty"] = k(car)
    M["NAccTransitSixtyL"] = k(tL)
    M["NAccTransitSixtyU"] = k(tU)
    M["NAccTransitGcost"] = k(gL)
    M["NAccRatio"] = f"{car / tL:.1f}"
    M["NAccCarThirty"] = k(acc["jobs_car_30_popweighted_mean"])
    M["NAccTransitThirty"] = k(acc["jobs_L_time_30_popweighted_mean"])
    M["NWalkFiveL"] = pct(acc["pop_share_walk_le_5min_L"], 0)
    M["NWalkFiveU"] = pct(acc["pop_share_walk_le_5min_U"], 0)
    M["NWalkTenL"] = pct(acc["pop_share_walk_le_10min_L"], 0)
    M["NWalkTenU"] = pct(acc["pop_share_walk_le_10min_U"], 0)
    M["NQoneAcc"] = k(q1)
    M["NQfiveAcc"] = k(q5)
    M["NQgap"] = pct(1 - q5 / q1, 0)
    M["NNoCarQone"] = pct(eqp["nocar_share"]["Q1 (least)"], 0)
    M["NNoCarQfive"] = pct(eqp["nocar_share"]["Q5 (most)"], 0)
    for s in "LU":
        S = "" if s == "L" else "U"
        M[f"NHthreeRho{S}"] = f"{hyp['H3_' + s]['spearman_rho']:.2f}"
        M[f"NHfourRho{S}"] = f"{hyp['H4_' + s]['spearman_rho']:.2f}"
    h3, h4 = hyp["H3_L"], hyp["H4_L"]
    M["NHthreeOLS"] = f"{h3['ols_coef']['marg']:.2f}"
    M["NHthreeOLSp"] = f"{h3['ols_p']['marg']:.4f}"
    M["NHthreeSEM"] = f"{h3['sem_coef']['marg']:.2f}"
    M["NHthreeSEMse"] = f"{h3['sem_se']['marg']:.2f}"
    M["NHthreeHolm"] = f"{holm['H3_L']:.2f}"
    M["NHthreeMoran"] = f"{h3['moran_I_resid']:.2f}"
    M["NHthreeLambda"] = f"{h3['sem_lambda']:.2f}"
    M["NHthreeDist"] = f"{h3['sem_coef']['dist_centro_km']:.3f}"
    M["NHthreeN"] = num(h3["n"])
    M["NHfourOLS"] = f"{h4['ols_coef']['marg']:.2f}"
    M["NHfourSEM"] = f"{h4['sem_coef']['marg']:.2f}"
    M["NHfourSEMse"] = f"{h4['sem_se']['marg']:.2f}"
    M["NHfourHolm"] = f"{holm['H4_L']:.2f}"
    M["NHfourMoran"] = f"{h4['moran_I_resid']:.2f}"
    M["NHfiveOR"] = f"{H5['odds_ratio_per_10pct_slope']:.2f}"
    M["NHfiveCI"] = f"{H5['or_ci95'][0]:.2f}--{H5['or_ci95'][1]:.2f}"
    M["NHfiveN"] = num(H5["n_blocks"])
    M["NHfiveLate"] = pct(H5["share_pop_in_buffer_but_walk_gt5"], 0)
    bands = H5["by_slope_band"]
    M["NHfiveFlat"] = pct(bands["(0, 5]"]["share_late"], 0)
    M["NHfiveSteep"] = pct(bands["(30, 100]"]["share_late"], 0)
    M["NHeightGapPop"] = k(H8["gap_pop"])
    M["NHeightGapShare"] = pct(H8["gap_pop_share"], 1)
    M["NHeightDiff"] = f"{H8['diff_km']:.1f}"
    M["NHeightTecate"] = k(H8["gap_pop_by_municipality"].get("003", 0))
    M["NHeightTijuana"] = k(H8["gap_pop_by_municipality"].get("004", 0))
    M["NHeightRosarito"] = num(H8["gap_pop_by_municipality"].get("005", 0))
    M["NHthreeSummary"] = (f"the most-marginalized fifth of residents reach {pct(1 - q5 / q1, 0)} fewer jobs by transit than the least-marginalized fifth, "
                           "but this gradient is explained by peripheral location rather than by marginalization as such.")
    d = dem["L"]
    M["NHsixTVD"] = f"{d['H6a_tvd']:.3f}"
    M["NHsixAC"] = num(d["H6b_agua_caliente_model_boardings_day"])
    M["NHsixACU"] = num(dem["U"]["H6b_agua_caliente_model_boardings_day"])
    M["NHsixRatio"] = f"{d['H6b_ratio']:.2f}"
    M["NHsixSITT"] = f"{d['H6c_sitt_boardings_per_km']:.0f}"
    M["NHsixACkm"] = f"{d['H6c_ac_boardings_per_km']:.0f}"
    M["NBetaTransit"] = f"{d['beta']['transit']:.3f}"
    M["NBetaCar"] = f"{d['beta']['car']:.3f}"
    M["NBoardPerTrip"] = f"{d['boardings_per_trip_model']:.2f}"
    M["NHsevenP"] = f"{h7['P_fare_CE_gt_median_infra']:.2f}"
    M["NHsevenShareBeaten"] = pct(h7["share_infra_beaten_p50"], 0)
    M["NHsevenVerdict"] = "supported" if h7["supported"] else "not supported"
    M["NHsevenVerdictCap"] = "Supported" if h7["supported"] else "Not supported"
    M["NCandTotal"] = str(len(appr))
    M["NCandGone"] = str(sum(r["kind"] == "corridor" for r in appr))
    M["NCandGtwo"] = str(sum(r["kind"] == "feeder" for r in appr))
    M["NCandGthree"] = str(sum(r["kind"] == "cable" for r in appr))
    M["NCandBCRgtOne"] = str(sum(r["bcr_p50"] > 1 for r in infra))
    M["NCandEqBCRgtOne"] = str(sum(r["eqbcr_p50"] > 1 for r in infra))
    M["NCandRobust"] = str(sum(bool(r["robust_sign"]) for r in appr))
    M["NFareCost"] = mxn(fare["cost_p50"])
    M["NFareCostUSD"] = f"{fare['cost_p50'] / fx / 1e6:,.0f}"
    M["NFareTransfer"] = mxn(fare["fiscal_transfer_p50"]) if fare.get("fiscal_transfer_p50") else "--"
    M["NFareCE"] = f"{fare['ce_p50']:,.0f}"
    M["NInfraCEmed"] = f"{np.median([r['ce_p50'] for r in infra]):,.0f}"
    M["NFareBenefit"] = mxn(fare["eqbenefit_p50"])
    M["NFareDjobs"] = num(fare["d_jobs60"])
    M["NFX"] = f"{fx:.1f}"
    for b, p in port.items():
        tag = {"1000000000": "One", "3000000000": "Three", "6000000000": "Six"}[b]
        M[f"NPort{tag}N"] = str(len(p["ids"]))
        M[f"NPort{tag}Cost"] = mxn(p["cost_mean"])
        M[f"NPort{tag}CostUSD"] = f"{p['cost_mean'] / fx / 1e6:,.0f}"
        M[f"NPort{tag}Ppos"] = pct(p["p_positive"], 0)
        M[f"NPort{tag}Ratio"] = f"{p.get('interaction_ratio', float('nan')):.2f}"
        M[f"NPort{tag}Ids"] = ", ".join(p["ids"])
    best = max(infra, key=lambda r: r["eqbcr_p50"])
    M["NBestId"] = best["id"]
    M["NBestLabel"] = tex_escape(labels[best["id"]]["label"])
    M["NBestEqBCR"] = f"{best['eqbcr_p50']:.1f}"
    rail = next((r for r in appr if r["kind"] == "rail"), None)
    if rail:
        M["NRailCost"] = mxn(rail["cost_p50"])
        M["NRailBCR"] = f"{rail['bcr_p50']:.2f}"
        M["NRailP"] = pct(rail["p_bcr_gt1"], 0)
        M["NRailBoard"] = num(rail.get("boardings_day") or 0)
    p3 = port["3000000000"]
    M["NExecSummary"] = (f"Free transfers between all routes have a {pct(h7['P_fare_CE_gt_median_infra'], 0)} probability of being more cost-effective than the median infrastructure project, "
                         f"and a MXN~3~billion (about US\\${3e9 / fx / 1e6:,.0f}~million) 30-year program selects {len(p3['ids'])} projects with a {pct(p3['p_positive'], 0)} probability that equity-weighted benefits exceed costs.")
    if sens:
        s_ = sens["summary"]
        M["NSensAccLo"] = k(s_["jobs60_transit_range"][0])
        M["NSensAccHi"] = k(s_["jobs60_transit_range"][1])
        M["NSensRatioLo"] = f"{s_['car_transit_ratio_range'][0]:.1f}"
        M["NSensRatioHi"] = f"{s_['car_transit_ratio_range'][1]:.1f}"
        M["NSensRhoLo"] = f"{s_['h3_rho_range'][0]:.2f}"
        M["NSensRhoHi"] = f"{s_['h3_rho_range'][1]:.2f}"
        M["NSensQLo"] = f"{s_['q5_q1_range'][0]:.2f}"
        M["NSensQHi"] = f"{s_['q5_q1_range'][1]:.2f}"

    with open(P / "numbers.tex", "w", encoding="utf-8") as f:
        f.write("% Auto-generated by study/analysis/s15_paper_numbers.py. Do not edit.\n")
        for kk, v in M.items():
            f.write(f"\\newcommand{{\\{kk}}}{{{v}}}\n")

    # ---------------- tables
    rows = []
    f2 = lambda x: "--" if x is None else f"{x:.2f}"
    p0 = lambda x: "--" if x is None else f"{100 * x:.0f}"
    for r in sorted(appr, key=lambda r: (r["kind"] != "fare_integration", -(r["eqbcr_p50"] or 0))):
        lab = tex_escape(labels.get(r["id"], {}).get("label", r["id"]))
        if len(lab) > 58:
            lab = lab[:56] + "…"
        rows.append(f"{r['id']} & {lab} & {TIER.get(r['tier'], r['tier'])} & {r['length_km']:.1f} & {r['cost_p50'] / 1e6:,.0f} & "
                    f"{r['cost_p5'] / 1e6:,.0f}--{r['cost_p95'] / 1e6:,.0f} & {f2(r['bcr_p50'])} & {f2(r['eqbcr_p50'])} & {p0(r['p_bcr_gt1'])} & "
                    f"{(r.get('boardings_day') or 0):,.0f} & {'Y' if r['robust_sign'] else 'N'} \\\\")
    (TAB / "candidates.tex").write_text("\n".join(rows) + "\n", encoding="utf-8")

    rows = []
    for b, p in port.items():
        rows.append(f"{int(b) / 1e9:.0f} & {len(p['ids'])} & {', '.join(p['ids'])} & {p['cost_mean'] / 1e6:,.0f} & {p['cost_p80'] / 1e6:,.0f} & "
                    f"{p['eqbenefit_sum'] / 1e6:,.0f} & {(p.get('eqbenefit_joint') or float('nan')) / 1e6:,.0f} & {100 * p['p_positive']:.0f} \\\\")
    (TAB / "portfolios.tex").write_text("\n".join(rows) + "\n", encoding="utf-8")

    if sens:
        rows = [f"{tex_escape(r['label'])} & {r['jobs60_transit']:,.0f} & {r['jobs60_transit_gcost']:,.0f} & {r['car_transit_ratio']:.2f} & {r['h3_spearman_rho']:.3f} & {r['q5_q1_ratio']:.2f} \\\\"
                for r in sens["variants"]]
        (TAB / "sensitivity.tex").write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(len(M), "macros written")


if __name__ == "__main__":
    main()
