"""Step 10 - Pre-registered tests H3, H4, H5, H8 (see study/PREANALYSIS_PLAN.md).

H3  transit job accessibility vs. marginalization (expected negative)
H4  log(car / transit accessibility) vs. marginalization (expected positive)
H5  terrain: within a 400 m Euclidean buffer, P(walk > 5 min) rises with slope
H8  robust coverage gaps lie farther from Centro than the population overall

Each accessibility test runs under supply scenarios L and U. Regressions:
OLS with HC3 errors, Moran's I of residuals (queen contiguity, 999
permutations) and a maximum-likelihood spatial error model (spreg.ML_Error)
as the reference estimate when residual autocorrelation is significant.

Outputs: results/hypotheses.json
"""
from __future__ import annotations

import json

import geopandas as gpd
import numpy as np
import pandas as pd
import rasterio
import statsmodels.api as sm
from esda.moran import Moran
from libpysal.weights import Queen
from pyproj import Transformer
from scipy import stats as st
from spreg import ML_Error

from config import PROC, RESULTS, RAW, CRS_METRIC, SEED, save_json

CENTRO_LONLAT = (-117.0375, 32.5332)   # Av. Revolucion at Calle 3ra (Constitucion)


def holm(pvals: dict) -> dict:
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    out, running = {}, 0.0
    for i, (k, p) in enumerate(items):
        adj = min(1.0, (m - i) * p)
        running = max(running, adj)
        out[k] = running
    return out


def slope_at(xs, ys):
    """Local slope (percent) from the Copernicus DEM using a 3x3 central
    difference at each point (30 m posting)."""
    tr = Transformer.from_crs(CRS_METRIC, "EPSG:4326", always_xy=True)
    out = np.full(len(xs), np.nan)
    for p in sorted((RAW / "dem").glob("*.tif")):
        with rasterio.open(p) as src:
            Z = src.read(1).astype(float)
            lon, lat = tr.transform(xs, ys)
            b = src.bounds
            m = (lon >= b.left) & (lon < b.right) & (lat > b.bottom) & (lat <= b.top)
            if not m.any():
                continue
            r, c = rasterio.transform.rowcol(src.transform, lon[m], lat[m])
            r = np.clip(np.array(r), 1, Z.shape[0] - 2)
            c = np.clip(np.array(c), 1, Z.shape[1] - 2)
            dx = 111320.0 * np.cos(np.radians(lat[m])) * src.res[0]   # meters per pixel (E-W)
            dy = 110574.0 * src.res[1]                                  # meters per pixel (N-S)
            gx = (Z[r, c + 1] - Z[r, c - 1]) / (2 * dx)
            gy = (Z[r + 1, c] - Z[r - 1, c]) / (2 * dy)
            out[m] = 100 * np.hypot(gx, gy)
    return out


def regress(df, y, xcols, W):
    X = sm.add_constant(df[xcols])
    ols = sm.OLS(df[y], X).fit(cov_type="HC3")
    mi = Moran(ols.resid.values, W, permutations=999)
    err = ML_Error(df[[y]].values, df[xcols].values, w=W, name_y=y, name_x=xcols)
    coef = {n: float(b) for n, b in zip(["const"] + xcols, err.betas.flatten()[:-1])}
    se = {n: float(s) for n, s in zip(["const"] + xcols, err.std_err[:-1])}
    z = {n: float(t[0]) for n, t in zip(["const"] + xcols, err.z_stat[:-1])}
    p = {n: float(t[1]) for n, t in zip(["const"] + xcols, err.z_stat[:-1])}
    return {"ols_coef": ols.params.to_dict(), "ols_p": ols.pvalues.to_dict(), "ols_r2": float(ols.rsquared),
            "moran_I_resid": float(mi.I), "moran_p": float(mi.p_sim),
            "sem_coef": coef, "sem_se": se, "sem_z": z, "sem_p": p, "sem_lambda": float(err.betas.flatten()[-1]), "n": int(len(df))}


