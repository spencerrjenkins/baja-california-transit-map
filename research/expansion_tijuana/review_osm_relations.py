#!/usr/bin/env python3
"""Spatially screen the full-Mexico route-relation inventory for Baja membership."""
import json
from pathlib import Path
from shapely.geometry import shape,Point
from shapely.ops import unary_union
from shapely.prepared import prep
H=Path(__file__).resolve().parent;R=H.parents[1];CORE=R/'research/expansion_core'
reference=json.loads((R/'data/reference_geography.geojson').read_text());bc=prep(unary_union([shape(f['geometry']) for f in reference['features']]))
points=json.loads((CORE/'osm_named_points.json').read_text());nodeids={p['id'] for p in points if bc.covers(Point(p['lon'],p['lat']))}
roads=json.loads((CORE/'roads_mexico.geojson').read_text());wayids=set()
for f in roads['features']:
 cs=f['geometry']['coordinates'];a=cs[0];z=cs[-1]
 if max(a[0],z[0]) < -111.8 and max(a[1],z[1])>27.8 and (bc.covers(Point(*a[:2])) or bc.covers(Point(*z[:2]))):wayids.add(f['properties']['osm_way_id'])
del roads
relations=json.loads((CORE/'transit_relations.json').read_text());found=[]
for r in relations:
 n=[m['ref'] for m in r['members'] if m['type']=='n' and m['ref']in nodeids];w=[m['ref'] for m in r['members'] if m['type']=='w' and m['ref']in wayids]
 if n or w:found.append({'osm_relation_id':r['id'],'tags':r['tags'],'matched_baja_named_node_ids':n,'matched_baja_road_way_count':len(w),'already_in_inventory':r['id']in [8903260,8903261,8903262]})
out={'source_url':'https://download.geofabrik.de/north-america/mexico.html','snapshot':'2026-10-31T21:23:06Z','relation_count_screened':len(relations),'baja_reference_road_way_count':len(wayids),'baja_reference_named_node_count':len(nodeids),'spatial_matches':found,'limitations':'Reference-way extract includes allBaja major/localroads subjecttoitsfilter; this screen is not a claim that all public transport is mapped inOSM. Relations consisting solely of ways omitted by the roadfilter could be missed. Place-name matches elsewhere inMexico were excluded spatially. Road existence is notbus-service evidence.'}
(H/'osm_relations_review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(json.dumps(out,ensure_ascii=False,indent=2))
