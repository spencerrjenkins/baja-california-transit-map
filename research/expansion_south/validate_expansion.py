#!/usr/bin/env python3
import json,pathlib,collections,datetime,hashlib,math
from shapely.geometry import shape
D=pathlib.Path(__file__).parent;b=json.loads((D/'bundle.json').read_text());errors=[]
for table,rows in b.items():
 if not isinstance(rows,list):continue
 ids=[x.get('id') for x in rows]
 if None in ids:errors.append(table+' missing ID')
 if len(ids)!=len(set(ids)):errors.append(table+' duplicate ID')
 for r in rows:
  for field in ['start_date','end_date','date','service_date','retrieved_at','publication_date','verification_date']:
   if r.get(field):
    try:datetime.date.fromisoformat(r[field])
    except ValueError:errors.append(r['id']+' invalid '+field)
  if r.get('geometry'):
   g=shape(r['geometry'])
   if not g.is_valid or g.is_empty:errors.append(r['id']+' bad geometry')
   if not (-117<g.bounds[0]<-116 and 31.5<g.bounds[1]<32.3 and -117<g.bounds[2]<-116 and 31.5<g.bounds[3]<32.3):errors.append(r['id']+' out of bounds')
source={tuple(c) for f in json.loads((D/'cache/ensenada_road_reference.geojson').read_text())['features'] for c in f['geometry']['coordinates']}
checked=0
for p in b['patterns']:
 if not p.get('geometry'):continue
 co=p['geometry']['coordinates'];lines=co if p['geometry']['type']=='MultiLineString' else [co]
 for line in lines:
  for pt in line:
   checked+=1
   if tuple(pt) not in source:errors.append(p['id']+' non-source vertex')
r={'checked_at':'2026-11-02','errors':errors,'new_route_families':len(b['routes']),'new_patterns':len(b['patterns']),'mapped_new_patterns':sum(bool(x.get('geometry')) for x in b['patterns']),'recovered_existing_patterns':len(b['updates']['patterns']),'refined_existing_stops':len(b['updates']['stops']),'exact_osm_vertices_checked':checked,'bundle_sha256':hashlib.sha256((D/'bundle.json').read_bytes()).hexdigest(),'notes':'New urban2018 patterns remain historical/currentness-unresolved. WGS84 geometry, dates, IDs and exact road vertices checked; not operation or actual viewer test.'}
(D/'validation.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2));assert not errors
