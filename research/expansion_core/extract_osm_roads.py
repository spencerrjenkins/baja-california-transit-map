#!/usr/bin/env python3
"""Extract licensed road reference facts for evidenced itinerary reconstruction.

Roads are not bus routes. This reference dataset is never counted as passenger
service. A later reconstruction must cite actual operator/itinerary evidence.
"""
import hashlib
import json
import time
from pathlib import Path

import osmium

HERE=Path(__file__).resolve().parent
SOURCE=HERE/"cache/mexico-latest.osm.pbf"
MAIN={"motorway","motorway_link","trunk","trunk_link","primary","primary_link"}


class Extract(osmium.SimpleHandler):
    def __init__(self):
        super().__init__();self.ways=[];self.points=[];self.relations=[];self.invalid=0

    def node(self,node):
        lon,lat=node.location.lon,node.location.lat
        if not(-117.6<=lon<=-108 and 22<=lat<=33):return
        tags=dict(node.tags)
        if tags.get("place") or tags.get("highway")=="bus_stop" or tags.get("amenity")=="bus_station" or tags.get("public_transport") in ["platform","station"]:
            self.points.append(dict(id=node.id,lon=lon,lat=lat,tags=tags))

    def way(self,way):
        tags=dict(way.tags);highway=tags.get("highway")
        if not highway:return
        try:
            first=way.nodes[0];west=-117.6<=first.lon<=-112 and 22<=first.lat<=33
            if highway not in MAIN and not(west and highway in ["secondary","secondary_link","tertiary","tertiary_link","residential","unclassified","living_street","service"]):return
            if tags.get("access") in ["private","no"] and tags.get("bus") not in ["yes","designated"]:return
            coords=[[n.lon,n.lat] for n in way.nodes]
        except (osmium.InvalidLocationError,IndexError):self.invalid+=1;return
        if len(coords)<2:return
        self.ways.append(dict(type="Feature",id=way.id,geometry=dict(type="LineString",coordinates=coords),properties=dict(osm_way_id=way.id,node_ids=[n.ref for n in way.nodes],**tags)))

    def relation(self,relation):
        tags=dict(relation.tags)
        if tags.get("type")=="route" and tags.get("route") in ["bus","share_taxi","minibus","coach","ferry"]:
            self.relations.append(dict(id=relation.id,tags=tags,members=[dict(type=m.type,ref=m.ref,role=m.role) for m in relation.members]))


if __name__=="__main__":
    start=time.monotonic()
    if SOURCE.stat().st_size!=647980100:raise SystemExit("OSM download is incomplete or a different snapshot; verify before updating size expectation.")
    handler=Extract()
    cache=HERE/"cache/node_location_index.bin"
    if cache.exists():cache.unlink()
    handler.apply_file(str(SOURCE),locations=True,idx="sparse_file_array,"+str(cache),filters=[osmium.filter.KeyFilter("highway","place","public_transport","amenity","route")])
    (HERE/"roads_mexico.geojson").write_text(json.dumps(dict(type="FeatureCollection",features=handler.ways),ensure_ascii=False),encoding="utf-8")
    (HERE/"osm_named_points.json").write_text(json.dumps(handler.points,ensure_ascii=False),encoding="utf-8")
    (HERE/"transit_relations.json").write_text(json.dumps(handler.relations,ensure_ascii=False),encoding="utf-8")
    result=dict(road_ways=len(handler.ways),reference_points=len(handler.points),transit_relations_mexico=len(handler.relations),invalid_ways=handler.invalid,seconds=round(time.monotonic()-start,2),source_url="https://download.geofabrik.de/north-america/mexico-latest.osm.pbf",source_snapshot="2026-10-31T21:23:06Z",source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),rights="© OpenStreetMap contributors, ODbL1.0. Roads are reference data, not bus-service evidence.")
    (HERE/"osm_extract_manifest.json").write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2),flush=True)
