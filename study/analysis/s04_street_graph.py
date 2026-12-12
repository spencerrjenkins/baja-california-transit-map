"""Step 4 - Street graphs (walk and drive) with terrain-aware walking times.

Walk speed: Tobler's hiking function, v = 6 exp(-3.5 |s + 0.05|) km/h, scaled
so that flat ground gives the assumed urban walking speed (assumptions.json).
Grade s is computed per edge from the Copernicus GLO-30 DEM (both endpoints)
and evaluated in both directions, so uphill and downhill differ. Stairs keep
their mapped geometry; their grade is capped by the Tobler function.

Drive speed: free-flow by OSM class, scaled by a peak congestion factor
calibrated so that the network-wide mean peak speed matches TomTom's 2025
reported Tijuana peak average (assumptions.json).

Outputs: data/processed/walk_graph.npz, drive_graph.npz, nodes.parquet,
road_lines.parquet (for display).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import osmium
import rasterio
from pyproj import Transformer

from config import RAW, PROC, CRS_METRIC, load_assumptions, save_json

WALKABLE = {"primary", "secondary", "tertiary", "unclassified", "residential", "living_street", "service", "pedestrian",
            "footway", "steps", "path", "track", "road", "primary_link", "secondary_link", "tertiary_link", "trunk", "trunk_link"}
DRIVABLE = {"motorway": 90, "motorway_link": 50, "trunk": 70, "trunk_link": 40, "primary": 50, "primary_link": 35,
            "secondary": 45, "secondary_link": 30, "tertiary": 40, "tertiary_link": 30, "unclassified": 30,
            "residential": 25, "living_street": 10, "road": 25, "service": 15}


class Ways(osmium.SimpleHandler):
    def __init__(self):
        super().__init__()
        self.rows = []

    def way(self, w):
        hw = w.tags.get("highway")
        if hw is None:
            return
        if hw not in WALKABLE and hw not in DRIVABLE:
            return
        if w.tags.get("access") in ("private", "no") and hw not in ("footway", "path", "steps"):
            return
        try:
            coords = [(n.ref, n.lon, n.lat) for n in w.nodes]
        except osmium.InvalidLocationError:
            return
        oneway = w.tags.get("oneway") in ("yes", "1", "true") or hw in ("motorway", "motorway_link") or w.tags.get("junction") == "roundabout"
        foot = w.tags.get("foot")
        walk_ok = (hw in WALKABLE) and foot != "no" and not (hw in ("trunk", "trunk_link") and w.tags.get("sidewalk") in (None, "no", "none"))
        self.rows.append((w.id, hw, w.tags.get("name", ""), oneway, walk_ok, hw in DRIVABLE, coords))


def main() -> None:
    A = load_assumptions()
    h = Ways()
    h.apply_file(str(RAW / "tj_metro.osm.pbf"), locations=True, idx="flex_mem")
    print("ways", len(h.rows))

    node_ids = {}
    lon, lat = [], []
    edges = []  # (u, v, way_idx)
    for wi, (_, hw, name, oneway, walk_ok, drive_ok, coords) in enumerate(h.rows):
        prev = None
        for ref, x, y in coords:
            if ref not in node_ids:
                node_ids[ref] = len(lon)
                lon.append(x)
                lat.append(y)
            cur = node_ids[ref]
            if prev is not None and prev != cur:
                edges.append((prev, cur, wi))
            prev = cur
    lon = np.array(lon)
    lat = np.array(lat)
    tr = Transformer.from_crs("EPSG:4326", CRS_METRIC, always_xy=True)
    X, Y = tr.transform(lon, lat)

    # Elevation from Copernicus GLO-30 tiles (bilinear not needed at 30 m vs. node spacing).
    Z = np.full(len(lon), np.nan)
    for tif in sorted((RAW / "dem").glob("*.tif")):
        with rasterio.open(tif) as src:
            b = src.bounds
            m = (lon >= b.left) & (lon < b.right) & (lat > b.bottom) & (lat <= b.top)
            if m.any():
                vals = np.array([v[0] for v in src.sample(zip(lon[m], lat[m]))], dtype=float)
                Z[m] = vals
    Z = np.where(np.isnan(Z), np.nanmedian(Z), Z)

    E = np.array(edges, dtype=np.int64)
    u, v, wi = E[:, 0], E[:, 1], E[:, 2]
    length = np.hypot(X[u] - X[v], Y[u] - Y[v])
    hw = np.array([h.rows[i][1] for i in wi])
    oneway = np.array([h.rows[i][3] for i in wi])
    walk_ok = np.array([h.rows[i][4] for i in wi])
    drive_ok = np.array([h.rows[i][5] for i in wi])

    # DEM grade on short edges is noisy (30 m cells); smooth by enforcing a
    # minimum horizontal run of 30 m when computing grade.
    dz = Z[v] - Z[u]
    grade = dz / np.maximum(length, 30.0)
    grade = np.clip(grade, -0.6, 0.6)
    flat_kmh = A["walk_speed_flat_kmh"]
    tobler = lambda s: 6.0 * np.exp(-3.5 * np.abs(s + 0.05))
    scale = flat_kmh / tobler(0.0)
    t_fwd = length / (tobler(grade) * scale / 3.6)
    t_bwd = length / (tobler(-grade) * scale / 3.6)

    # Drive times with congestion factor calibrated to observed peak speed.
    ff = np.array([DRIVABLE.get(c, 0) for c in hw], dtype=float)
    dmask = drive_ok & (ff > 0)
    target = A["peak_mean_speed_kmh"]
    # length-weighted mean free-flow speed on arterials (trunk..tertiary) is
    # scaled to the observed peak mean (TomTom measures mostly main roads).
    art = dmask & np.isin(hw, ["motorway", "trunk", "primary", "secondary", "tertiary"])
    ff_mean = np.sum(length[art]) / np.sum(length[art] / ff[art])
    cong = target / ff_mean
    peak_speed = ff * cong
    d_time = np.where(dmask, length / np.maximum(peak_speed, 1) * 3.6, np.inf)

    np.savez_compressed(PROC / "street_graph.npz", u=u, v=v, length=length, t_walk_fwd=t_fwd, t_walk_bwd=t_bwd,
                        walk_ok=walk_ok, drive_ok=dmask, oneway=oneway, t_drive=d_time, hwclass=hw, way_index=wi)
    pd.DataFrame({"x": X, "y": Y, "lon": lon, "lat": lat, "z": Z}).to_parquet(PROC / "street_nodes.parquet")
    ways = pd.DataFrame([(r[0], r[1], r[2]) for r in h.rows], columns=["osm_id", "highway", "name"])
    ways.to_parquet(PROC / "street_ways.parquet")
    info = {"nodes": int(len(lon)), "edges": int(len(E)), "walk_edges": int(walk_ok.sum()), "drive_edges": int(dmask.sum()),
            "congestion_factor": float(cong), "arterial_freeflow_mean_kmh": float(ff_mean),
            "share_walk_edges_grade_over_10pct": float(np.mean(np.abs(grade[walk_ok]) > 0.10)),
            "share_walk_length_grade_over_15pct": float(np.sum(length[walk_ok & (np.abs(grade) > 0.15)]) / np.sum(length[walk_ok]))}
    save_json(info, PROC / "street_graph_info.json")
    print(info)


if __name__ == "__main__":
    main()
