"""Step 14 - Publication figures (PDF + PNG) for the paper and README.

Palette: validated reference palette (blue sequential; fixed-order categorical;
blue/red diverging). Every multi-series figure has a legend; maps carry a
scale bar and north arrow; sources are stated in captions in the paper.
"""
from __future__ import annotations

import json

import geopandas as gpd
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.lines import Line2D

from config import PROC, RESULTS, FIGS, RAW, CRS_METRIC, BBOX

CAT = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
SEQ = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
mpl.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": AXIS, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "axes.grid.axis": "y", "grid.color": GRID, "grid.linewidth": 0.6, "axes.spines.top": False,
                     "axes.spines.right": False, "legend.frameon": False, "figure.dpi": 150, "savefig.bbox": "tight"})
CLS_STYLE = {"route_taxi": (CAT[0], "-", "Route taxi"), "microbus": (CAT[1], "-", "Calafia / microbus"), "bus": (CAT[2], "-", "Urban bus"),
             "corridor_bus": (CAT[6], "-", "Corredor Agua Caliente"), "trunk": (CAT[7], "--", "SITT trunk"), "suburban_bus": (CAT[3], "--", "Suburban bus")}
VIEW = (488000, 3570000, 530000, 3604000)   # metric extent of the urban core (UTM 11N)


def save(fig, name):
    for ax in fig.axes:   # map panels: no projected-coordinate axis labels
        if not len(ax.get_xticks()) and not len(ax.get_yticks()):
            ax.set_xlabel(""); ax.set_ylabel("")
            # Rasterize dense map layers (tens of thousands of polygons and
            # points); text, legend and scale bar stay vector.
            for c in ax.collections + ax.lines:
                c.set_rasterized(True)
    fig.savefig(FIGS / f"{name}.pdf", dpi=300)
    fig.savefig(FIGS / f"{name}.png", dpi=200)
    plt.close(fig)


def basemap(ax, view=VIEW):
    land = gpd.read_file(RAW / "naturalearth" / "ne_10m_land.shp").to_crs(CRS_METRIC)
    bc = gpd.read_file(RAW / "inegi" / "mg" / "conjunto_de_datos" / "02ent.shp").to_crs(CRS_METRIC)
    ax.set_facecolor("#d6e4ef")
    land.plot(ax=ax, color="#ecebe7", linewidth=0)
    bc.plot(ax=ax, color="#fbfaf7", linewidth=0)
    ax.set_xlim(view[0], view[2]); ax.set_ylim(view[1], view[3])
    ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)
    x0, y0 = view[0] + 1500, view[1] + 1500
    ax.plot([x0, x0 + 5000], [y0, y0], color=INK, lw=2)
    ax.text(x0 + 2500, y0 + 500, "5 km (3.1 mi)", ha="center", fontsize=7, color=INK)
    ax.annotate("N", xy=(view[2] - 1500, view[3] - 1200), xytext=(view[2] - 1500, view[3] - 3800), ha="center", fontsize=8,
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1))
    ax.text(view[0] + 22000, view[3] - 1500, "UNITED STATES", fontsize=7, color=INK2, ha="center")


def choropleth(ax, zones, col, breaks, label):
    cmap = ListedColormap(SEQ[: len(breaks)])
    norm = BoundaryNorm(list(breaks) + [np.inf], cmap.N)
    zones.plot(ax=ax, column=col, cmap=cmap, norm=norm, linewidth=0.1, edgecolor="white")
    top = breaks[-1] + (breaks[-1] - breaks[-2])
    sm = mpl.cm.ScalarMappable(norm=BoundaryNorm(list(breaks) + [top], cmap.N), cmap=cmap)
    cb = plt.colorbar(sm, ax=ax, shrink=0.6, pad=0.01, ticks=list(breaks))
    cb.ax.set_yticklabels([f"{b:,.0f}" if b >= 10 else f"{b:g}" for b in breaks[:-1]] + [f"{breaks[-1]:,.0f}+" if breaks[-1] >= 10 else f"{breaks[-1]:g}+"])
    cb.set_label(label, fontsize=8)
    cb.ax.tick_params(labelsize=7)


