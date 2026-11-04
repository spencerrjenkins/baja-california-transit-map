#!/usr/bin/env python3
"""Validate source normalization, privacy and preserved source identities offline."""
import json,hashlib,datetime
from collections import Counter
from pathlib import Path
P=Path(__file__).resolve().parents[1];ROOT=P.parents[1]
b=json.loads((P/'bundle.json').read_text());base=json.loads((ROOT/'data/canonical.json').read_text());facts=json.loads((P/'costa_offer_facts.json').read_text());qs=json.loads((P/'seller_query_index.json').read_text());checks=[]
def check(name,condition,detail):
 checks.append(dict(name=name,status='pass' if condition else 'fail',detail=detail))
 if not condition:raise AssertionError(name+': '+str(detail))
KEYS={'patterns':'route_patterns','schedules':'departures_or_frequency_bands','gaps':'gaps_and_conflicts','coverage':'source_coverage_observations'}
new_ids={k:{r['id'] for r in v} for k,v in b.items() if isinstance(v,list)}
for table,rows in b.items():
 if isinstance(rows,list):check('unique_ids_'+table,len(rows)==len(new_ids[table]),len(rows))
for key,patches in b['updates'].items():
 old={r['id'] for r in base[KEYS.get(key,key)]};check('existing_patch_targets_'+key,all(p['id'] in old for p in patches),len(patches))
 check('one_patch_per_target_'+key,len(patches)==len({p['id'] for p in patches}),len(patches))
core=json.loads((ROOT/'research/continuation_core/bundle.json').read_text())
sources={r['id'] for r in base['sources']}|new_ids['sources']|{r['id'] for r in core.get('sources',[])}
missing=[]
def scan_sources(obj):
 if isinstance(obj,dict):
  for k,v in obj.items():
   if k in ['source_ids','inventory_source_ids']:
    missing.extend(s for s in v if s not in sources)
   else:scan_sources(v)
 elif isinstance(obj,list):
  for item in obj:scan_sources(item)
scan_sources(b);check('source_foreign_keys',not missing,sorted(set(missing)))
all_ids={}
for key in ['routes','patterns','stops','operators','service_calendars']:
 all_ids[key]={r['id'] for r in base[KEYS.get(key,key)]}|new_ids[key]
for key,rows in b.items():
 if not isinstance(rows,list):continue
 for r in rows:
  for fk,target in [('route_id','routes'),('canonical_route_id','routes'),('pattern_id','patterns'),('operator_id','operators'),('calendar_id','service_calendars'),('stop_id','stops'),('origin_stop_id','stops'),('destination_stop_id','stops')]:
   if r.get(fk):check('fk_'+key+'_'+r['id']+'_'+fk,r[fk] in all_ids[target],r[fk])
  if r.get('stop_ids'):check('stop_ids_'+r['id'],all(s in all_ids['stops'] for s in r['stop_ids']),r['stop_ids'])
counts=Counter(q['outcome'] for q in qs)
check('query_outcomes',len(qs)==111 and counts=={'returned_available_journeys':12,'no_online_offer_not_service_absence':97,'query_http_error_not_operating_status':1,'publisher_access_or_rate_limit_stop':1},dict(counts))
check('query_parameters_unique',len(qs)==len({(q['origin'],q['destination'],q['date']) for q in qs}),len(qs))
check('publisher_stop_last',qs[-1]['outcome']=='publisher_access_or_rate_limit_stop' and qs[-1]['search_status']==429,{'origin':qs[-1]['origin'],'destination':qs[-1]['destination'],'date':qs[-1]['date']})
check('all_positive_facts_preserved',len(facts)==len(b['schedules'])==12,len(facts))
expected_dates={'2026-11-03','2026-11-07','2026-11-08','2026-11-09','2026-11-16','2026-11-29'}
for rid in ['cs_cdo_tijuana_oaxaca','cs_cdo_tijuana_puebla']:
 rows=[s for s in b['schedules'] if s['route_id']==rid];check('positive_dates_'+rid,{r['service_date'] for r in rows}==expected_dates,len(rows))
for fact in facts:
 t=fact['source_offer'];qid=fact['query_id'];sch=next(s for s in b['schedules'] if s['query_id']==qid);fare=next(s for s in b['fares'] if s.get('query_id')==qid);source=next(r for r in b['source_route_records'] if r.get('query_id')==qid)
 check('service_date_match_'+qid,fact['requested_service_date']==fact['returned_service_date']==t['departure'].split('T')[0]==sch['service_date'],sch['service_date'])
 check('departure_preserved_'+qid,sch['departure_time']==t['departure'].split('T')[1]=='13:00:00',sch['departure_time'])
 check('arrival_duration_withheld_'+qid,all(sch.get(k) is None for k in ['arrival_time','arrival_date','arrival_day_offset','duration_minutes']),source['source_offer']['arrival'])
 check('source_raw_timing_preserved_'+qid,source['source_offer']['arrival']==t['arrival'] and source['source_offer']['duration']==t['duration'],[t['arrival'],t['duration']])
 check('displayed_fare_'+qid,fare['amount']==t['pricing']['total_with_markup']==3616 and fare['source_base_amount']==3200 and fare['source_markup_amount']==416,fare['amount'])
