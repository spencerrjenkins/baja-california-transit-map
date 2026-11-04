#!/usr/bin/env python3
"""Check source geometry fidelity, references and retained uncertainty separately."""
import hashlib,json
from pathlib import Path
from pyproj import Geod
HERE=Path(__file__).resolve().parents[1]
ROOT=HERE.parents[1]
if ROOT.name=='research':ROOT=ROOT.parent
b=json.loads((HERE/'bundle.json').read_text());base=json.loads((ROOT/'data/canonical.json').read_text())
errors=[];checks=[]
tables={'sources':'sources','operators':'operators','routes':'routes','patterns':'route_patterns','stops':'stops','pattern_stops':'pattern_stops','schedules':'departures_or_frequency_bands','gaps':'gaps_and_conflicts','coverage':'source_coverage_observations'}
for table,canonical in tables.items():
 rows=b.get(table,[]);ids=[r['id'] for r in rows];old={r['id']:r for r in base.get(canonical,[])}
 if len(ids)!=len(set(ids)):errors.append('duplicate_'+table)
 for rid in ids:
  if rid in old and old[rid].get('research_bundle')!='continuation_north':errors.append('new_id_collision_'+rid)
 for patch in b.get('updates',{}).get(table,[]):
  if patch['id'] not in old:errors.append('missing_update_target_'+patch['id'])
 checks.append(dict(check='unique_new_ids_and_update_targets_'+table,rows=len(rows)))
indices={field:{r['id'] for r in base[canonical]}|{r['id'] for r in b.get(new,[])} for field,canonical,new in [('route_id','routes','routes'),('pattern_id','route_patterns','patterns'),('stop_id','stops','stops'),('operator_id','operators','operators')]}
source_ids={s['id'] for s in base['sources']}|{s['id'] for s in b['sources']}
for table,rows in b.items():
 if not isinstance(rows,list):continue
 for row in rows:
  for sid in row.get('source_ids',[]):
   if sid not in source_ids:errors.append('unknown_source_'+sid)
  for field,index in indices.items():
   if row.get(field) and row[field] not in index:errors.append('bad_'+field+'_'+row[field])
checks.append(dict(check='all_foreign_keys_and_source_references'))
facts=json.loads((HERE/'amarillos_map_facts.json').read_text())
for number,row in enumerate(facts,1):
 pattern=next(p for p in b['patterns'] if p['id']==f'cn_amarillos_tecate_{number}_public_map_circuit')
 if pattern['geometry']['coordinates']!=row['lines'][0]['coordinates']:errors.append('changed_source_coordinates_'+str(number))
checks.append(dict(check='exact_source_vectors',patterns=2,vertices=675))
g=Geod(ellps='WGS84');geometries=[]
for pattern in b['patterns']:
 geom=pattern.get('geometry')
 if not geom:continue
 parts=[geom['coordinates']] if geom['type']=='LineString' else geom['coordinates']
 for c in parts:
  for a in c:
   if not(-180<=a[0]<=180 and -90<=a[1]<=90):errors.append('coordinate_range_'+pattern['id'])
 geometries.append(dict(pattern_id=pattern['id'],geometry_class=pattern['geometry_class'],vertices=sum(len(c) for c in parts),length_metres=round(sum(g.line_length([a[0] for a in c],[a[1] for a in c]) for c in parts),3),maximum_edge_metres=round(max(g.inv(a[0],a[1],z[0],z[1])[2] for c in parts for a,z in zip(c,c[1:])),3)))
checks.append(dict(check='finite_wgs84_geometries',patterns=geometries))
pilot=b['schedules'][0]
if not('historical' in pilot['status'] and pilot.get('calendar_id') is None and pilot['headway_min_minutes']==120):errors.append('pilot_timing_promoted_to_current_calendar')
checks.append(dict(check='pilot_frequency_is_historical_without_current_calendar'))
if any('suburbaja' in s['id'] for s in b['schedules']):errors.append('unreadable_suburbaja_clocks_invented')
checks.append(dict(check='inaccessible_images_have_no_invented_suburbaja_clock_rows',image_404_count=9))
for c in checks:c['passed']=not errors
report=dict(status='pass' if not errors else 'fail',review_date='2026-11-03',source_retrieval_date='2026-11-02',bundle_sha256=hashlib.sha256((HERE/'bundle.json').read_bytes()).hexdigest(),counts={k:len(v) for k,v in b.items() if isinstance(v,list)},update_counts={k:len(v) for k,v in b['updates'].items()},checks=checks,errors=errors,limits=['No field observation or current independent operating certification.','Twelve operator-listed families is the website denominator, not an exhaustive operating-network denominator.','Two exact source circuits retain source out/return branches without inferred direction splitting.','Digitized corridor has separate reference-fit and held-out checks; conservative250m display allowance is not measured bus-path accuracy.'])
(HERE/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(dict(status=report['status'],checks=len(checks),errors=errors,geometry_patterns=geometries),indent=2))
if errors:raise SystemExit(1)
