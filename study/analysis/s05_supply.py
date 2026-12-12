"""Step 5 - Transit supply: documented network and completeness audit.

Documented network (scenario L): every route pattern in the project's
canonical evidence inventory (data/canonical.json) that (a) serves Tijuana,
Playas de Rosarito or Tecate, (b) is a local/regional public mode, and (c) has
a source geometry. Restricted-eligibility services (COMUNDER student buses,
COLEF institutional buses, Transporte Violeta for women/children) are retained
as a separate class and excluded from general-population accessibility.

Service classes and their operating parameters (headway, commercial speed)
come from assumptions.json, sourced to the field dossier.

Completeness audit (Hypothesis H2, "documentation gap"): compare documented
route counts, route-km and 200 m population coverage against the official
IMOS/IMPLAN 2025 figures reported in the PDUCPT 2025-2040.

Outputs: data/processed/routes.gpkg, results/supply_completeness.json
"""
from __future__ import annotations

import json

import geopandas as gpd
import numpy as np
import pandas as pd
from shapely.geometry import LineString, MultiLineString, shape
from shapely.ops import linemerge

from config import ROOT, PROC, RESULTS, RAW, CRS_METRIC, load_assumptions, save_json

METRO = {"Tijuana", "Playas de Rosarito", "Tecate"}
CLASS = {"shared_taxi": "route_taxi", "calafia": "microbus", "local_bus": "bus", "urban_bus": "bus",
         "regional_bus": "suburban_bus", "rural_bus": "suburban_bus", "trunk_bus": "trunk",
         "student_bus": "restricted", "eligibility_bus": "restricted", "student_violeta": "restricted"}
EXCLUDE_STATUS = {"historical_superseded_route_configuration"}


def as_line(geom):
    g = shape(geom)
    if isinstance(g, MultiLineString):
        m = linemerge(g)
        return m
    return g


