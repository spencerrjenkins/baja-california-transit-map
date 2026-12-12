"""Step 6 - Baseline accessibility under bounded supply scenarios.

Scenario L (lower bound): documented general-public routes only.
Scenario U (upper bound): L + imputed hail-anywhere service on every named
trunk/primary/secondary/tertiary street inside the urbanized area. U is an
upper bound because the official 200 m coverage of route taxis alone (71.4%)
exceeds L's coverage of all modes; U deliberately over-serves.

For each census tract (AGEB) we compute, by transit and by car:
  * travel-time and generalized-cost matrices to every other AGEB
  * cumulative job accessibility within 30/45/60 minutes
For each census block: terrain-aware walking time to the nearest route.

Outputs: data/processed/od_{scenario}_{weight}.npy, results/access_baseline.parquet,
         data/processed/block_walk_access.parquet, data/processed/lines_{L,U}.gpkg
"""
from __future__ import annotations

import time

import geopandas as gpd
import numpy as np
import pandas as pd
from shapely.ops import linemerge

from config import PROC, RESULTS, CRS_METRIC, load_assumptions, save_json
from network import Network, Line

BATCH = 24


def documented_lines(A):
    r = gpd.read_file(PROC / "routes.gpkg", layer="documented")
    out = []
    r = r[r.service_class != "superseded"]
    for _, x in r.iterrows():
        out.append(Line(x.pattern_id, x.geometry, x.headway_min, x.speed_kmh, x.fare_mxn, x.service_class))
    return out, r


def latent_lines(A, zones):
    G = np.load(PROC / "street_graph.npz", allow_pickle=True)
    nodes = pd.read_parquet(PROC / "street_nodes.parquet")
    ways = pd.read_parquet(PROC / "street_ways.parquet")
    hw = G["hwclass"]
    m = np.isin(hw, ["trunk", "primary", "secondary", "tertiary"])
    u, v, wi = G["u"][m], G["v"][m], G["way_index"][m]
    from shapely.geometry import LineString
    segs = gpd.GeoDataFrame({"name": ways.name.values[wi]},
                            geometry=[LineString([(nodes.x[a], nodes.y[a]), (nodes.x[b], nodes.y[b])]) for a, b in zip(u, v)], crs=CRS_METRIC)
    urban = zones.geometry.union_all().buffer(200)
    segs = segs[segs.intersects(urban)]
    # Iteration 2: impute latent service only where no documented route runs
    # (segment midpoint farther than 150 m from every documented pattern).
    from shapely.strtree import STRtree
    docg = gpd.read_file(PROC / "routes.gpkg", layer="documented")
    tree = STRtree(docg[docg.service_class != "superseded"].geometry.values)
    mids = segs.geometry.interpolate(0.5, normalized=True).values
    hit = tree.query(mids, predicate="dwithin", distance=150)
    near = np.zeros(len(mids), bool)
    near[np.unique(hit[0])] = True
    segs = segs[~near]
    segs = segs[segs.name.str.len() > 0]
    out = []
    p = A["service_classes"]["latent_arterial"]
    gdf = []
    for name, g in segs.groupby("name"):
        u_ = g.geometry.union_all()
        geom = linemerge(u_) if u_.geom_type == "MultiLineString" else u_
        if geom.length < 500:
            continue
        out.append(Line("latent_" + name, geom, p["headway_min"], p["speed_kmh"], p["fare_mxn"], "latent_arterial"))
        gdf.append(dict(line_id="latent_" + name, name=name, geometry=geom))
    return out, gpd.GeoDataFrame(gdf, crs=CRS_METRIC)


