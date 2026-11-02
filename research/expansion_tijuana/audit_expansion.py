#!/usr/bin/env python3
"""Check independent source preservation and expansion references before assembly."""
from pathlib import Path
import json,hashlib,re,html
from lxml import etree as E
from shapely.geometry import shape
H=Path(__file__).resolve().parent;R=H.parents[1];N={'k':'http://www.opengis.net/kml/2.2'}
b=json.loads((H/'bundle.json').read_text());aliases={'patterns':'route_patterns','schedules':'departures_or_frequency_bands','gaps':'gaps_and_conflicts','coverage':'source_coverage_observations'};tables={};errors=[]
for part in ['core','municipal_gis','local_networks','through_services']:
 d=json.loads((R/'research'/part/'bundle.json').read_text())
 for key,rows in d.items():
  if not isinstance(rows,list):continue
  key=aliases.get(key,key);table=tables.setdefault(key,{})
  for row in rows:
   if isinstance(row,dict) and row.get('id'):table[row['id']]=dict(row)
for key,rows in b.items():
 if not isinstance(rows,list):continue
 key=aliases.get(key,key);table=tables.setdefault(key,{})
 ids=[r['id'] for r in rows if isinstance(r,dict) and r.get('id')]
 if len(ids)!=len(set(ids)):errors.append({'code':'duplicate_expansion_id','table':key})
 for row in rows:
  if not isinstance(row,dict) or not row.get('id'):continue
  if row['id']in table:errors.append({'code':'new_row_duplicates_existing','table':key,'id':row['id']})
  table[row['id']]=dict(row)
for key,rows in b['updates'].items():
 key=aliases.get(key,key)
 for row in rows:
  if row['id'] not in tables.get(key,{}):errors.append({'code':'missing_patch_target','table':key,'id':row['id']})
  else:tables[key][row['id']].update(row)
for key,rows in tables.items():
 for row in rows.values():
  for field,table in [('route_id','routes'),('operator_id','operators'),('pattern_id','route_patterns'),('stop_id','stops')]:
   if row.get(field) and row[field]not in tables.get(table,{}):errors.append({'code':'broken_reference','table':key,'id':row['id'],'field':field,'value':row[field]})
  for sid in row.get('source_ids',[]):
   if sid not in tables.get('sources',{}):errors.append({'code':'unknown_source','table':key,'id':row['id'],'source_id':sid})
def horizontal(g):
 if g['type']=='LineString':return {'type':'LineString','coordinates':[[v[0],v[1]] for v in g['coordinates']]}
 if g['type']=='MultiLineString':return {'type':'MultiLineString','coordinates':[[[v[0],v[1]] for v in seg] for seg in g['coordinates']]}
 raise ValueError(g['type'])
def digest(g):return hashlib.sha256(json.dumps(horizontal(g),sort_keys=True,separators=(',',':')).encode()).hexdigest()
source_shapes=set()
for p in (R/'research/local_networks/cache').glob('*.html'):
 m=re.search(r'data-geojson="([^"]+)"',p.read_text())
 if not m:continue
 raw=json.loads(html.unescape(m[1]))
 for feature in raw.get('features',[]):
  g=feature.get('geometry')
  if g and g['type']=='LineString':source_shapes.add(digest(g))
for fname in ['ruta664.kml','violeta.kml']:
 tree=E.parse(str(H/'cache'/fname))
 for ln in tree.findall('.//k:LineString',N):
  c=[[float(x) for x in word.split(',')[:2]] for word in ln.findtext('k:coordinates',namespaces=N).split()];source_shapes.add(digest({'type':'LineString','coordinates':c}))
ways={f['properties']['osm_way_id']:f for f in json.loads((H/'osm_new_relation_ways.geojson').read_text())['features']}
for rel in json.loads((H/'osm_new_relation_records.json').read_text()):
 if rel['id']not in [3215158,3211507]:continue
 source_shapes.add(digest({'type':'MultiLineString','coordinates':[ways[m['ref']]['geometry']['coordinates'] for m in rel['members'] if m['type']=='w']}))
patterns=b['patterns']+b['updates']['patterns'];mapped=0
for p in patterns:
 g=p.get('geometry')
 if not g:continue
 mapped+=1
 if digest(g)not in source_shapes:errors.append({'code':'geometry_not_exact_source_xy','pattern_id':p['id']})
 ls=shape(g)
 if not ls.is_valid:errors.append({'code':'invalid_source_geometry','pattern_id':p['id']})
 x1,y1,x2,y2=ls.bounds
 if not(-118<x1<x2<-114 and 27<y1<y2<33):errors.append({'code':'implausible_baja_coordinates','pattern_id':p['id'],'bounds':ls.bounds})
cedros=[r for r in b['routes'] if r['id'].startswith('tjx_cedros_osm_')]
for r in cedros:
 if not r['service_status'].startswith('existence_unresolved') or 'Public boarding is not established'not in r['eligibility']:errors.append({'code':'cedros_access_uncertainty_lost','route_id':r['id']})
if len(cedros)!=2:errors.append({'code':'cedros_relation_count','found':len(cedros)})
if any('cedros' in s['id'] for s in b['schedules']):errors.append({'code':'unsupported_cedros_public_timetable'})
stopaudit=json.loads((H/'tijuana_stop_alignment.json').read_text());far=[x for x in stopaudit if x['distance_to_any_source_pattern_m']>150]
report={'checked_at':'2026-11-02','bundle_sha256':hashlib.sha256((H/'bundle.json').read_bytes()).hexdigest(),'new_table_rows':{k:len(v) for k,v in b.items() if isinstance(v,list)},'patch_rows':{k:len(v) for k,v in b['updates'].items()},'mapped_geometries_checked_against_exact_source_xy':mapped,'source_coordinate_reconstruction_or_snapping':False,'located_catalog_stop_associations_checked':len(stopaudit),'stop_associations_over150m':far,'cedros_relations_checked':2,'verified_current_public_cedros_services':0,'errors':errors,'error_count':len(errors),'limits':'This audit checks source preservation, references and declared uncertainty. It does not observe bus operation, certify boarding, prove a public service roster, or replace the root KML/GIS/viewer validation.'}
(H/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
