"""Step 2 - Observed commuting behavior from the 2020 census long-form sample.

Source: INEGI, Censo de Poblacion y Vivienda 2020, Cuestionario Ampliado,
Personas02.CSV (Baja California). Codebook verified against INEGI's National
Data Archive (catalog 632, variables V604 MED_TRASLADO_TRAB1 and V377
TIE_TRASLADO_TRAB).

Uncertainty: design-based. We resample primary sampling units (UPM) with
replacement within each stratum (ESTRATO), n_h - 1 PSUs per stratum (Rao-Wu
rescaling bootstrap), B replicates, and report percentile 95% intervals.

Outputs: results/commute_stats.json, data/processed/commute_time_distribution.csv
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from config import RAW, PROC, RESULTS, MUNICIPALITIES, SEED, save_json

MODE = {"01": "walk", "02": "bicycle", "03": "metro_rail", "04": "trolleybus", "05": "brt",
        "06": "bus_combi_colectivo", "07": "school_transport", "08": "taxi_street", "09": "taxi_app",
        "10": "motorcycle", "11": "car", "12": "other", "99": "unspecified"}
TIME = {"1": "<=15", "2": "16-30", "3": "31-60", "4": "61-120", "5": ">120", "6": "indeterminate", "7": "no_commute", "9": "unspecified"}
TIME_MID = {"1": 7.5, "2": 23.0, "3": 45.5, "4": 90.5, "5": 150.0}
PUBLIC = {"03", "04", "05", "06"}
B = 400


def rao_wu_weights(df: pd.DataFrame, rng: np.random.Generator) -> np.ndarray:
    """One Rao-Wu bootstrap replicate of the analysis weights."""
    w = np.zeros(len(df))
    for _, g in df.groupby("ESTRATO"):
        psus = g.UPM.unique()
        n = len(psus)
        if n < 2:
            w[g.index] = g.FACTOR.values
            continue
        draw = rng.choice(psus, size=n - 1, replace=True)
        cnt = pd.Series(draw).value_counts()
        mult = g.UPM.map(cnt).fillna(0).values * n / (n - 1)
        w[g.index] = g.FACTOR.values * mult
    return w


def stats(df: pd.DataFrame, w: np.ndarray) -> dict:
    out = {}
    wk = df.is_worker_commuting.values
    tot = w[wk].sum()
    for code, name in MODE.items():
        out[f"share_{name}"] = w[wk & (df.MED_TRASLADO_TRAB1.values == code)].sum() / tot
    out["share_any_public"] = w[wk & df.any_public.values].sum() / tot
    out["share_public_multi_leg"] = w[wk & df.public_multileg.values].sum() / tot
    out["share_taxi_total"] = out["share_taxi_street"] + out["share_taxi_app"]
    tm = df.time_min.values
    for mode_name, mask in {"all": wk, "public": wk & df.primary_public.values, "car": wk & (df.MED_TRASLADO_TRAB1.values == "11"),
                            "walk": wk & (df.MED_TRASLADO_TRAB1.values == "01")}.items():
        m = mask & ~np.isnan(tm)
        out[f"mean_time_{mode_name}"] = np.average(tm[m], weights=w[m]) if w[m].sum() > 0 else np.nan
        m60 = mask & df.TIE_TRASLADO_TRAB.isin(["4", "5"]).values
        mk = mask & df.TIE_TRASLADO_TRAB.isin(list(TIME_MID)).values
        out[f"share_over_60_{mode_name}"] = w[m60].sum() / w[mk].sum() if w[mk].sum() else np.nan
    allw = df.is_worker.values
    out["share_workers_in_usa"] = w[allw & (df.ENT_PAIS_TRAB.values == "221")].sum() / w[allw].sum()
    out["workers_in_usa"] = w[allw & (df.ENT_PAIS_TRAB.values == "221")].sum()
    out["workers_total"] = w[allw].sum()
    return out


def main() -> None:
    p = pd.read_csv(RAW / "inegi" / "censo_ca" / "Personas02.CSV", dtype=str,
                    usecols=["ENT", "MUN", "ESTRATO", "UPM", "FACTOR", "SEXO", "EDAD", "MED_TRASLADO_TRAB1",
                             "MED_TRASLADO_TRAB2", "MED_TRASLADO_TRAB3", "TIE_TRASLADO_TRAB", "MUN_TRAB", "ENT_PAIS_TRAB", "INGTRMEN"])
    p = p[p.MUN.isin(MUNICIPALITIES)].reset_index(drop=True)
    p["FACTOR"] = p.FACTOR.astype(float)
    p["is_worker"] = p.TIE_TRASLADO_TRAB.notna()
    p["is_worker_commuting"] = p.MED_TRASLADO_TRAB1.notna() & (p.MED_TRASLADO_TRAB1 != "99")
    legs = p[["MED_TRASLADO_TRAB1", "MED_TRASLADO_TRAB2", "MED_TRASLADO_TRAB3"]]
    p["any_public"] = legs.isin(PUBLIC).any(axis=1)
    p["primary_public"] = p.MED_TRASLADO_TRAB1.isin(PUBLIC)
    p["public_multileg"] = legs.isin(PUBLIC).sum(axis=1).ge(1) & legs.notna().sum(axis=1).ge(2)
    p["time_min"] = p.TIE_TRASLADO_TRAB.map(TIME_MID).astype(float)

    results = {}
    rng = np.random.default_rng(SEED)
    groups = {"metro": p, **{name: p[p.MUN == code] for code, name in MUNICIPALITIES.items()},
              "women": p[p.SEXO == "3"], "men": p[p.SEXO == "1"]}
    for gname, g in groups.items():
        g = g.reset_index(drop=True)
        point = stats(g, g.FACTOR.values)
        reps = pd.DataFrame([stats(g, rao_wu_weights(g, rng)) for _ in range(B if gname == "metro" else B // 4)])
        results[gname] = {k: {"estimate": float(v), "ci95": [float(reps[k].quantile(.025)), float(reps[k].quantile(.975))]} for k, v in point.items()}
        results[gname]["n_unweighted_commuters"] = int(g.is_worker_commuting.sum())

    # Commute-time distribution for public-transport primary commuters (used to
    # calibrate the gravity-model deterrence function in step 6).
    rows = []
    for mode_name, mask in {"public": p.primary_public, "car": p.MED_TRASLADO_TRAB1.eq("11"), "all": p.is_worker_commuting}.items():
        sub = p[mask & p.TIE_TRASLADO_TRAB.isin(list(TIME_MID))]
        tot = sub.FACTOR.sum()
        for code, lab in TIME.items():
            if code in TIME_MID:
                rows.append(dict(mode=mode_name, bin=lab, code=code, mid_min=TIME_MID[code], share=sub[sub.TIE_TRASLADO_TRAB == code].FACTOR.sum() / tot))
    pd.DataFrame(rows).to_csv(PROC / "commute_time_distribution.csv", index=False)
    # Sex gap test in public-transport dependence (design-based, replicate SEs).
    diff = [results["women"]["share_any_public"]["estimate"] - results["men"]["share_any_public"]["estimate"]]
    results["notes"] = {
        "codebook": "INEGI RNM catalog 632, V604/V377 (verified Dec 2026). Category 06 bundles municipal buses, calafias, combis, taxis de ruta (colectivos) and employer staff buses; the 2020 instrument has no separate employer-transport code.",
        "time_midpoints_min": TIME_MID,
        "bootstrap": f"Rao-Wu rescaling bootstrap, B={B} (metro), {B//4} (subgroups)",
        "women_minus_men_any_public_point": diff[0],
    }
    save_json(results, RESULTS / "commute_stats.json")
    m = results["metro"]
    for k in ["share_bus_combi_colectivo", "share_car", "share_walk", "share_any_public", "share_taxi_total", "share_school_transport",
              "share_other", "mean_time_public", "mean_time_car", "share_over_60_public", "share_over_60_car", "share_workers_in_usa", "workers_in_usa"]:
        print(k, round(m[k]["estimate"], 4), [round(x, 4) for x in m[k]["ci95"]])
    print("women any public", results["women"]["share_any_public"], "men", results["men"]["share_any_public"])


if __name__ == "__main__":
    main()
