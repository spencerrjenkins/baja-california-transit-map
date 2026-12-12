"""Step 12 - Export map layers for the desktop atlas (app/web/data/layers.js).

All geometries are reprojected to WGS84, simplified with a tolerance suited
to the display scale, and rounded to 5 decimals (~1 m). Output is a JS file
assigning window.LAYERS so the app works from file:// without a server.
"""
from __future__ import annotations

import json

import geopandas as gpd
import numpy as np
import pandas as pd
import shapely
from shapely.geometry import box, LineString

from config import ROOT, PROC, RESULTS, RAW, CRS_METRIC, BBOX, save_json

OUT = ROOT / "app" / "web" / "data"
CLS_LABEL = {"route_taxi": "Route taxi (taxi de ruta)", "microbus": "Calafia / microbus", "bus": "Urban bus",
             "corridor_bus": "Corredor Agua Caliente", "trunk": "SITT trunk", "suburban_bus": "Suburban / intercity bus",
             "restricted": "Restricted eligibility (students, women)", "superseded": "Superseded alignment"}


def to_fc(gdf: gpd.GeoDataFrame, tol_m: float, props: list[str]) -> dict:
    g = gdf.to_crs(CRS_METRIC).copy()
    g["geometry"] = g.geometry.simplify(tol_m, preserve_topology=True)
    g = g[~g.geometry.is_empty].to_crs("EPSG:4326")
    g["geometry"] = shapely.set_precision(g.geometry.values, 1e-5)
    feats = []
    for _, r in g.iterrows():
        p = {}
        for k in props:
            v = r[k]
            if isinstance(v, (np.floating, float)):
                v = None if not np.isfinite(v) else round(float(v), 4)
            elif isinstance(v, (np.integer,)):
                v = int(v)
            elif isinstance(v, (np.bool_,)):
                v = bool(v)
            p[k] = v
        feats.append({"type": "Feature", "properties": p, "geometry": shapely.geometry.mapping(r.geometry)})
    return {"type": "FeatureCollection", "features": feats}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    clip = gpd.GeoSeries([box(*BBOX)], crs="EPSG:4326")
    L = {}
    land = gpd.read_file(RAW / "naturalearth" / "ne_10m_land.shp").clip(clip.iloc[0])
    L["land"] = to_fc(land.assign(n=1), 50, ["n"])
    bc = gpd.read_file(RAW / "inegi" / "mg" / "conjunto_de_datos" / "02ent.shp").to_crs("EPSG:4326").clip(clip.iloc[0])
    L["mexico"] = to_fc(bc.assign(n=1), 30, ["n"])
    mun = gpd.read_file(RAW / "inegi" / "mg" / "conjunto_de_datos" / "02mun.shp").to_crs("EPSG:4326").clip(clip.iloc[0])
    mun["geometry"] = mun.geometry.boundary
    L["municipalities"] = to_fc(mun, 30, ["NOMGEO"])

    # Zones with indicators
    zones = gpd.read_file(PROC / "zones.gpkg", layer="ageb")
    zones = zones[zones.POBTOT.fillna(0) > 0].reset_index(drop=True)
    acc = pd.read_parquet(RESULTS / "access_baseline.parquet")
    b = pd.read_parquet(PROC / "block_walk_access.parquet")
    def share(g, col, thr):
        w = g["pop"].sum()
        return float(g.loc[g[col] <= thr, "pop"].sum() / w) if w > 0 else np.nan
    w5 = b.groupby("AGEB").apply(lambda g: pd.Series({"walk5L": share(g, "walk_min_L", 5), "walk5U": share(g, "walk_min_U", 5),
                                                       "gapshare": float(g.loc[(g.walk_min_L > 10) & (g.walk_min_U > 10), "pop"].sum() / max(g["pop"].sum(), 1))}), include_groups=False)
    z = zones.assign(id=zones.CVEGEO, mun=zones.municipality, pop=zones.POBTOT, dens=zones.pop_density_km2,
                     marg=zones.marg, nocar=zones.share_hh_nocar, jobsdens=zones.jobs / zones.area_km2,
                     accL=acc.jobs_L_time_60.values, accU=acc.jobs_U_time_60.values, accLg=acc.jobs_L_gcost_60.values,
                     accCar=acc.jobs_car_60.values)
    z["ratioU"] = (z.accCar + 1) / (z.accU + 1)
    z = z.join(w5, on="CVEGEO")
    props = ["id", "mun", "pop", "dens", "marg", "nocar", "jobsdens", "accL", "accU", "accLg", "accCar", "ratioU", "walk5L", "walk5U", "gapshare"]
    L["zones"] = to_fc(z, 8, props)
    breaks = {}
    for k in props[2:]:
        v = z[k].replace([np.inf, -np.inf], np.nan).dropna().values
        q = np.unique(np.round(np.quantile(v, np.linspace(0, 1, 8)[:-1]), 6))
        breaks[k] = [float(x) for x in q]

    # Roads (display): trunk..secondary inside BC
    G = np.load(PROC / "street_graph.npz", allow_pickle=True)
    nodes = pd.read_parquet(PROC / "street_nodes.parquet")
    keep = np.load(PROC / "street_keep_bc.npy")
    m = np.isin(G["hwclass"], ["motorway", "trunk", "primary", "secondary"]) & keep[G["u"]] & keep[G["v"]]
    segs = [LineString([(nodes.lon[a], nodes.lat[a]), (nodes.lon[c], nodes.lat[c])]) for a, c in zip(G["u"][m], G["v"][m])]
    rd = gpd.GeoDataFrame({"w": G["way_index"][m]}, geometry=segs, crs="EPSG:4326").dissolve("w").reset_index()
    rd["geometry"] = rd.geometry.apply(lambda g: shapely.line_merge(g) if g.geom_type == "MultiLineString" else g)
    L["roads"] = to_fc(rd.assign(n=1), 10, ["n"])

    # Routes
    r = gpd.read_file(PROC / "routes.gpkg", layer="documented")
    loads = pd.read_parquet(PROC / "line_loads_L.parquet")[["line_id", "boardings_day"]].rename(columns={"line_id": "pattern_id"})
    r = r.merge(loads, on="pattern_id", how="left")
    r["cls"] = r.service_class
    r["cls_label"] = r.cls.map(CLS_LABEL)
    r["km"] = r.length_km
    r["headway"] = r.headway_min
    r["fare"] = r.fare_mxn
    r["boardings"] = r.boardings_day
    r["src"] = r.source_bundle
    L["routes"] = to_fc(r, 8, ["name", "cls", "cls_label", "status", "km", "headway", "fare", "boardings", "src"])
    lat = gpd.read_file(PROC / "lines_latent.gpkg")
    L["latent"] = to_fc(lat, 10, ["name"])

    # Robust gaps (points), employers, border ports
    gp = b[(b.walk_min_L > 10) & (b.walk_min_U > 10) & (b["pop"] >= 10)]
    gps = gpd.GeoDataFrame(gp[["pop"]].round(0), geometry=gpd.points_from_xy(gp.x, gp.y), crs=CRS_METRIC)
    gps["label"] = "Robust coverage gap (block)"
    L["gaps"] = to_fc(gps, 0, ["label", "pop"])
    jp = pd.read_parquet(PROC / "jobs_points.parquet")
    big = jp[jp.PER_OCU.str.startswith("251")]
    emp = gpd.GeoDataFrame(big[["NOM_ESTAB", "NOMBRE_ACT", "PER_OCU", "scian2"]], geometry=gpd.points_from_xy(big.x, big.y), crs=CRS_METRIC)
    emp["label"] = emp.NOM_ESTAB.str.title()
    emp["manufacturing"] = emp.scian2.isin(["31", "32", "33"])
    L["employers"] = to_fc(emp, 0, ["label", "NOMBRE_ACT", "PER_OCU", "manufacturing"])
    ports = pd.DataFrame([
        ("San Ysidro / El Chaparral (PedWest)", -117.0296, 32.5413), ("San Ysidro PedEast", -117.0285, 32.5425),
        ("Otay Mesa", -116.9383, 32.5495), ("Tecate", -116.6266, 32.5767), ("Cross Border Xpress (CBX)", -116.9712, 32.5485)],
        columns=["label", "lon", "lat"])
    L["ports"] = to_fc(gpd.GeoDataFrame(ports, geometry=gpd.points_from_xy(ports.lon, ports.lat), crs="EPSG:4326"), 0, ["label"])
    # Candidates
    cg = gpd.read_file(PROC / "candidates.gpkg", layer="candidates")
    cg["id"] = cg.cand_id
    L["candidates"] = to_fc(cg, 10, ["id", "kind"])

    (OUT / "layers.js").write_text("window.LAYERS = " + json.dumps(L, separators=(",", ":")) + ";\n", encoding="utf-8")
    route_counts = r.groupby("cls").pattern_id.count().to_dict()
    save_json({"breaks": breaks, "route_counts": route_counts, "bounds": [[BBOX[0] + 0.12, BBOX[1] + 0.12], [BBOX[2] - 0.05, BBOX[3] - 0.08]]}, PROC / "layer_meta.json")
    print({k: len(v["features"]) for k, v in L.items()}, round((OUT / "layers.js").stat().st_size / 1e6, 2), "MB")


if __name__ == "__main__":
    main()