def main() -> None:
    A = load_assumptions()
    d = json.loads((ROOT / "data" / "canonical.json").read_text())
    routes = {r["id"]: r for r in d["routes"]}
    rows = []
    for p in d["route_patterns"]:
        r = routes.get(p["route_id"])
        if r is None or not p.get("geometry"):
            continue
        if not (METRO & set(r.get("municipalities") or [])):
            continue
        cls = CLASS.get(r.get("mode"))
        if cls is None or r.get("service_status") in EXCLUDE_STATUS:
            continue
        name = r["name"]
        if "violeta" in name.lower():
            cls = "restricted"
        if "agua caliente" in name.lower() and "corredor" in name.lower():
            cls = "corridor_bus"
        try:
            g = as_line(p["geometry"])
        except Exception:
            continue
        if g.is_empty or g.geom_type not in ("LineString", "MultiLineString"):
            continue
        rows.append(dict(pattern_id=p["id"], route_id=r["id"], name=name, mode=r["mode"], service_class=cls,
                         status=r.get("service_status"), source_bundle=r.get("research_bundle"),
                         geometry_class=p.get("geometry_class"), geometry=g))
    g = gpd.GeoDataFrame(rows, crs="EPSG:4326").to_crs(CRS_METRIC)

    # Keep geometry inside Baja California (drops US-side legs of any pattern).
    bc = gpd.read_file(RAW / "inegi" / "mg" / "conjunto_de_datos" / "02ent.shp").to_crs(CRS_METRIC).geometry.union_all()
    g["geometry"] = g.geometry.intersection(bc)
    g = g[~g.geometry.is_empty & g.geometry.length.gt(200)].copy()
    g["length_km"] = g.geometry.length / 1000
    # Patterns of one route are often two directions over largely the same
    # streets. Route-km for the completeness comparison uses, per route, the
    # length of the union of its patterns (no double counting of directions).
    route_geom = g.groupby("route_id").geometry.apply(lambda s: s.union_all())
    route_len = route_geom.length / 1000

    # Iteration 1: retire route-taxi alignments superseded by the Corredor
    # Agua Caliente (evidence in assumptions.json["superseded_rule"]).
    sr = A["superseded_rule"]
    acg = g[g.service_class == "corridor_bus"].geometry.union_all().buffer(sr["buffer_m"])
    on_ac = g.geometry.intersection(acg).length / g.geometry.length
    g.loc[(g.service_class == "route_taxi") & (on_ac >= sr["corridor_overlap_share"]), "service_class"] = "superseded"
    g["superseded"] = g.service_class.eq("superseded")
    params = dict(A["service_classes"])
    params["superseded"] = params["route_taxi"]
    g["headway_min"] = g.service_class.map(lambda c: params[c]["headway_min"])
    g["speed_kmh"] = g.service_class.map(lambda c: params[c]["speed_kmh"])
    g["fare_mxn"] = g.service_class.map(lambda c: params[c]["fare_mxn"])
    g["general_public"] = ~g.service_class.isin(["restricted", "superseded"])
    g.to_file(PROC / "routes.gpkg", layer="documented", driver="GPKG")

    # ---- completeness audit -------------------------------------------------
    zones = gpd.read_file(PROC / "zones.gpkg", layer="ageb")
    blocks = pd.read_parquet(PROC / "blocks.parquet")
    pts = gpd.GeoDataFrame(blocks, geometry=gpd.points_from_xy(blocks.x, blocks.y), crs=CRS_METRIC)
    tj_blocks = pts[pts.CVE_MUN == "004"]
    tj_pop = tj_blocks["pop"].sum()

    def coverage(sub: gpd.GeoDataFrame, radius: float, blocks_=tj_blocks) -> float:
        if len(sub) == 0:
            return 0.0
        buf = sub.geometry.buffer(radius).union_all()
        inside = blocks_.geometry.within(buf)
        return float(blocks_.loc[inside, "pop"].sum() / blocks_["pop"].sum())

    tj_routes = g[g.route_id.map(lambda rid: "Tijuana" in (routes[rid].get("municipalities") or []))]
    gp = tj_routes[tj_routes.general_public]
    official = A["official_benchmarks"]
    by_class_routes = gp.groupby("service_class").route_id.nunique().to_dict()
    mass = gp[gp.service_class.isin(["microbus", "bus", "corridor_bus", "trunk", "suburban_bus"])]
    taxi = gp[gp.service_class.eq("route_taxi")]
    res = {
        "documented_patterns_metro": int(len(g)),
        "superseded_patterns": g.loc[g.superseded, "name"].tolist(),
        "documented_routes_metro": int(g.route_id.nunique()),
        "documented_routes_metro_general_public": int(g[g.general_public].route_id.nunique()),
        "tijuana_documented_routes_by_class": by_class_routes,
        "tijuana_documented_mass_routes": int(mass.route_id.nunique()),
        "tijuana_documented_taxi_routes": int(taxi.route_id.nunique()),
        "official_mass_routes": official["mass_routes"], "official_taxi_routes": official["taxi_routes"],
        "route_count_completeness_mass": mass.route_id.nunique() / official["mass_routes"],
        "route_count_completeness_taxi": taxi.route_id.nunique() / official["taxi_routes"],
        "tijuana_documented_route_km_mass": float(route_len[mass.route_id.unique()].sum()),
        "tijuana_documented_route_km_taxi": float(route_len[taxi.route_id.unique()].sum()),
        "official_route_km_mass": official["mass_route_km"], "official_route_km_taxi": official["taxi_route_km"],
        "coverage200_documented": {
            "route_taxi": coverage(taxi, 200), "microbus": coverage(gp[gp.service_class == "microbus"], 200),
            "bus_all_large": coverage(gp[gp.service_class.isin(["bus", "corridor_bus", "trunk", "suburban_bus"])], 200),
            "any_general_public": coverage(gp, 200),
        },
        "coverage400_documented_any": coverage(gp, 400),
        "coverage200_official": official["coverage200"],
        "tijuana_population_blocks": float(tj_pop),
    }
    res["route_km_completeness_mass"] = res["tijuana_documented_route_km_mass"] / official["mass_route_km"]
    res["route_km_completeness_taxi"] = res["tijuana_documented_route_km_taxi"] / official["taxi_route_km"]
    save_json(res, RESULTS / "supply_completeness.json")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