def fig_study_area():
    zones = gpd.read_file(PROC / "zones.gpkg", layer="ageb")
    r = gpd.read_file(PROC / "routes.gpkg", layer="documented")
    fig, ax = plt.subplots(figsize=(7.2, 6.0))
    basemap(ax)
    zones["d"] = zones.POBTOT / zones.area_km2
    choropleth(ax, zones, "d", [0, 2000, 5000, 8000, 11000, 15000, 20000], "Residents per km² (2020)")
    for cls, (c, ls, lab) in CLS_STYLE.items():
        s = r[r.service_class == cls]
        if len(s):
            s.plot(ax=ax, color=c, linewidth=0.9 if cls not in ("corridor_bus", "trunk") else 1.8, linestyle=ls, alpha=0.85)
    handles = [Line2D([0], [0], color=c, ls=ls, lw=1.6, label=f"{lab} ({(r.service_class == k).sum()})") for k, (c, ls, lab) in CLS_STYLE.items()]
    ax.legend(handles=handles, loc="lower right", fontsize=7, title="Documented patterns", title_fontsize=7)
    ax.set_title("Documented public-transit patterns over population density", fontsize=10, loc="left")
    save(fig, "fig01_study_area")


def fig_completeness():
    s = json.loads((RESULTS / "supply_completeness.json").read_text())
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.8))
    cats = ["Bus/microbus\nroutes", "Route-taxi\nroutes"]
    ax = axes[0]
    doc = [s["tijuana_documented_mass_routes"], s["tijuana_documented_taxi_routes"]]
    off = [s["official_mass_routes"], s["official_taxi_routes"]]
    x = np.arange(2)
    ax.bar(x - 0.2, doc, 0.38, color=CAT[0], label="Documented geometry")
    ax.bar(x + 0.2, off, 0.38, color=CAT[2], label="Official (IMOS 2025)")
    ax.set_xticks(x, cats); ax.set_ylabel("Routes"); ax.legend(fontsize=7)
    ax.set_title("Route count", fontsize=9, loc="left")
    ax = axes[1]
    c = s["coverage200_documented"]; o = s["coverage200_official"]
    labs = ["Route taxi", "Microbus", "Bus"]
    dv = [c["route_taxi"], c["microbus"], c["bus_all_large"]]
    ov = [o["route_taxi"], o["microbus"], o["bus"]]
    x = np.arange(3)
    ax.bar(x - 0.2, np.array(dv) * 100, 0.38, color=CAT[0], label="Documented")
    ax.bar(x + 0.2, np.array(ov) * 100, 0.38, color=CAT[2], label="Official (IMPLAN 2025)")
    ax.set_xticks(x, labs); ax.set_ylabel("% of Tijuana residents within 200 m"); ax.set_ylim(0, 100); ax.legend(fontsize=7)
    ax.set_title("Population coverage (200 m)", fontsize=9, loc="left")
    fig.tight_layout()
    save(fig, "fig02_completeness")


def fig_h1():
    m = pd.read_csv(PROC / "municipal_code07_manuf.csv", dtype={"cvemun": str})
    h = json.loads((RESULTS / "h1_staff_transport.json").read_text())
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    m = m[m.n >= 200]
    ax.scatter(m.manuf * 100, m.code07 * 100, s=np.clip(m.W / 4000, 2, 40), color=AXIS, alpha=0.6, linewidths=0, label="Municipality (size ∝ commuters)")
    import statsmodels.api as sm
    mm = m[m.n >= 200]
    fit = sm.WLS(mm.code07, sm.add_constant(mm.manuf), weights=mm.W).fit()
    xx = np.linspace(0, m.manuf.max(), 50)
    ax.plot(xx * 100, (fit.params["const"] + fit.params["manuf"] * xx) * 100, color=CAT[0], lw=1.5, label=f"Weighted least-squares fit (slope {fit.params['manuf']:.2f})")
    names = {"02004": ("Tijuana", (5, 3)), "02003": ("Tecate", (5, 3)), "02005": ("Rosarito", (-44, 4)), "02002": ("Mexicali", (5, -9)),
             "08037": ("Juárez", (5, 3)), "05030": ("Saltillo", (-34, 5)), "28032": ("Reynosa", (5, 3)),
             "19039": ("Monterrey", (4, 9)), "09015": ("Mexico City (Cuauhtémoc)", (6, -11))}
    for k_, (n, off) in names.items():
        r = m[m.cvemun == k_]
        if len(r):
            col = CAT[1] if k_.startswith("02") else CAT[0]
            ax.scatter(r.manuf * 100, r.code07 * 100, s=36, color=col, edgecolor="white", linewidth=1, zorder=3)
            ax.annotate(n, (r.manuf.iloc[0] * 100, r.code07.iloc[0] * 100), xytext=off, textcoords="offset points", fontsize=7, color=INK)
    ax.scatter([], [], s=36, color=CAT[1], label="Baja California municipality")
    ax.scatter([], [], s=36, color=CAT[0], label="Comparison city")
    ax.set_xlabel("Adult commuters employed in manufacturing (%)")
    ax.set_ylabel("Adult commuters reporting “school transport” (%)")
    ax.legend(fontsize=7, loc="upper left")
    save(fig, "fig03_h1_staff_transport")