def main() -> None:
    rng = np.random.default_rng(SEED)
    zones = gpd.read_file(PROC / "zones.gpkg", layer="ageb")
    zones = zones[zones.POBTOT.fillna(0) > 0].reset_index(drop=True)
    acc = pd.read_parquet(RESULTS / "access_baseline.parquet")
    assert (zones.CVEGEO.values == acc.CVEGEO.values).all()
    tr = Transformer.from_crs("EPSG:4326", CRS_METRIC, always_xy=True)
    cx, cy = tr.transform(*CENTRO_LONLAT)
    zp = pd.read_parquet(PROC / "zone_points.parquet")
    df = acc.copy()
    df["dist_centro_km"] = np.hypot(zp.px - cx, zp.py - cy) / 1000
    df["geometry"] = zones.geometry
    df = gpd.GeoDataFrame(df, crs=CRS_METRIC)
    df = df[df.marg.notna() & (df.POBTOT >= 100)].reset_index(drop=True)
    W = Queen.from_dataframe(df, use_index=False, silence_warnings=True)
    W.transform = "r"
    res, pv = {}, {}
    for s in ("L", "U"):
        df[f"log_acc_{s}"] = np.log1p(df[f"jobs_{s}_time_60"])
        df[f"log_ratio_{s}"] = np.log((df["jobs_car_60"] + 1) / (df[f"jobs_{s}_time_60"] + 1))
        rho3, p3 = st.spearmanr(df.marg, df[f"log_acc_{s}"])
        rho4, p4 = st.spearmanr(df.marg, df[f"log_ratio_{s}"])
        r3 = regress(df, f"log_acc_{s}", ["marg", "dist_centro_km"], W)
        r4 = regress(df, f"log_ratio_{s}", ["marg", "dist_centro_km"], W)
        res[f"H3_{s}"] = {"spearman_rho": float(rho3), "spearman_p": float(p3), **r3}
        res[f"H4_{s}"] = {"spearman_rho": float(rho4), "spearman_p": float(p4), **r4}
        pv[f"H3_{s}"] = r3["sem_p"]["marg"]
        pv[f"H4_{s}"] = r4["sem_p"]["marg"]
    # Equity profile by marginalization quintile (population-weighted).
    df["q"] = pd.qcut(df.marg, 5, labels=["Q1 (least)", "Q2", "Q3", "Q4", "Q5 (most)"])
    prof = {}
    for s in ("L", "U"):
        prof[s] = df.groupby("q", observed=True).apply(lambda g: np.average(g[f"jobs_{s}_time_60"], weights=g.POBTOT), include_groups=False).to_dict()
    prof["car"] = df.groupby("q", observed=True).apply(lambda g: np.average(g["jobs_car_60"], weights=g.POBTOT), include_groups=False).to_dict()
    prof["nocar_share"] = df.groupby("q", observed=True).apply(lambda g: np.average(g["share_hh_nocar"].fillna(g.share_hh_nocar.mean()), weights=g.POBTOT), include_groups=False).to_dict()
    res["equity_profile"] = {k: {str(q): float(v) for q, v in d.items()} for k, d in prof.items()}

    # H5 terrain penalty (block level, documented network L).
    b = pd.read_parquet(PROC / "block_walk_access.parquet")
    routes = gpd.read_file(PROC / "routes.gpkg", layer="documented")
    routes = routes[routes.general_public]
    import shapely
    from shapely.strtree import STRtree
    tree = STRtree(routes.geometry.values)
    bpts = shapely.points(np.c_[b.x.values, b.y.values])
    _, euclid = tree.query_nearest(bpts, return_distance=True, all_matches=False)
    b = b.assign(euclid_m=euclid)
    inside = euclid <= 400
    bb = b[inside & (b["pop"] > 0)].copy()
    bb["slope_pct"] = slope_at(bb.x.values, bb.y.values)
    bb = bb[bb.slope_pct.notna() & np.isfinite(bb.walk_min_L)]
    bb["late"] = (bb.walk_min_L > 5).astype(int)
    X = sm.add_constant(pd.DataFrame({"slope_10pct": bb.slope_pct / 10, "euclid_100m": bb.euclid_m / 100}))
    glm = sm.GLM(bb.late, X, family=sm.families.Binomial(), freq_weights=None).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(bb.AGEB)[0]})
    by_slope = bb.assign(sb=pd.cut(bb.slope_pct, [0, 5, 10, 15, 20, 30, 100])).groupby("sb", observed=True).apply(
        lambda g: pd.Series({"share_late": np.average(g.late, weights=g["pop"]), "pop": g["pop"].sum()}), include_groups=False)
    res["H5"] = {"n_blocks": int(len(bb)), "pop_in_400m_buffer": float(bb["pop"].sum()),
                 "share_pop_in_buffer_but_walk_gt5": float(np.average(bb.late, weights=bb["pop"])),
                 "odds_ratio_per_10pct_slope": float(np.exp(glm.params["slope_10pct"])),
                 "or_ci95": [float(np.exp(x)) for x in glm.conf_int().loc["slope_10pct"]],
                 "p": float(glm.pvalues["slope_10pct"]), "coef_euclid_100m": float(glm.params["euclid_100m"]),
                 "by_slope_band": {str(k): v for k, v in by_slope.to_dict(orient="index").items()}}
    pv["H5"] = float(glm.pvalues["slope_10pct"])

    # H8 robust gaps farther from Centro (population-weighted, permutation).
    bp = b[b["pop"] > 0].copy()
    bp["d"] = np.hypot(bp.x - cx, bp.y - cy) / 1000
    gap = ((bp.walk_min_L > 10) & (bp.walk_min_U > 10)).values
    w = bp["pop"].values
    d = bp.d.values
    obs = np.average(d[gap], weights=w[gap]) - np.average(d, weights=w)
    k = gap.sum()
    null = np.empty(10000)
    for i in range(len(null)):
        idx = rng.choice(len(d), size=k, replace=False)
        null[i] = np.average(d[idx], weights=w[idx]) - np.average(d, weights=w)
    p8 = (np.sum(null >= obs) + 1) / (len(null) + 1)
    bp["mun"] = bp.CVE_MUN
    res["H8"] = {"gap_blocks": int(k), "gap_pop": float(w[gap].sum()), "gap_pop_share": float(w[gap].sum() / w.sum()),
                 "mean_dist_gap_km": float(np.average(d[gap], weights=w[gap])), "mean_dist_all_km": float(np.average(d, weights=w)),
                 "diff_km": float(obs), "p_one_sided": float(p8),
                 "gap_pop_by_municipality": bp[gap].groupby("mun")["pop"].sum().to_dict()}
    pv["H8"] = float(p8)
    res["holm_adjusted_p"] = holm(pv)
    save_json(res, RESULTS / "hypotheses.json")
    for k_, v in res.items():
        if k_.startswith(("H3", "H4")):
            print(k_, "rho", round(v["spearman_rho"], 3), "SEM marg", round(v["sem_coef"]["marg"], 3), "p", v["sem_p"]["marg"], "Moran", round(v["moran_I_resid"], 3))
    print("H5", {k_: v for k_, v in res["H5"].items() if k_ != "by_slope_band"})
    print("H8", res["H8"])
    print("equity", res["equity_profile"])


if __name__ == "__main__":
    main()
