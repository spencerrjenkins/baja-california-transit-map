"""Step 3 - Hypothesis H1: employer staff transport is hidden in census code 07.

H1 (pre-specified): Among adult workers, the census mode 'Transporte escolar'
(code 07) predominantly measures employer-provided staff buses in maquiladora
economies. Testable implications:
  H1a  Among workers aged >= 18 nationally, code 07 users are concentrated in
       manufacturing (SCIAN 31-33) far above manufacturing's share of all
       commuters.
  H1b  Across municipalities, the share of adult commuters reporting code 07
       increases with the share of commuters employed in manufacturing
       (weighted least squares and Spearman rank correlation, with a
       permutation test; state fixed effects as robustness).
  H1c  Tijuana is in the top decile of code-07 share among large (>=100k
       population) municipalities.
Null: code 07 share is unrelated to manufacturing employment.

Data: INEGI Censo 2020 long-form microdata for all 32 states (Personas*.CSV).
"""
from __future__ import annotations

import io
import zipfile

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats as st

from config import RAW, RESULTS, PROC, SEED, save_json

COLS = ["ENT", "MUN", "FACTOR", "EDAD", "MED_TRASLADO_TRAB1", "ACTIVIDADES_C", "TIE_TRASLADO_TRAB"]
TIME_MID = {"1": 7.5, "2": 23.0, "3": 45.5, "4": 90.5, "5": 150.0}


def load_all() -> pd.DataFrame:
    frames = []
    for z in sorted((RAW / "inegi").glob("censo_ca_*.zip")):
        with zipfile.ZipFile(z) as zf:
            name = next(n for n in zf.namelist() if n.lower().startswith("personas"))
            df = pd.read_csv(io.BytesIO(zf.read(name)), dtype=str, usecols=COLS, encoding="latin-1")
        df = df[df.MED_TRASLADO_TRAB1.notna() & (df.MED_TRASLADO_TRAB1 != "99")]
        df["EDAD"] = pd.to_numeric(df.EDAD, errors="coerce")
        df = df[df.EDAD >= 18]
        frames.append(df)
    d = pd.concat(frames, ignore_index=True)
    d["FACTOR"] = d.FACTOR.astype(float)
    d["code07"] = d.MED_TRASLADO_TRAB1.eq("07")
    d["manuf"] = d.ACTIVIDADES_C.fillna("").str[:2].isin(["31", "32", "33"])
    d["public"] = d.MED_TRASLADO_TRAB1.isin(["03", "04", "05", "06"])
    d["cvemun"] = d.ENT + d.MUN
    return d


def main() -> None:
    rng = np.random.default_rng(SEED)
    d = load_all()
    w = d.FACTOR
    nat = {
        "n_adult_commuters_unweighted": int(len(d)),
        "adult_commuters_weighted": float(w.sum()),
        "share_code07_national": float(w[d.code07].sum() / w.sum()),
        "share_manuf_among_code07": float(w[d.code07 & d.manuf].sum() / w[d.code07].sum()),
        "share_manuf_among_all": float(w[d.manuf].sum() / w.sum()),
    }
    nat["H1a_concentration_ratio"] = nat["share_manuf_among_code07"] / nat["share_manuf_among_all"]

    g = d.groupby("cvemun")
    mun = pd.DataFrame({
        "ent": g.ENT.first(),
        "n": g.size(),
        "W": g.FACTOR.sum(),
        "code07": g.apply(lambda x: x.FACTOR[x.code07].sum() / x.FACTOR.sum(), include_groups=False),
        "manuf": g.apply(lambda x: x.FACTOR[x.manuf].sum() / x.FACTOR.sum(), include_groups=False),
        "public": g.apply(lambda x: x.FACTOR[x.public].sum() / x.FACTOR.sum(), include_groups=False),
    })
    mun = mun[mun.n >= 200]  # precision floor for municipal shares
    rho, p_rho = st.spearmanr(mun.manuf, mun.code07)
    # Permutation test on the weighted Pearson correlation.
    def wcorr(a, b, ww):
        am, bm = np.average(a, weights=ww), np.average(b, weights=ww)
        return np.sum(ww * (a - am) * (b - bm)) / np.sqrt(np.sum(ww * (a - am) ** 2) * np.sum(ww * (b - bm) ** 2))
    r_obs = wcorr(mun.manuf.values, mun.code07.values, mun.W.values)
    perm = np.array([wcorr(rng.permutation(mun.manuf.values), mun.code07.values, mun.W.values) for _ in range(5000)])
    p_perm = (np.sum(np.abs(perm) >= abs(r_obs)) + 1) / (len(perm) + 1)
    wls = smf.wls("code07 ~ manuf", data=mun, weights=mun.W).fit(cov_type="HC3")
    fe = smf.wls("code07 ~ manuf + C(ent)", data=mun, weights=mun.W).fit(cov_type="cluster", cov_kwds={"groups": mun.ent})

    # Large municipalities: population proxy = weighted adult commuters scaled;
    # we use weighted commuters >= 40k (approximately >= 100k residents).
    big = mun[mun.W >= 40000].sort_values("code07", ascending=False)
    big["rank"] = np.arange(1, len(big) + 1)
    tj = big.loc["02004"] if "02004" in big.index else None

    names = {"02004": "Tijuana", "08037": "Juarez", "02002": "Mexicali", "26043": "Nogales", "28032": "Reynosa", "28022": "Matamoros",
             "19039": "Monterrey", "14039": "Guadalajara", "09015": "Cuauhtemoc (CDMX)", "31050": "Merida", "05030": "Saltillo",
             "02003": "Tecate", "02005": "Playas de Rosarito", "26030": "Hermosillo", "11020": "Leon", "21114": "Puebla", "22014": "Queretaro"}
    top = big.head(15).copy()
    top["name"] = top.index.map(names).fillna("")
    comparison = big.loc[[k for k in names if k in big.index], ["code07", "manuf", "public", "rank"]].assign(name=lambda x: x.index.map(names))

    res = {
        "hypothesis": "H1 staff transport hidden in census code 07",
        "national": nat,
        "municipal_n": int(len(mun)),
        "spearman_rho": float(rho), "spearman_p": float(p_rho),
        "weighted_pearson_r": float(r_obs), "permutation_p": float(p_perm), "permutations": 5000,
        "wls_slope": float(wls.params["manuf"]), "wls_slope_ci95": [float(x) for x in wls.conf_int().loc["manuf"]], "wls_r2": float(wls.rsquared),
        "fe_slope": float(fe.params["manuf"]), "fe_slope_ci95": [float(x) for x in fe.conf_int().loc["manuf"]],
        "large_municipalities": int(len(big)),
        "tijuana_rank_among_large": int(tj["rank"]) if tj is not None else None,
        "tijuana_code07": float(tj.code07) if tj is not None else None,
        "tijuana_top_decile": bool(tj is not None and tj["rank"] <= np.ceil(0.1 * len(big))),
        "top15_large": top[["name", "code07", "manuf", "public"]].reset_index().to_dict(orient="records"),
        "comparison_cities": comparison.reset_index().to_dict(orient="records"),
    }
    mun.reset_index().to_csv(PROC / "municipal_code07_manuf.csv", index=False)
    save_json(res, RESULTS / "h1_staff_transport.json")
    print({k: v for k, v in res.items() if k not in ("top15_large", "comparison_cities")})
    print(comparison.sort_values("rank"))


if __name__ == "__main__":
    main()