def fig_access_maps():
    zones = gpd.read_file(PROC / "zones.gpkg", layer="ageb")
    zones = zones[zones.POBTOT.fillna(0) > 0].reset_index(drop=True)
    acc = pd.read_parquet(RESULTS / "access_baseline.parquet")
    zones["accU"] = acc.jobs_U_time_60.values
    zones["ratio"] = (acc.jobs_car_60.values + 1) / (acc.jobs_U_time_60.values + 1)
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.4))
    for ax, col, br, lab, t in [(axes[0], "accU", [0, 25e3, 75e3, 150e3, 250e3, 350e3, 450e3], "Jobs within 60 min by transit", "Transit job access (scenario U)"),
                                (axes[1], "ratio", [1, 1.5, 2, 3, 5, 8, 15], "Car ÷ transit jobs within 60 min", "Car advantage")]:
        basemap(ax)
        choropleth(ax, zones, col, br, lab)
        ax.set_title(t, fontsize=9, loc="left")
    fig.tight_layout()
    save(fig, "fig04_access_maps")


def fig_equity():
    h = json.loads((RESULTS / "hypotheses.json").read_text())["equity_profile"]
    qs = list(h["L"].keys())
    x = np.arange(len(qs))
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    ax.bar(x - 0.27, [h["L"][q] for q in qs], 0.26, color=CAT[0], label="Transit, scenario L")
    ax.bar(x, [h["U"][q] for q in qs], 0.26, color=CAT[2], label="Transit, scenario U")
    ax.bar(x + 0.27, [h["car"][q] for q in qs], 0.26, color=CAT[1], label="Car")
    ax.set_xticks(x, qs); ax.set_ylabel("Jobs within 60 min (pop.-weighted)")
    ax.yaxis.set_major_formatter(mpl.ticker.FuncFormatter(lambda v, _: f"{v/1000:.0f}k"))
    ax.set_xlabel("CONAPO 2020 urban marginalization quintile")
    ax.legend(fontsize=7, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.12))
    save(fig, "fig05_equity")


def fig_terrain():
    h = json.loads((RESULTS / "hypotheses.json").read_text())["H5"]["by_slope_band"]
    labs = list(h.keys())
    v = [h[k]["share_late"] * 100 for k in labs]
    fig, ax = plt.subplots(figsize=(5.6, 2.8))
    ax.bar(range(len(labs)), v, color=CAT[0], width=0.6)
    ax.set_xticks(range(len(labs)), [l.replace("(", "").replace("]", "").replace(", ", "–") + "%" for l in labs])
    ax.set_xlabel("Local terrain slope at the block (%)")
    ax.set_ylabel("% of residents >5 min walk\n(despite ≤400 m straight-line)")
    save(fig, "fig06_terrain")


