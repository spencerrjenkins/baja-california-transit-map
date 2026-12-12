"""Step 1 - Build the zone system, residential population and job surfaces.

Inputs (all public, INEGI/CONAPO):
  * Marco Geoestadistico 2020 (urban AGEB and block polygons, 02a/02m)
  * Censo de Poblacion y Vivienda 2020, AGEB/manzana tabulation (ageb_mza_urbana_02)
  * CONAPO Indice de Marginacion Urbana 2020 (IMU_2020, DP2 method)
  * DENUE 11/2026 (establishments with employment-size stratum and coordinates)

Outputs (study/data/processed):
  zones.gpkg (layer ageb), blocks.parquet, jobs_points.parquet, zones_summary.json
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import geopandas as gpd

from config import RAW, PROC, STATE, MUNICIPALITIES, CRS_METRIC, save_json, load_assumptions

MG = RAW / "inegi" / "mg" / "conjunto_de_datos"
CENSUS = RAW / "inegi" / "ageb_mza" / "ageb_mza_urbana_02_cpv2020" / "conjunto_de_datos" / "conjunto_de_datos_ageb_urbana_02_cpv2020.csv"
IMU = RAW / "inegi" / "IMU_2020.xlsx"
DENUE = RAW / "inegi" / "denue" / "conjunto_de_datos" / "denue_inegi_02_.csv"

CENSUS_VARS = ["POBTOT", "POBFEM", "POB0_14", "POB15_64", "POB65_MAS", "P_60YMAS", "PCON_DISC",
               "PEA", "POCUPADA", "POCUPADA_F", "GRAPROES", "TVIVPARHAB", "VIVPAR_HAB",
               "VPH_AUTOM", "VPH_MOTO", "VPH_BICI", "VPH_INTER", "VPH_CEL", "PSINDER"]


def read_census() -> pd.DataFrame:
    df = pd.read_csv(CENSUS, dtype=str, encoding="utf-8-sig")
    df = df[df.MUN.isin(MUNICIPALITIES)]
    for v in CENSUS_VARS:
        # INEGI masks small cells with '*' (confidentiality) and uses 'N/D'.
        df[v] = pd.to_numeric(df[v].replace({"*": np.nan, "N/D": np.nan}), errors="coerce")
    df["CVEGEO_AGEB"] = STATE + df.MUN + df.LOC + df.AGEB
    return df


def main() -> None:
    A = load_assumptions()
    census = read_census()
    ageb_tab = census[(census.AGEB != "0000") & (census.MZA == "000")].copy()
    block_tab = census[(census.AGEB != "0000") & (census.MZA != "000")].copy()
    block_tab["CVEGEO"] = block_tab.CVEGEO_AGEB + block_tab.MZA

    ageb = gpd.read_file(MG / "02a.shp")
    ageb = ageb[ageb.CVE_MUN.isin(MUNICIPALITIES)].to_crs(CRS_METRIC)
    ageb = ageb.merge(ageb_tab[["CVEGEO_AGEB"] + CENSUS_VARS], left_on="CVEGEO", right_on="CVEGEO_AGEB", how="left")
    ageb["municipality"] = ageb.CVE_MUN.map(MUNICIPALITIES)
    ageb["area_km2"] = ageb.geometry.area / 1e6

    # CONAPO urban marginalization (DP2). Higher IMN = LESS marginalized, so we
    # define marg = 1 - IMN_2020 (0 = least, 1 = most marginalized).
    imu = pd.read_excel(IMU, header=5, dtype={"CVE_AGEB": str})
    imu = imu[imu.CVE_AGEB.astype(str).str.startswith(STATE)]
    imu = imu[["CVE_AGEB", "IM_2020", "GM_2020", "IMN_2020", "PSDSS", "OVSINT", "SBASC"]]
    ageb = ageb.merge(imu, left_on="CVEGEO", right_on="CVE_AGEB", how="left")
    ageb["marg"] = 1 - pd.to_numeric(ageb.IMN_2020, errors="coerce")

    # Derived indicators
    hh = ageb.TVIVPARHAB.where(ageb.TVIVPARHAB > 0)
    ageb["share_hh_car"] = (ageb.VPH_AUTOM / hh).clip(0, 1)
    ageb["share_hh_nocar"] = 1 - ageb.share_hh_car
    ageb["pop_density_km2"] = ageb.POBTOT / ageb.area_km2

    # Blocks: population points (block centroid). Masked block counts are
    # recovered by distributing the AGEB residual over masked blocks in
    # proportion to occupied dwellings (transparent, mass-conserving).
    blocks = gpd.read_file(MG / "02m.shp")
    blocks = blocks[blocks.CVE_MUN.isin(MUNICIPALITIES)].to_crs(CRS_METRIC)
    blocks = blocks.merge(block_tab[["CVEGEO", "POBTOT", "VIVPAR_HAB", "VPH_AUTOM", "TVIVPARHAB"]], on="CVEGEO", how="inner")
    blocks["AGEB"] = blocks.CVEGEO.str[:13]
    known = blocks.groupby("AGEB").POBTOT.sum(min_count=1)
    resid = (ageb.set_index("CVEGEO").POBTOT - known.reindex(ageb.CVEGEO).values).clip(lower=0)
    masked = blocks.POBTOT.isna()
    w = blocks.VIVPAR_HAB.fillna(1).where(masked, 0)
    wsum = w.groupby(blocks.AGEB).transform("sum").replace(0, np.nan)
    fill = (w / wsum) * blocks.AGEB.map(resid).fillna(0)
    blocks["pop"] = blocks.POBTOT.fillna(fill).fillna(0)
    blocks["pop_imputed"] = masked
    blocks["x"] = blocks.geometry.centroid.x
    blocks["y"] = blocks.geometry.centroid.y
    blocks["area_m2"] = blocks.geometry.area

    # DENUE jobs: midpoint of the employment-size stratum; the open-ended top
    # stratum (251+) uses an assumption varied in the sensitivity analysis.
    strata = A["denue_stratum_midpoints"]
    den = pd.read_csv(DENUE, dtype=str, encoding="latin-1",
                      usecols=["ID", "NOM_ESTAB", "CODIGO_ACT", "NOMBRE_ACT", "PER_OCU", "CVE_MUN", "LATITUD", "LONGITUD", "TIPOUNIECO", "FECHA_ALTA"])
    den = den[den.CVE_MUN.isin(MUNICIPALITIES)].copy()
    den["jobs"] = den.PER_OCU.map(strata)
    unmapped = den.jobs.isna().sum()
    den["jobs"] = den.jobs.fillna(strata["0 a 5 personas"])
    den["scian2"] = den.CODIGO_ACT.str[:2]
    den = gpd.GeoDataFrame(den, geometry=gpd.points_from_xy(den.LONGITUD.astype(float), den.LATITUD.astype(float)), crs="EPSG:4326").to_crs(CRS_METRIC)
    den = gpd.sjoin(den, ageb[["CVEGEO", "geometry"]], how="left", predicate="within").drop(columns="index_right")
    # Establishments outside urban AGEBs (industrial parks on rural AGEBs,
    # highway frontage) are attached to the nearest urban AGEB within 3 km.
    out = den.CVEGEO.isna()
    if out.any():
        near = gpd.sjoin_nearest(den[out].drop(columns="CVEGEO"), ageb[["CVEGEO", "geometry"]], how="left", max_distance=3000, distance_col="d_attach")
        near = near[~near.index.duplicated()]
        den.loc[out, "CVEGEO"] = near.CVEGEO
    jobs_by_ageb = den.groupby("CVEGEO").jobs.sum()
    manuf_by_ageb = den[den.scian2.isin(["31", "32", "33"])].groupby("CVEGEO").jobs.sum()
    ageb["jobs"] = ageb.CVEGEO.map(jobs_by_ageb).fillna(0)
    ageb["jobs_manuf"] = ageb.CVEGEO.map(manuf_by_ageb).fillna(0)

    ageb = ageb[ageb.POBTOT.fillna(0).ge(0)]
    ageb["cx"] = ageb.geometry.centroid.x
    ageb["cy"] = ageb.geometry.centroid.y
    keep = ["CVEGEO", "CVE_MUN", "municipality", "area_km2", "cx", "cy", "marg", "GM_2020", "IM_2020", "share_hh_car",
            "share_hh_nocar", "pop_density_km2", "jobs", "jobs_manuf"] + CENSUS_VARS + ["geometry"]
    ageb[keep].to_file(PROC / "zones.gpkg", layer="ageb", driver="GPKG")
    blocks[["CVEGEO", "AGEB", "CVE_MUN", "pop", "pop_imputed", "VIVPAR_HAB", "VPH_AUTOM", "TVIVPARHAB", "x", "y", "area_m2"]].to_parquet(PROC / "blocks.parquet")
    den_out = den[["ID", "NOM_ESTAB", "CODIGO_ACT", "scian2", "NOMBRE_ACT", "PER_OCU", "jobs", "CVE_MUN", "CVEGEO", "FECHA_ALTA"]].copy()
    den_out["x"] = den.geometry.x
    den_out["y"] = den.geometry.y
    den_out.to_parquet(PROC / "jobs_points.parquet")

    summ = {
        "n_ageb": int(len(ageb)),
        "n_ageb_populated": int((ageb.POBTOT > 0).sum()),
        "pop_urban_ageb": float(ageb.POBTOT.sum()),
        "pop_by_municipality": ageb.groupby("municipality").POBTOT.sum().to_dict(),
        "n_blocks": int(len(blocks)),
        "block_pop_sum": float(blocks["pop"].sum()),
        "block_pop_imputed_share": float(blocks.loc[blocks.pop_imputed, "pop"].sum() / blocks["pop"].sum()),
        "employed_residents_POCUPADA": float(ageb.POCUPADA.sum()),
        "denue_establishments": int(len(den)),
        "denue_unmapped_stratum": int(unmapped),
        "denue_jobs_estimate": float(den.jobs.sum()),
        "denue_jobs_by_stratum": den.groupby("PER_OCU").jobs.agg(["count", "sum"]).to_dict(orient="index"),
        "denue_jobs_manufacturing": float(den[den.scian2.isin(["31", "32", "33"])].jobs.sum()),
        "share_hh_car_overall": float(ageb.VPH_AUTOM.sum() / ageb.TVIVPARHAB.sum()),
        "ageb_with_marg": int(ageb.marg.notna().sum()),
    }
    save_json(summ, PROC / "zones_summary.json")
    print(summ)


if __name__ == "__main__":
    main()
