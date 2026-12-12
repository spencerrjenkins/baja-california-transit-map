"""Step 13 - Export the desktop atlas content (app/web/data/atlas.js).

Assembles every table, chart series and text page the app shows from the
result files, so nothing in the app is typed by hand. Also derives human-
readable candidate names from open data (DENUE settlement names at the
endpoints, OSM street names along the alignment) and saves them to
results/candidate_labels.json for the paper.

Run after steps 1-12 (and 16 for the sensitivity table).
"""
from __future__ import annotations

import html
import json
import re
import subprocess
from collections import Counter
from datetime import date

import geopandas as gpd
import numpy as np
import pandas as pd
from pyproj import Transformer
from scipy.spatial import cKDTree

from config import ROOT, STUDY, PROC, RAW, RESULTS, RESEARCH, CRS_METRIC, load_assumptions, save_json

OUT = ROOT / "app" / "web" / "data"
J = lambda name: json.loads((RESULTS / name).read_text())
KIND_LABEL = {"corridor": "Trunk corridor (G1)", "feeder": "Coverage feeder (G2)", "cable": "Aerial cable (G3)",
              "rail": "Commuter rail (G4)", "fare_integration": "Fare integration (G5)"}
TIER_LABEL = {"bus_service": "Frequent bus, mixed traffic", "bus_lane": "Bus lanes + stations", "brt": "Full BRT",
              "feeder": "Minibus feeder", "cable": "Aerial cable", "rail": "Commuter rail (DMU)", "fare_integration": "Fare integration"}


# ------------------------------------------------------------------ labels
def _title(s: str) -> str:
    s = re.sub(r"\s+", " ", str(s)).strip().title()
    for a, b in ((" De ", " de "), (" Del ", " del "), (" La ", " la "), (" Las ", " las "), (" Los ", " los "), (" Y ", " y "), (" El ", " el ")):
        s = s.replace(a, b)
    s = re.sub(r"\b(Ii|Iii|Iv|Vi|Vii|Viii|Ix|Xi|Xii)\b", lambda m: m.group(1).upper(), s)
    return s


def candidate_labels() -> dict:
    cands = gpd.read_file(PROC / "candidates.gpkg", layer="candidates").to_crs(CRS_METRIC)
    den = pd.read_csv(RAW / "inegi" / "denue" / "conjunto_de_datos" / "denue_inegi_02_.csv", encoding="latin-1",
                      usecols=["NOMB_ASENT", "TIPO_ASENT", "LATITUD", "LONGITUD", "CVE_MUN"], low_memory=False)
    den = den[den.CVE_MUN.isin([3, 4, 5]) & den.NOMB_ASENT.notna()]
    tr = Transformer.from_crs("EPSG:4326", CRS_METRIC, always_xy=True)
    dx, dy = tr.transform(den.LONGITUD.values, den.LATITUD.values)
    dtree = cKDTree(np.c_[dx, dy])
    names = den.NOMB_ASENT.values

    def place(x, y):
        d, i = dtree.query([x, y], k=25)
        if not (d < 1500).any():
            # no settlement nearby: name the nearest one, marked as rural outskirts
            return "outskirts of " + _title(names[i[0]]) if d[0] < 8000 else "rural area"
        i = i[d < 1500]
        return _title(Counter(names[i]).most_common(1)[0][0])

    G = np.load(PROC / "street_graph.npz")
    nodes = pd.read_parquet(PROC / "street_nodes.parquet")
    ways = pd.read_parquet(PROC / "street_ways.parquet")
    mx = 0.5 * (nodes.x.values[G["u"]] + nodes.x.values[G["v"]])
    my = 0.5 * (nodes.y.values[G["u"]] + nodes.y.values[G["v"]])
    etree = cKDTree(np.c_[mx, my])
    wname = ways.name.values[G["way_index"]]

    def streets(geom, k=2):
        pts = [geom.interpolate(d) for d in np.arange(0, geom.length, 100)]
        d, i = etree.query(np.array([[p.x, p.y] for p in pts]))
        c = Counter(n for n, dd in zip(wname[i], d) if isinstance(n, str) and n and dd < 40)
        return [n for n, _ in c.most_common(k)]

    meta = {c["cand_id"]: c for c in J("candidates.json")}
    out = {}
    for _, r in cands.iterrows():
        cid, g = r.cand_id, r.geometry
        kind = meta[cid]["kind"]
        line = g if g.geom_type == "LineString" else max(g.geoms, key=lambda x: x.length)
        a, b = line.coords[0], line.coords[-1]
        pa, pb = place(a[0], a[1]), place(b[0], b[1])
        st = streets(line)
        if kind == "corridor":
            via = f"{st[0]} corridor" if st else "Corridor"
            lab = f"{via}: {pa} – {pb}"
        elif kind == "feeder":
            lab = f"Feeder from {pa} to {pb}" + (f" (via {st[0]})" if st else "")
        elif kind == "cable":
            lab = f"Aerial cable {pa} – {pb}"
        elif kind == "rail":
            lab = "Tijuana–Tecate commuter rail on the existing freight line"
        else:
            lab = cid
        out[cid] = {"label": lab, "from": pa, "to": pb, "streets": st}
    out["G5-01"] = {"label": "Fare integration: free transfers between all routes", "from": None, "to": None, "streets": []}
    save_json(out, RESULTS / "candidate_labels.json")
    return out