def main() -> None:
    A = load_assumptions()
    R = A["routing"]
    zones = gpd.read_file(PROC / "zones.gpkg", layer="ageb")
    zones = zones[zones.POBTOT.fillna(0) > 0].reset_index(drop=True)
    blocks = pd.read_parquet(PROC / "blocks.parquet")
    jobs = pd.read_parquet(PROC / "jobs_points.parquet")

    doc, docg = documented_lines(A)
    lat, latg = latent_lines(A, zones)
    latg.to_file(PROC / "lines_latent.gpkg", driver="GPKG")
    print("documented lines", len(doc), "latent arterials", len(lat))

    # Population-weighted representative point per AGEB.
    b = blocks[blocks["pop"] > 0]
    pw = b.groupby("AGEB").apply(lambda g: pd.Series({"x": np.average(g.x, weights=g["pop"]), "y": np.average(g.y, weights=g["pop"])}), include_groups=False)
    zones["px"] = zones.CVEGEO.map(pw["x"]).fillna(zones["cx"])
    zones["py"] = zones.CVEGEO.map(pw["y"]).fillna(zones["cy"])

    results = {}
    access = zones[["CVEGEO", "municipality", "POBTOT", "marg", "share_hh_nocar", "jobs"]].copy()
    for scen, lines in {"L": doc, "U": doc + lat}.items():
        t0 = time.time()
        net = Network(A, spacing=R["spacing_m"], snap_max=R["snap_max_m"])
        for L in lines:
            net.add_line(L)
        net.build(R["vot_transit_mxn_h"], R["board_penalty_min"], R["max_wait_min"], exclude_classes=("restricted",))
        zo, zd = net.snap(np.c_[zones.px, zones.py])
        jo, jd = net.snap(np.c_[jobs.x, jobs.y])
        access[f"snap_m"] = zd
        for weight in ("time", "gcost"):
            OD = np.full((len(zones), len(zones)), np.inf, dtype=np.float32)
            acc = {T: np.zeros(len(zones)) for T in (30, 45, 60)}
            for i in range(0, len(zones), BATCH):
                D = net.sssp(zo[i:i + BATCH], weight, limit=R["limit_min"])
                OD[i:i + BATCH] = D[:, zo]
                dj = D[:, jo]
                for T in acc:
                    acc[T][i:i + BATCH] = (dj <= T) @ jobs.jobs.values
            np.save(PROC / f"od_{scen}_{weight}.npy", OD)
            for T in acc:
                access[f"jobs_{scen}_{weight}_{T}"] = acc[T]
        # Walk time from each block to nearest route.
        wt = net.walk_time_to_nearest_line(classes=None if scen == "U" else {"route_taxi", "microbus", "bus", "corridor_bus", "trunk", "suburban_bus"})
        bo, bd = net.snap(np.c_[blocks.x, blocks.y])
        blocks[f"walk_min_{scen}"] = wt[bo] + bd / (A["walk_speed_flat_kmh"] / 3.6) / 60.0
        results[scen] = {"lines": len(lines), "graph_nodes": int(net.n), "seconds": time.time() - t0}
        print(scen, results[scen])

    # Car baseline (drive network, plus terminal time at both ends).
    net = Network(A).build(R["vot_transit_mxn_h"], R["board_penalty_min"], R["max_wait_min"])
    du, dv, _, _ = net.drive
    dnodes = np.unique(np.concatenate([du, dv]))
    from scipy.spatial import cKDTree
    tr = cKDTree(np.c_[net.nodes.x.values[dnodes], net.nodes.y.values[dnodes]])
    _, zi = tr.query(np.c_[zones.px, zones.py]); zc = dnodes[zi]
    _, ji = tr.query(np.c_[jobs.x, jobs.y]); jc = dnodes[ji]
    term = A["routing"]["car_terminal_min"]
    OD = np.full((len(zones), len(zones)), np.inf, dtype=np.float32)
    acc = {T: np.zeros(len(zones)) for T in (30, 45, 60)}
    for i in range(0, len(zones), BATCH):
        D = net.sssp(zc[i:i + BATCH], "drive", limit=R["limit_min"]) + term
        OD[i:i + BATCH] = D[:, zc]
        for T in acc:
            acc[T][i:i + BATCH] = (D[:, jc] <= T) @ jobs.jobs.values
    np.save(PROC / "od_car_time.npy", OD)
    for T in acc:
        access[f"jobs_car_{T}"] = acc[T]

    access.to_parquet(RESULTS / "access_baseline.parquet")
    zones[["CVEGEO", "px", "py"]].to_parquet(PROC / "zone_points.parquet")
    blocks[["CVEGEO", "AGEB", "CVE_MUN", "pop", "x", "y", "walk_min_L", "walk_min_U"]].to_parquet(PROC / "block_walk_access.parquet")
    tot = access.POBTOT.sum()
    summ = {"scenarios": results}
    for k in [c for c in access.columns if c.startswith("jobs_")]:
        summ[k + "_popweighted_mean"] = float((access[k] * access.POBTOT).sum() / tot)
    for s in ("L", "U"):
        for thr in (5, 10, 15):
            summ[f"pop_share_walk_le_{thr}min_{s}"] = float(blocks.loc[blocks[f"walk_min_{s}"] <= thr, "pop"].sum() / blocks["pop"].sum())
    save_json(summ, RESULTS / "access_summary.json")
    print(summ)


if __name__ == "__main__":
    main()