def fig_gaps_candidates():
    b = pd.read_parquet(PROC / "block_walk_access.parquet")
    gap = b[(b.walk_min_L > 10) & (b.walk_min_U > 10) & (b["pop"] > 0)]
    cg = gpd.read_file(PROC / "candidates.gpkg", layer="candidates")
    r = gpd.read_file(PROC / "routes.gpkg", layer="documented")
    r = r[r.general_public]
    view = (480000, 3560000, 545000, 3606000)
    fig, ax = plt.subplots(figsize=(7.2, 5.4))
    basemap(ax, view)
    r.plot(ax=ax, color=AXIS, linewidth=0.5)
    ax.scatter(gap.x, gap.y, s=np.clip(gap["pop"] / 40, 1, 20), color=CAT[7], alpha=0.5, linewidths=0, label="Robust coverage gap (block)")
    sty = {"corridor": (CAT[0], "-", 2.2, "G1 trunk corridor"), "feeder": (CAT[2], "-", 1.6, "G2 coverage feeder"),
           "cable": (CAT[6], "-", 2.6, "G3 aerial cable"), "rail": (CAT[1], "--", 2.2, "G4 Tijuana–Tecate rail")}
    for k, (c, ls, lw, lab) in sty.items():
        s = cg[cg.kind == k]
        if len(s):
            s.plot(ax=ax, color=c, linestyle=ls, linewidth=lw)
            for _, row in s.iterrows():
                p = row.geometry.interpolate(0.5, normalized=True)
                ax.text(p.x, p.y, row.cand_id, fontsize=6, color=INK, ha="center", va="bottom")
    handles = [Line2D([0], [0], color=c, ls=ls, lw=lw, label=lab) for c, ls, lw, lab in sty.values()]
    handles += [Line2D([0], [0], marker="o", color="w", markerfacecolor=CAT[7], markersize=6, label="Robust coverage gap (block)"),
                Line2D([0], [0], color=AXIS, lw=1, label="Documented route")]
    ax.legend(handles=handles, loc="lower left", fontsize=7, bbox_to_anchor=(0.0, 0.06))
    save(fig, "fig07_gaps_candidates")