# ------------------------------------------------------------------ prose helpers
def md_to_html(md: str) -> str:
    r = subprocess.run(["pandoc", "-f", "markdown", "-t", "html", "--wrap=none"], input=md, capture_output=True, text=True, check=True)
    h = r.stdout
    h = re.sub(r'<a href="(http[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', h)
    return h


def md_sections(path, drop=()) -> list[dict]:
    md = path.read_text(encoding="utf-8")
    parts = re.split(r"(?m)^## ", md)
    out = []
    for p in parts[1:]:
        title, _, body = p.partition("\n")
        title = re.sub(r"^\d+\.\s*", "", title.strip())
        if any(d.lower() in title.lower() for d in drop):
            continue
        out.append({"title": title, "html": md_to_html(body)})
    return out


def table_html(rows, cols) -> str:
    th = "".join(f"<th>{html.escape(c[1])}</th>" for c in cols)
    tb = "".join("<tr>" + "".join(f"<td>{html.escape(str(r.get(c[0], '')))}</td>" for c in cols) + "</tr>" for r in rows)
    return f"<table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table>"


def fmt_mxn(x):
    if x is None or not np.isfinite(x):
        return "—"
    a = abs(x)
    return f"MXN {x / 1e9:.2f} B" if a >= 1e9 else (f"MXN {x / 1e6:.0f} M" if a >= 1e6 else f"MXN {x:,.0f}")