check('all_unproven_route_geometries_withheld',all(p['geometry'] is None for p in b['patterns'] if p['id'].startswith(('cs_cdo_','cs_sq_'))),'Four new routes have no invented geometry')
check('only_used_cdo_terminals',len([s for s in b['stops'] if s['id'].startswith('cs_cdo_terminal_')])==3,'Tijuana/Oaxaca/Puebla only')
check('new_stops_located_count',sum(s.get('lon') is not None for s in b['stops'])==3,'Five new named references remain unlocated')
check('rejected_facility_coordinates_withheld',all(s.get('lon') is None and s.get('lat') is None for s in b['stops'] if s['id'].startswith('cs_stop_sq_')),'No town centroids or reused Tijuana point')
check('named_localities_not_asserted_as_ordered_boarding_stops',all(r.get('stop_sequence') is None and r.get('source_locality_sequence') in [1,2,3] for r in b['pattern_stops'] if r['pattern_id']=='cs_sq_amilpa03_named_extent'),'Published route-name locality order retained separately; actual stop order unknown')
check('no_cdo_sanquintin_conflict_pin',not any('sq_cdo' in s['id'] for s in b['stops']),'Conflicting directory/seller points retained in unlocated lead only')
route_patch=b['updates']['routes'][0]
check('core_route_patch_does_not_replace_sources_notes',route_patch['id']=='core_comunder_27' and 'source_ids' not in route_patch and 'notes' not in route_patch,list(route_patch))
for period,day in [('matutino','friday'),('vespertino','sunday')]:
 pid='core_comunder_27_'+period;calid='cs_comunder601_'+day;orig=next(t for t in base['stop_times'] if t['id']==pid+'_t1');cal=next(c for c in b['service_calendars'] if c['id']==calid)
 check('operator_weekday_explicit_'+period,('viernes' if day=='friday' else 'domingos') in orig['time_original'] and orig['departure_time']=='17:15:00',orig['time_original'])
 check('weekday_calendar_unknown_term_'+period,cal['start_date'] is None and cal['end_date'] is None and cal[day] is True and sum(cal.get(d) is True for d in ['monday','tuesday','wednesday','thursday','friday','saturday','sunday'])==1,calid)
 check('geometry_not_patched_'+period,'geometry' not in next(p for p in b['updates']['patterns'] if p['id']==pid),pid)
 check('original_time_not_patched_'+period,all('time_original' not in p and 'departure_time' not in p for p in b['updates']['stop_times'] if p['id'].startswith(pid)),pid)
 check('schedule_clock_not_patched_'+period,'departure_time' not in next(s for s in b['updates']['schedules'] if s['id']==pid+'_schedule'),pid)
audit=json.loads((P/'sq_terminal_approach_audit.json').read_text())
for r in audit['audit']:
 original=next(p for p in base['route_patterns'] if p['id']==r['parent_pattern_id']);sha=hashlib.sha256(json.dumps(original['geometry'],sort_keys=True).encode()).hexdigest()
 check('original_highway_geometry_unchanged_'+r['pattern_id'],sha==r['parent_geometry_sha256'],sha)
 check('approach_gap_and_extent_'+r['pattern_id'],r['parent_join_gap_metres']==0 and r['maximum_edge_metres']<2000 and r['remaining_terminal_road_offset_metres']==89.498 and r['no_final_frontage_connector'] and r['previous_terminal_to_geometry_metres']>4800,r)
forbidden_keys={'authorization','request_headers','headers','search_id','anonymous_search_id','password','api_key','x-api-key'}
found=[]
def scan_private(obj,path=''):
 if isinstance(obj,dict):
  for k,v in obj.items():
   if k.lower() in forbidden_keys:found.append(path+'/'+k)
   scan_private(v,path+'/'+k)
 elif isinstance(obj,list):
  for i,v in enumerate(obj):scan_private(v,path+'/'+str(i))
 elif isinstance(obj,str) and ('Bearer ' in obj or 'AIzaSy' in obj):found.append(path)
scan_private(b);scan_private(facts,'facts');check('private_request_material_excluded',not found,found)
check('free_fares_are_explicitly_restricted',len([f for f in b['fares'] if f['amount']==0])==2 and all('eligible' in f['category'] and 'CEJUM' in f['category'] for f in b['fares'] if f['amount']==0),'No ordinary public zero fare implied')
result=dict(status='pass',checked_at='2026-11-03',checks=len(checks),counts={k:len(v) for k,v in b.items() if isinstance(v,list)},updates={k:len(v) for k,v in b['updates'].items()},query_outcomes=dict(counts),planned_query_parameters=132,executed_query_parameters=111,unexecuted_parameters_after_publisher_stop=21,material_limitations=['No observed operation or exhaustive current rural denominator','All Costa de Oro normalized arrivals/durations withheld','Six dated markets do not establish daily recurrence or unique buses','Potentially stale seller caches; source-created timestamps retained','ABC WAF and seller429 stop preserved; failures not absence','Unknown final ABC frontage and current exact boarding remain undrawn'],audit=checks)
(P/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print('PASS',len(checks),'checks')