def fig_appraisal():
    a = pd.DataFrame(json.loads((RESULTS / "appraisal.json").read_text()))
    a = a[a.kind != "fare_integration"]
    kinds = {"corridor": (CAT[0], "G1 corridor"), "feeder": (CAT[2], "G2 feeder"), "cable": (CAT[6], "G3 cable"), "rail": (CAT[1], "G4 rail")}
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    for k, (c, lab) in kinds.items():
        s = a[a.kind == k]
        ax.scatter(s.cost_p50 / 1e6, s.eqbenefit_p50 / 1e6, s=40, color=c, edgecolor="white", linewidth=1, label=lab, zorder=3)
    # Label corridors, cable, rail and the feeders that pass (the rest are in
    # the candidate table), nudging labels apart in display space.
    lo = min(a.cost_p50.min(), a.eqbenefit_p50[a.eqbenefit_p50 > 0].min()) / 1e6 * 0.5
    hi = max(a.cost_p50.max(), a.eqbenefit_p50.max()) / 1e6 * 2
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(lo, hi); ax.set_ylim(lo, hi)
    fig.canvas.draw()
    placed = []
    lab_rows = a[(a.kind != "feeder") | (a.eqbcr_p50 > 1)].sort_values("eqbenefit_p50", ascending=False)
    for _, r in lab_rows.iterrows():
        x, y = ax.transData.transform((r.cost_p50 / 1e6, r.eqbenefit_p50 / 1e6))
        dy = 2
        while any(abs(x - px) < 40 and abs(y + dy * 2.08 - py) < 16 for px, py in placed):
            dy -= 8
        placed.append((x, y + dy * 2.08))   # points -> pixels at 150 dpi
        ax.annotate(r.id, (r.cost_p50 / 1e6, r.eqbenefit_p50 / 1e6), xytext=(5, dy), textcoords="offset points", fontsize=6,
                    arrowprops=dict(arrowstyle="-", color=AXIS, lw=0.5) if dy < -6 else None)
    lo = min(a.cost_p50.min(), a.eqbenefit_p50[a.eqbenefit_p50 > 0].min()) / 1e6 * 0.5
    hi = max(a.cost_p50.max(), a.eqbenefit_p50.max()) / 1e6 * 2
    ax.plot([lo, hi], [lo, hi], color=INK2, lw=1, ls="--", label="Benefit = cost")
    ax.set_xscale("log"); ax.set_yscale("log")
    fmt_ = mpl.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}" if v >= 1 else f"{v:g}")
    ax.xaxis.set_major_formatter(fmt_); ax.yaxis.set_major_formatter(fmt_)
    ax.grid(True, which="major", axis="both")
    ax.set_xlabel("Median 30-year cost, MXN million (log)")
    ax.set_ylabel("Median equity-weighted benefit, MXN million (log)")
    ax.legend(fontsize=7)
    save(fig, "fig08_cost_benefit")
    # cost interval plot
    a = a.sort_values("cost_p50")
    fig, ax = plt.subplots(figsize=(6.4, max(3, 0.22 * len(a))))
    y = np.arange(len(a))
    cols = [kinds[k][0] for k in a.kind]
    ax.hlines(y, a.cost_p5 / 1e6, a.cost_p95 / 1e6, color=cols, lw=2)
    ax.scatter(a.cost_p50 / 1e6, y, color=cols, s=18, zorder=3)
    ax.set_yticks(y, a.id, fontsize=7); ax.set_xscale("log")
    ax.xaxis.set_major_formatter(mpl.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
    ax.set_xlabel("30-year present-value cost, MXN million (median and 90% interval, log)")
    save(fig, "fig09_cost_intervals")


def fig_validation():
    d = json.loads((RESULTS / "demand_U.json").read_text())
    labs = list(d["H6a_census_bins"].keys())
    x = np.arange(len(labs))
    fig, ax = plt.subplots(figsize=(5.6, 2.8))
    ax.bar(x - 0.2, [100 * d["H6a_census_bins"][k] for k in labs], 0.38, color=CAT[2], label="Census 2020 (public-transport commuters)")
    ax.bar(x + 0.2, [100 * d["H6a_model_bins"][k] for k in labs], 0.38, color=CAT[0], label="Model (scenario U)")
    ax.set_xticks(x, [l + " min" for l in labs]); ax.set_ylabel("% of trips")
    ax.legend(fontsize=7)
    save(fig, "fig10_validation")


def fig_sensitivity():
    p = RESULTS / "sensitivity.json"
    if not p.exists():
        return
    v = {r["key"]: r for r in json.loads(p.read_text())["variants"]}
    base = v["baseline"]
    groups = [("Walk speed 4.0 / 5.4 km/h", "walk_slow", "walk_fast"), ("Headways ×0.67 / ×1.5", "headway_short", "headway_long"),
              ("Transit speeds ×0.8 / ×1.2", "speed_slow", "speed_fast"), ("Boarding penalty 0 / 6 min", "board0", "board6"),
              ("Max. expected wait 15 / 60 min", "wait15", "wait60"), ("Value of time MXN 50 / 104 per h", "vot50", "vot104")]
    groups = [g for g in groups if g[1] in v and g[2] in v]
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 0.45 * len(groups) + 1.2), sharey=True)
    for ax, key, title in [(axes[0], "jobs60_transit", "Travel time"), (axes[1], "jobs60_transit_gcost", "Fare-weighted cost")]:
        b = base[key]
        for i, (lab, lo, hi) in enumerate(groups):
            ax.barh(i + 0.15, (v[lo][key] - b) / b * 100, color=CAT[0], height=0.3)
            ax.barh(i - 0.15, (v[hi][key] - b) / b * 100, color=CAT[1], height=0.3)
        ax.axvline(0, color=INK, lw=0.8)
        ax.set_title(title, fontsize=9, loc="left")
        ax.set_xlabel("Change in mean transit jobs ≤60 min (%)")
    axes[0].set_yticks(range(len(groups)), [g[0] for g in groups], fontsize=7)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.legend(handles=[mpl.patches.Patch(color=CAT[0], label="First value"), mpl.patches.Patch(color=CAT[1], label="Second value")],
               fontsize=7, loc="lower center", ncol=2)
    save(fig, "fig11_sensitivity")


if __name__ == "__main__":
    for f in [fig_study_area, fig_completeness, fig_h1, fig_access_maps, fig_equity, fig_terrain, fig_gaps_candidates, fig_appraisal, fig_validation, fig_sensitivity]:
        try:
            f()
            print("ok", f.__name__)
        except Exception as e:  # report and continue: figures are independent
            print("FAILED", f.__name__, repr(e))