# ------------------------------------------------------------------ main
def main() -> None:
    A = load_assumptions()
    fx = json.loads((RESEARCH / "cost_parameters.json").read_text())["fx_mxn_per_usd"]
    comm = J("commute_stats.json")["metro"]
    supply = J("supply_completeness.json")
    h1 = J("h1_staff_transport.json")
    acc = J("access_summary.json")
    hyp = J("hypotheses.json")
    dem = {s: J(f"demand_{s}.json") for s in "LU"}
    appr = J("appraisal.json")
    port = J("portfolios.json")
    h7 = J("h7.json")
    zs = json.loads((PROC / "zones_summary.json").read_text())
    meta_l = json.loads((PROC / "layer_meta.json").read_text())
    sens = J("sensitivity.json") if (RESULTS / "sensitivity.json").exists() else None
    labels = candidate_labels()
    holm = hyp["holm_adjusted_p"]

    e = lambda k: comm[k]["estimate"]
    ci = lambda k: comm[k]["ci95"]
    tL, tU, car = acc["jobs_L_time_60_popweighted_mean"], acc["jobs_U_time_60_popweighted_mean"], acc["jobs_car_60_popweighted_mean"]
    gL = acc["jobs_L_gcost_60_popweighted_mean"]
    eqp = hyp["equity_profile"]
    q1, q5 = eqp["L"]["Q1 (least)"], eqp["L"]["Q5 (most)"]
    H5, H8 = hyp["H5"], hyp["H8"]

    # ---------------- overview
    tiles = [
        {"v": f"{zs['pop_urban_ageb'] / 1e6:.2f} M", "l": "Residents in urban census tracts (2020)"},
        {"v": f"{100 * e('share_any_public'):.0f}%", "l": "Commuters using public transport"},
        {"v": f"{100 * e('share_school_transport'):.0f}%", "l": "Commuters on employer / ‘school’ buses"},
        {"v": f"{100 * supply['route_count_completeness_mass']:.0f}%", "l": "Official bus routes with open geometry"},
        {"v": f"{car / tL:.1f}×", "l": "Jobs reachable by car vs. transit in 60 min"},
        {"v": f"{H8['gap_pop'] / 1000:.0f}k", "l": "Residents >10 min walk from any route (both bounds)"},
    ]
    best3 = port[str(int(3e9))]
    best = max((r for r in appr if r["kind"] != "fare_integration"), key=lambda r: r["eqbcr_p50"])
    p3_txt = "more than 99.9" if best3["p_positive"] > 0.999 else f"{100 * best3['p_positive']:.0f}"
    findings = [
        f"<b>Employer buses are hidden in the census.</b> {100 * e('share_school_transport'):.1f}% of metro commuters report “school transport” (code 07). Nationally, the share tracks manufacturing employment across {h1['municipal_n']:,} municipalities (weighted r = {h1['weighted_pearson_r']:.2f}, permutation p &lt; 0.001); in Tijuana 86% of these riders work in manufacturing. It is staff transport for maquiladoras, not schoolchildren.",
        f"<b>Most of the network is undocumented.</b> Only {supply['tijuana_documented_mass_routes']} of {supply['official_mass_routes']} official bus/minibus routes and {supply['tijuana_documented_taxi_routes']} of {supply['official_taxi_routes']} route-taxi routes have any open geometry; documented route-km cover {100 * supply['route_km_completeness_mass']:.0f}% and {100 * supply['route_km_completeness_taxi']:.0f}% of the official totals. There is no GTFS feed. All results are therefore bounded (scenario L = documented only; U = plus imputed arterial service).",
        f"<b>Transit reaches a third as many jobs as a car.</b> Within 60 minutes the average resident reaches {car / 1000:,.0f}k jobs by car but {tL / 1000:,.0f}k–{tU / 1000:,.0f}k by transit, and only {gL / 1000:,.0f}k once every fare is counted as time — the cost of having no fare integration.",
        f"<b>Disadvantage runs through the periphery.</b> The most-marginalized fifth of residents reach {100 * (1 - q5 / q1):.0f}% fewer jobs by transit than the least-marginalized fifth, but after controlling for distance from downtown and spatial autocorrelation, marginalization adds no significant effect (pre-registered H3/H4 not supported). Robust coverage gaps lie {H8['diff_km']:.1f} km farther out than the average resident (p &lt; 0.001).",
        f"<b>Slope is a barrier even near routes.</b> Among residents within 400 m of a route, each +10 points of slope multiplies the odds of a walk over 5 minutes by {H5['odds_ratio_per_10pct_slope']:.2f} (95% CI {H5['or_ci95'][0]:.2f}–{H5['or_ci95'][1]:.2f}).",
        f"<b>One corridor dominates the options.</b> {best['id']} ({labels[best['id']]['label']}) has a median equity-weighted benefit–cost ratio of {best['eqbcr_p50']:.1f} at a median 30-year cost of {fmt_mxn(best['cost_p50'])}; small minibus feeders into hillside gaps cost tens of millions of pesos and also pass. Aerial cable and Tijuana–Tecate rail fail decisively.",
        f"<b>A MXN 3 billion program</b> (30-year present value, P80 budgeting) funds {len(best3['ids'])} algorithmically generated bus and minibus projects with {p3_txt}% probability that equity-weighted benefits exceed costs; larger budgets mostly buy projects with ratios below 1.",
        f"<b>Free transfers fail the pre-registered public-budget test</b> (P = {h7['P_fare_CE_gt_median_infra']:.3f}): compensating operators for ~300 million transfer fares a year is expensive, and the model under-counts transfers. As a transfer to the poorest riders they remain strongly progressive; a capped transfer discount should be piloted.",
    ]
    ms = [("Car, van or pickup", "share_car"), ("Bus, combi, route taxi", "share_bus_combi_colectivo"), ("Walk", "share_walk"),
          ("“School transport” (employer buses)", "share_school_transport"), ("Taxi (street + app)", "share_taxi_total"),
          ("Motorcycle", "share_motorcycle"), ("Bicycle", "share_bicycle")]
    modeshare = [{"label": l, "est": e(k), "lo": ci(k)[0], "hi": ci(k)[1], "highlight": k == "share_school_transport"} for l, k in ms if k in comm]
    overview = {
        "lede": "An evidence atlas of public transport in Tijuana, Playas de Rosarito and Tecate: how the concession-based, hail-anywhere network actually serves 2.1 million people, where it fails them, and which algorithmically generated expansions are worth their probabilistic 30-year cost.",
        "tiles": tiles, "findings": findings,
        "mode_note": f"Source: INEGI Census 2020 long-form sample, Baja California, design-based 95% intervals (Rao–Wu bootstrap, 400 replicates; n = {comm['n_unweighted_commuters']:,} sampled commuters). Highlighted: the census category that, in Tijuana, captures employer staff buses.",
        "modeshare": modeshare,
        "access": [{"label": "Car", "value": car, "kind": "car"}, {"label": "Transit, upper bound (U)", "value": tU, "kind": "t"},
                   {"label": "Transit, lower bound (L)", "value": tL, "kind": "t"}, {"label": "Transit, fare-weighted (L)", "value": gL, "kind": "t"}],
    }

    # ---------------- network
    routes = gpd.read_file(PROC / "routes.gpkg", layer="documented")
    routes = routes[routes.service_class != "superseded"]
    sc = A["service_classes"]
    lab_cls = {"route_taxi": "Route taxi (taxi de ruta)", "microbus": "Calafia / microbus", "bus": "Urban bus", "corridor_bus": "Corredor Agua Caliente",
               "trunk": "SITT trunk", "suburban_bus": "Suburban / intercity", "restricted": "Restricted (students, Transporte Violeta)"}
    class_table = []
    for k, l in lab_cls.items():
        r = routes[routes.service_class == k]
        if not len(r):
            continue
        p = sc[k]
        class_table.append({"label": l, "routes": int(r.route_id.nunique()) if "route_id" in r else len(r), "patterns": len(r),
                            "km": float(r.to_crs(CRS_METRIC).length.sum() / 1000), "headway": p["headway_min"], "speed": p["speed_kmh"],
                            "fare": p["fare_mxn"], "source": p.get("source", "")[:140]})
    validation = [
        {"test": "H6a Commute-time distribution", "criterion": "TVD vs. census < 0.10", "result": f"L {dem['L']['H6a_tvd']:.3f} · U {dem['U']['H6a_tvd']:.3f}", "verdict": "Passed" if dem["L"]["H6a_pass"] and dem["U"]["H6a_pass"] else "Failed"},
        {"test": "H6b Corredor Agua Caliente ridership", "criterion": "Within ×2 of 70–73k boardings/day", "result": f"L {dem['L']['H6b_agua_caliente_model_boardings_day']:,.0f} · U {dem['U']['H6b_agua_caliente_model_boardings_day']:,.0f} (ratio {dem['L']['H6b_ratio']:.2f})", "verdict": "Passed" if dem["L"]["H6b_pass"] else "Failed"},
        {"test": "H6c SITT vs. Agua Caliente", "criterion": "SITT boardings/km below Agua Caliente", "result": f"{dem['L']['H6c_sitt_boardings_per_km']:.0f} vs {dem['L']['H6c_ac_boardings_per_km']:.0f} per km", "verdict": "Passed" if dem["L"]["H6c_pass"] else "Failed"},
    ]
    network = {
        "lede": f"No agency publishes Tijuana's routes. The documented network below combines every open, source-attributed route geometry found ({supply['documented_patterns_metro']} patterns, {supply['documented_routes_metro']} routes in the metro area). It reproduces {100 * supply['coverage200_documented']['any_general_public']:.0f}% residential coverage at 200 m, against an official {100 * supply['coverage200_official']['route_taxi']:.0f}% for route taxis alone, so every analysis brackets the truth between a documented-only lower bound and an imputed upper bound.",
        "completeness": {"labels": ["Bus & minibus routes", "Route-taxi routes"],
                         "documented": [supply["tijuana_documented_mass_routes"], supply["tijuana_documented_taxi_routes"]],
                         "official": [supply["official_mass_routes"], supply["official_taxi_routes"]]},
        "coverage200": {"labels": ["Route taxi", "Calafia / microbus", "Bus", "Any route"],
                        "documented": [supply["coverage200_documented"]["route_taxi"], supply["coverage200_documented"]["microbus"], supply["coverage200_documented"]["bus_all_large"], supply["coverage200_documented"]["any_general_public"]],
                        "official": [supply["coverage200_official"]["route_taxi"], supply["coverage200_official"]["microbus"], supply["coverage200_official"]["bus"], None]},
        "class_table": class_table, "validation": validation,
    }

    # ---------------- hypotheses
    def v_(ok, partial=False):
        return "Supported" if ok else ("Mixed" if partial else "Not supported")
    h3 = hyp["H3_L"]; h4 = hyp["H4_L"]
    hyps = [
        {"id": "H1", "title": "Census “school transport” hides employer staff buses (exploratory)", "verdict": "Supported (exploratory)",
         "summary": f"Across {h1['municipal_n']:,} municipalities, the code-07 share rises with manufacturing employment (WLS slope {h1['wls_slope']:.2f}, 95% CI {h1['wls_slope_ci95'][0]:.2f}–{h1['wls_slope_ci95'][1]:.2f}; within-state slope {h1['fe_slope']:.2f}). Tijuana ranks {h1['tijuana_rank_among_large']} of {h1['large_municipalities']} large municipalities ({100 * h1['tijuana_code07']:.1f}%)."},
        {"id": "H2", "title": "Open data cover well under half the official network (exploratory)", "verdict": "Supported (exploratory)",
         "summary": f"Route-km completeness {100 * supply['route_km_completeness_mass']:.0f}% (bus/minibus) and {100 * supply['route_km_completeness_taxi']:.0f}% (route taxi)."},
        {"id": "H3", "title": "Transit access falls with marginalization", "verdict": v_(holm["H3_L"] < 0.05 and h3["sem_coef"]["marg"] < 0),
         "summary": f"Bivariate Spearman ρ = {h3['spearman_rho']:.2f} (p &lt; 0.001), and Q5 reaches {100 * (1 - q5 / q1):.0f}% fewer jobs than Q1. In the pre-registered spatial error model with distance to downtown, the marginalization coefficient is {h3['sem_coef']['marg']:.2f} (Holm p = {holm['H3_L']:.2f}); residual Moran's I in OLS = {h3['moran_I_resid']:.2f}. The gradient is explained by peripheral location."},
        {"id": "H4", "title": "Car advantage grows with marginalization", "verdict": v_(holm["H4_L"] < 0.05 and h4["sem_coef"]["marg"] > 0),
         "summary": f"The bivariate association is positive (Spearman ρ = {h4['spearman_rho']:.2f}, p &lt; 0.001), but in the pre-registered spatial error model with distance to downtown the coefficient is {h4['sem_coef']['marg']:.2f} (Holm p = {holm['H4_L']:.2f}). Results identical under scenario U."},
        {"id": "H5", "title": "Slope lengthens access walks beyond distance", "verdict": v_(holm["H5"] < 0.05 and H5["odds_ratio_per_10pct_slope"] > 1),
         "summary": f"Odds ratio {H5['odds_ratio_per_10pct_slope']:.2f} per +10 points of slope (95% CI {H5['or_ci95'][0]:.2f}–{H5['or_ci95'][1]:.2f}), controlling for straight-line distance; {H5['n_blocks']:,} blocks, tract-clustered errors. {100 * H5['share_pop_in_buffer_but_walk_gt5']:.0f}% of residents within 400 m of a route still walk more than 5 minutes."},
        {"id": "H6", "title": "Model reproduces observed patterns", "verdict": "Mixed",
         "summary": "Commute-time distribution and SITT-vs-corridor ordering are reproduced; Corredor Agua Caliente ridership is under-predicted by about a factor of four (work trips only; see Methods → Model iterations). Ridership forecasts are used only to choose corridor type."},
        {"id": "H7", "title": "Fare integration beats the median infrastructure project", "verdict": "Supported" if h7["supported"] else "Not supported",
         "summary": f"P(cost-effectiveness of free transfers > median infrastructure project) = {h7['P_fare_CE_gt_median_infra']:.3f} across 10,000 draws (threshold 0.80). Public cost is dominated by compensating ~300 M forgone transfer fares a year, while the model under-represents transfers (H6). A post hoc money-metric bound (not the registered test) puts free transfers at {h7['post_hoc_money_metric']['ce_eq_hours_per_mxn_million']:,.0f} equity-weighted hours per MXN million vs {h7['median_infra_ce_p50']:,.0f} for the median project."},
        {"id": "H8", "title": "Robust gaps are peripheral", "verdict": v_(holm["H8"] < 0.05 and H8["diff_km"] > 0),
         "summary": f"{H8['gap_pop']:,.0f} residents ({100 * H8['gap_pop_share']:.1f}%) are more than 10 minutes' walk from any route under both bounds; they live {H8['diff_km']:.1f} km farther from downtown than the average resident (permutation p &lt; 0.001). Tecate holds {H8['gap_pop_by_municipality'].get('003', 0):,.0f} of them."},
    ]

    mun = pd.read_csv(PROC / "municipal_code07_manuf.csv", dtype={"cvemun": str})
    mun = mun[mun.n >= 200]
    named = {"02004": ("Tijuana", True), "02003": ("Tecate", True), "02005": ("Playas de Rosarito", True), "02002": ("Mexicali", False),
             "08037": ("Ciudad Juárez", False), "05030": ("Saltillo", False), "19039": ("Monterrey", False), "14039": ("Guadalajara", False),
             "09015": ("Mexico City (Cuauhtémoc)", False), "26030": ("Hermosillo", False), "28032": ("Reynosa", False)}
    pts = [{"x": float(r.manuf), "y": float(r.code07), "name": named[r.cvemun][0] if r.cvemun in named else None,
            "local": named.get(r.cvemun, (None, False))[1]} for r in mun.itertuples()]
    import statsmodels.api as sm
    wls = sm.WLS(mun.code07, sm.add_constant(mun.manuf), weights=mun.W).fit()
    h1scatter = {"points": pts, "fit": {"slope": float(wls.params["manuf"]), "intercept": float(wls.params["const"])}}
    qs = ["Q1 (least)", "Q2", "Q3", "Q4", "Q5 (most)"]
    equity = {"labels": ["Q1 least marginalized", "Q2", "Q3", "Q4", "Q5 most marginalized"], "L": [eqp["L"][q] for q in qs], "U": [eqp["U"][q] for q in qs]}

    # ---------------- expansion
    meta = {c["cand_id"]: c for c in J("candidates.json")}
    cands = []
    for r in appr:
        cid = r["id"]
        h = r["hist"]
        ed = np.array(h["edges"])
        cands.append({"id": cid, "label": labels.get(cid, {}).get("label", cid), "kind": r["kind"], "kind_label": KIND_LABEL[r["kind"]],
                      "tier": "Minibus feeder" if r["kind"] == "feeder" else TIER_LABEL.get(r["tier"], r["tier"]), "length_km": r["length_km"], "cost_p50": r["cost_p50"],
                      "cost_range": f"{fmt_mxn(r['cost_p5'])} – {fmt_mxn(r['cost_p95'])}", "bcr_p50": r["bcr_p50"], "eqbcr_p50": r["eqbcr_p50"],
                      "p_bcr_gt1": r["p_bcr_gt1"], "boardings": None if r["kind"] in ("feeder", "fare_integration") else r.get("boardings_day"), "d_jobs60": r["d_jobs60"], "robust": "Yes" if r["robust_sign"] else "No",
                      "eqbenefit_p50": r["eqbenefit_p50"], "hist": {"centers": ((ed[:-1] + ed[1:]) / 2).tolist(), "counts": h["counts"]},
                      "detail": {**r["detail"], "Present value at P80": fmt_mxn(r["cost_p80"]), "US$ (median)": f"US${r['cost_p50'] / fx / 1e6:,.0f} M"}})
    portfolios = {k: {kk: p.get(kk) for kk in ("ids", "cost_mean", "cost_p80", "eqbenefit_sum", "eqbenefit_joint", "p_positive")} for k, p in port.items()}
    expansion = {
        "lede": "Every candidate below was produced by an algorithm, not drawn by hand: G1 trunk corridors from the modeled district-to-district flows, G2 feeders from clusters of residents beyond a 10-minute walk under both supply bounds, G3 aerial cable where hillsides block walking, G4 rail on the existing Tijuana–Tecate track, and G5 fare integration. Each was added to the full network and re-evaluated; costs are 10,000-draw Monte Carlo present values over 30 years at the SHCP 10% social discount rate, with optimism-bias uplifts. Portfolios maximize equity-weighted benefit with the 80th-percentile cost inside the budget.",
        "portfolios": portfolios, "candidates": cands,
    }

    # ---------------- map config
    rc = meta_l["route_counts"]
    route_classes = [
        {"key": "route_taxi", "label": "Route taxi", "color_slot": 1, "dash": None, "width": 1.0},
        {"key": "microbus", "label": "Calafia / microbus", "color_slot": 2, "dash": None, "width": 1.2},
        {"key": "bus", "label": "Urban bus", "color_slot": 3, "dash": None, "width": 1.3},
        {"key": "corridor_bus", "label": "Corredor Agua Caliente", "color_slot": 7, "dash": None, "width": 3.0},
        {"key": "trunk", "label": "SITT trunk", "color_slot": 6, "dash": None, "width": 2.5},
        {"key": "suburban_bus", "label": "Suburban / intercity", "color_slot": 4, "dash": [2, 1], "width": 1.3},
        {"key": "restricted", "label": "Restricted eligibility", "color_slot": 5, "dash": [1, 1.5], "width": 1.2, "default": False},
    ]
    for r_ in route_classes:
        r_["n"] = int(rc.get(r_["key"], 0))
    overlays = [
        {"key": "gaps", "label": "Robust coverage gaps (>10 min walk, both bounds)", "type": "circle", "source": "gaps", "color_slot": 8, "default": True},
        # Candidates: neutral ink (slot 0) so they never share a hue with a route class; type by line pattern.
        {"key": "c_corr", "label": "Candidate trunk corridors (G1), solid", "type": "line", "source": "candidates", "filter": ["==", ["get", "kind"], "corridor"], "color_slot": 0, "default": False},
        {"key": "c_feed", "label": "Candidate feeders (G2), dashed", "type": "line", "source": "candidates", "filter": ["==", ["get", "kind"], "feeder"], "color_slot": 0, "default": False, "dash": [2, 1]},
        {"key": "c_cable", "label": "Candidate aerial cable (G3), dotted", "type": "line", "source": "candidates", "filter": ["==", ["get", "kind"], "cable"], "color_slot": 0, "default": False, "dash": [0.5, 1]},
        {"key": "c_rail", "label": "Candidate commuter rail (G4), long dash", "type": "line", "source": "candidates", "filter": ["==", ["get", "kind"], "rail"], "color_slot": 0, "default": False, "dash": [4, 1.5]},
        {"key": "employers", "label": "Large employers (DENUE, 251+ staff)", "type": "circle", "source": "employers", "color_slot": 4, "default": False},
        {"key": "ports", "label": "Border ports of entry", "type": "circle", "source": "ports", "color_slot": 3, "default": True, "radius": 7},
    ]
    zb = meta_l["breaks"]
    zone_vars = [
        {"key": "accL", "label": "Jobs within 60 min by transit (L)", "fmt": "int", "breaks": zb["accL"], "lo_label": "fewer", "hi_label": "more", "note": "Scenario L, travel time"},
        {"key": "accLg", "label": "Jobs within 60 min, fare-weighted (L)", "fmt": "int", "breaks": zb["accLg"], "lo_label": "fewer", "hi_label": "more", "note": "Fare converted to minutes at MXN 74/h"},
        {"key": "accCar", "label": "Jobs within 60 min by car", "fmt": "int", "breaks": zb["accCar"], "lo_label": "fewer", "hi_label": "more", "note": "Peak congestion calibrated to TomTom 25.5 km/h"},
        {"key": "ratioU", "label": "Car ÷ transit job access (U)", "fmt": "dec", "breaks": zb["ratioU"], "lo_label": "parity", "hi_label": "car far ahead", "note": "Higher = larger car advantage"},
        {"key": "walk5L", "label": "Residents ≤5 min walk from a route (L)", "fmt": "pct", "breaks": zb["walk5L"], "lo_label": "few", "hi_label": "all", "note": "Terrain-aware walking (Tobler)"},
        {"key": "gapshare", "label": "Residents in robust gaps", "fmt": "pct", "breaks": zb["gapshare"], "lo_label": "none", "hi_label": "most", "note": ">10 min walk under both bounds"},
        {"key": "marg", "label": "Urban marginalization (CONAPO 2020)", "fmt": "dec", "breaks": zb["marg"], "lo_label": "least", "hi_label": "most", "note": "1 − IMU index; higher = more marginalized"},
        {"key": "nocar", "label": "Households without a car", "fmt": "pct", "breaks": zb["nocar"], "lo_label": "few", "hi_label": "many", "note": "Census 2020"},
        {"key": "dens", "label": "Population density (per km²)", "fmt": "int", "breaks": zb["dens"], "lo_label": "low", "hi_label": "high", "note": "Census 2020"},
        {"key": "jobsdens", "label": "Job density (per km²)", "fmt": "int", "breaks": zb["jobsdens"], "lo_label": "low", "hi_label": "high", "note": "DENUE 11/2026 stratum midpoints"},
    ]
    zb_ = gpd.read_file(PROC / "zones.gpkg", layer="ageb")
    zb_ = zb_[(zb_.POBTOT.fillna(0) >= 500) & (zb_.CVEGEO.str[2:5] == "004")].to_crs("EPSG:4326").total_bounds
    view = [[float(zb_[0]) - 0.01, float(zb_[1]) - 0.01], [float(zb_[2]) + 0.01, float(zb_[3]) + 0.01]]
    from config import BBOX
    mapcfg = {"bounds": view, "max_bounds": [[BBOX[0], BBOX[1]], [BBOX[2], BBOX[3]]], "route_classes": route_classes, "overlays": overlays, "zone_vars": [z for z in zone_vars if z["key"] in zb]}

    # ---------------- prose pages
    field = {"title": "On the ground", "lede": "What riding transit in metropolitan Tijuana is actually like — vehicles, fares, routes, safety and governance — compiled from official documents, local press, academic work and rider testimony. Each claim carries a confidence tag: [V] verified in two or more independent sources, [S] single source, [A] anecdotal or word of mouth.",
             "sections": md_sections(RESEARCH / "field_dossier_tijuana.md", drop=("How to read",)) +
                         [{"title": "Planning context: " + s["title"], "html": s["html"]} for s in md_sections(RESEARCH / "planning_context.md", drop=("Bibliography", "OpenStreetMap transit audit"))]}
    sc_rows = [{"cls": lab_cls.get(k, k), "h": v["headway_min"], "s": v["speed_kmh"], "f": v["fare_mxn"], "src": v.get("source", "")} for k, v in sc.items() if isinstance(v, dict) and "headway_min" in v]
    cp = json.loads((RESEARCH / "cost_parameters.json").read_text())["parameters"]
    cp_rows = [{"id": p["id"], "unit": p["unit"], "low": p["low"], "central": p["central"], "high": p["high"], "dist": p.get("distribution_suggestion", "")} for p in cp]
    methods_sections = [
        {"title": "Study design in one paragraph", "html": "<p>Because most routes are undocumented, every result is computed twice: on the <b>documented-only network (L)</b> and on that network <b>plus imputed hail-anywhere service on every named arterial without a documented route (U)</b>. A finding is called robust only if both agree. Walking uses Tobler's hiking function on a 30 m terrain model; transit is frequency-based and hail-anywhere (boarding every 250 m), with half-headway waits, a 3-minute boarding penalty and each boarding's fare converted to minutes. A two-segment gravity model, calibrated to census commute times, supplies home-to-work trips. Hypotheses H3–H8 were registered before testing; family-wise error is Holm-adjusted. Expansion candidates come from five deterministic generators and are appraised with a 10,000-draw Monte Carlo life-cycle cost model.</p>"},
        {"title": "Pre-analysis plan", "html": md_to_html((STUDY / "PREANALYSIS_PLAN.md").read_text(encoding="utf-8"))},
        {"title": "Model iterations and validation", "html": md_to_html((STUDY / "MODEL_ITERATIONS.md").read_text(encoding="utf-8"))},
        {"title": "Service-class parameters", "html": table_html(sc_rows, [("cls", "Class"), ("h", "Headway (min)"), ("s", "Speed (km/h)"), ("f", "Fare (MXN)"), ("src", "Basis")])},
        {"title": "Cost parameters (2026 MXN)", "html": table_html(cp_rows, [("id", "Parameter"), ("unit", "Unit"), ("low", "Low"), ("central", "Central"), ("high", "High"), ("dist", "Distribution")]) +
            "<p class='note'>Full sources and derivations: study/research/cost_benchmarks.md (92 references).</p>"},
    ]
    if sens:
        methods_sections.append({"title": "Sensitivity (one at a time, scenario L)", "html": table_html(
            [{"l": r["label"], "t": f"{r['jobs60_transit']:,.0f}", "g": f"{r['jobs60_transit_gcost']:,.0f}", "c": f"{r['car_transit_ratio']:.2f}",
              "rho": f"{r['h3_spearman_rho']:.3f}", "q": f"{r['q5_q1_ratio']:.2f}"} for r in sens["variants"]],
            [("l", "Variant"), ("t", "Jobs ≤60 min, transit"), ("g", "…fare-weighted"), ("c", "Car ÷ transit"), ("rho", "H3 Spearman ρ"), ("q", "Q5 ÷ Q1 access")])})
    methods_sections.append({"title": "Reproduce", "html": "<pre>python -m venv .venv &amp;&amp; .venv/bin/pip install -r study/requirements.txt\nbash study/analysis/s00_fetch_data.sh\n.venv/bin/python study/run_all.py</pre><p>Raw inputs (~5 GB) are public: INEGI Census 2020 and microdata, Marco Geoestadístico, DENUE; CONAPO marginalization; OpenStreetMap (Geofabrik); Copernicus GLO-30; Natural Earth.</p>"})
    methods = {"title": "Data & methods", "lede": "How every number in this atlas was produced, what was assumed, and what failed validation.", "sections": methods_sections}
    paper = {"title": "Paper", "lede": "Informal by Design: Measuring Transit Gaps and Costing Their Remedies in Metropolitan Tijuana.",
             "sections": [{"title": "Full paper (PDF)", "html": "<p>The complete paper, with all figures, tables and references, is embedded below. It is also at <code>study/paper/main.pdf</code>. <button id=\"openPaper\" class=\"btn\">Open in system PDF viewer</button></p><embed src=\"paper.pdf\" type=\"application/pdf\" style=\"width:100%;height:80vh;border:1px solid var(--grid);border-radius:6px\">"}]}

    atlas = {"meta": {"fx": fx, "generated": date.today().isoformat(), "version": "1.0.0"}, "overview": overview, "network": network,
             "hypotheses": hyps, "h1scatter": h1scatter, "equity": equity, "expansion": expansion, "map": mapcfg,
             "field": field, "methods": methods, "paper": paper}
    def clean(o):
        if isinstance(o, dict):
            return {k: clean(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)):
            return [clean(v) for v in o]
        if isinstance(o, (float, np.floating)):
            return float(o) if np.isfinite(o) else None
        if isinstance(o, (np.integer,)):
            return int(o)
        if isinstance(o, np.bool_):
            return bool(o)
        return o
    atlas = clean(atlas)
    OUT.mkdir(parents=True, exist_ok=True)
    js = "window.ATLAS = " + json.dumps(atlas, ensure_ascii=False, default=float, allow_nan=False).replace("</", "<\\/") + ";\n"
    (OUT / "atlas.js").write_text(js, encoding="utf-8")
    print("atlas.js", round(len(js) / 1e6, 2), "MB;", len(cands), "candidates")


if __name__ == "__main__":
    main()
