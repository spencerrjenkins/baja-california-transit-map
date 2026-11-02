#!/usr/bin/env python3
"""Independent checks against retrieved factual query outputs, not only a mirror
of the normalized builders. No network, reservations or release mutations."""
import collections,datetime,json,re,hashlib
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parents[1];C=P/'cache';B=json.load(open(P/'bundle.json'));errors=[];checks=[]
def check(name,ok,**evidence):
 checks.append(dict(name=name,status='pass' if ok else 'fail',**evidence))
 if not ok:errors.append(name)
for table,rows in B.items():
 if isinstance(rows,list) and rows and isinstance(rows[0],dict) and all('id' in r for r in rows):
  ids=[r['id'] for r in rows];check('unique_ids_'+table,len(ids)==len(set(ids)),rows=len(ids),unique=len(set(ids)))
Q=[r for r in B['booking_queries'] if r['id'].startswith('ei_tap_query_')];pairs=json.load(open(P/'tap_current_pairs.json'));dates=['2026-11-03','2026-11-07','2026-11-08','2026-11-09','2026-11-16'];expected={(p['origin_code'],p['destination_code'],d) for p in pairs for d in dates};actual={(r['origin_code'],r['destination_code'],r['service_date']) for r in Q};check('all_public_catalog_pairs_on_all_five_dates',actual==expected,expected=len(expected),actual=len(actual),missing=sorted(expected-actual))
records=[r for r in B.get('source_route_records',[]) if r['id'].startswith('ei_odm')];date_mismatches=[];placeholders=0
qi={r['id']:r for r in Q}
for r in records:
 raw=r['source_offer'];dt=datetime.datetime.strptime(raw['FechaSalidaBoleto'],'%d/%m/%Y').date().isoformat();query=qi[r['query_id']]
 if dt!=query['service_date']:date_mismatches.append(r['id'])
 if not re.fullmatch(r'\d{2}:\d{2}',raw.get('HoraSalida','').strip()) or raw.get('DescripcionEmpresaCorrida','').strip() in ['', '0']:placeholders+=1
check('source_date_matches_actual_query',not date_mismatches,offers=len(records),date_mismatches=date_mismatches)
tap_failures=[]
for r in Q:
 meta=json.load(open(C/(r['id'][3:]+'_meta.json')))
 if meta.get('error') or meta.get('results_status')!=200:tap_failures.append(r['id'])
check('tap_all_950_latest_initial_search_responses_successful',not tap_failures,failed_query_ids=tap_failures,successful=len(Q)-len(tap_failures))
check('no_default_zero_rows_mapped_as_service',placeholders==0,invalid_rows=placeholders)
groups=collections.defaultdict(list)
for r in records:groups[r['journey_id']].append(r)
disconnected=[];mixed=[]
for key,rs in groups.items():
 templates={(r['source_company_code'],r['source_template_id']) for r in rs}
 if len(templates)!=1:mixed.append(key)
 graph=nx.Graph();graph.add_nodes_from(range(len(rs)));events=collections.defaultdict(list)
 for i,r in enumerate(rs):
  events[(r['origin_code'],r['departure'])].append(i);events[(r['destination_code'],r['arrival'])].append(i)
 for ids in events.values():graph.add_edges_from(zip(ids,ids[1:]))
 if not nx.is_connected(graph):disconnected.append(key)
check('reconciled_groups_share_exact_dated_terminal_events',not mixed and not disconnected,groups=len(groups),mixed_template_groups=mixed,disconnected_groups=disconnected,method='Common carrier/template plus exact terminal-code and datetime; FechaSalidaInicio alone not treated as vehicle date.')
BASE=json.load(open(P.parents[1]/'research/through_services/bundle.json'));ss={r['id']:r for r in B['schedules']};ps={r['id']:r for r in BASE['patterns']+B['patterns']};rs={r['id']:r for r in BASE['routes']+B['routes']};badfk=[]
for r in records:
 if r['journey_id'] not in ss or r['canonical_route_id'] not in rs or r['pattern_id'] not in ps:badfk.append(r['id'])
check('offer_to_journey_pattern_route_links',not badfk,offers=len(records),missing=badfk)
badoffset=[];crossduration=[]
for r in B['schedules']:
 if r.get('arrival_date') and r.get('service_date'):
  offset=(datetime.date.fromisoformat(r['arrival_date'])-datetime.date.fromisoformat(r['service_date'])).days
  if r.get('arrival_day_offset')!=offset:badoffset.append(r['id'])
 if r.get('destination_geographic_timezone') and r.get('geographic_origin_timezone',r.get('timezone'))!=r['destination_geographic_timezone'] and r.get('duration_minutes') is not None:crossduration.append(r['id'])
check('explicit_arrival_dates_normalized_without_rollover_guess',not badoffset,bad_rows=badoffset)
check('unverified_cross_zone_elapsed_durations_withheld',not crossduration,bad_rows=crossduration)
zero=[r['id'] for r in B['fares'] if r.get('amount')==0];check('no_unknown_zero_fare',not zero,zero_fares=zero)
geoms=list({r['id']:r for r in B['patterns']+B['updates']['patterns'] if r.get('geometry')}.values());badcoords=[]
for p in geoms:
 if p.get('geometry_class')!='approximate_corridor':badcoords.append(p['id']+':unsupported_geometry_claim')
 for x,y,*rest in p['geometry']['coordinates']:
  if not(-118<x<-98 and 19<y<33.1):badcoords.append(p['id']+':coordinate_bounds');break
check('reconstructions_classified_and_geographically_plausible',not badcoords,mapped_patterns=len(geoms),bad=badcoords)
check('no_same_group_clock_conflicts',json.load(open(P/'odm_clock_conflicts.json'))==[],conflicts=len(json.load(open(P/'odm_clock_conflicts.json'))))
# Independent ClickBus matrix/date/price/source identity checks.
CB=[r for r in B['booking_queries'] if r['id'].startswith('ei_clickbus_query_')];cbi={r['id']:r for r in CB};index=json.load(open(P/'clickbus_query_index.json'));cb_expected={(r['origin_slug'],r['destination_slug'],r['service_date']) for r in index};cb_actual={(r['origin_slug'],r['destination_slug'],r['service_date']) for r in CB};check('complete_clickbus_selected_matrix',len(index)==390 and cb_expected<=cb_actual and len(CB)==391,expected_matrix_queries=len(index),actual_queries=len(CB),initial_extra_query_count=len(CB)-len(index))
cbfacts=[r for r in B['source_route_records'] if r['id'].startswith('ei_cb_fact_')];badcb=[];raw_count=0;raw_cents={};http_bad=[]
for f in sorted(C.glob('clickbus_query_*_meta.json')):
 meta=json.load(open(f));raw=json.load(open(C/meta['result_file']))
 if meta.get('status_code')!=200:http_bad.append(meta['id'])
 for item in raw.get('trips',{}).get('going',[]):
  if len(item.get('parts',[]))!=1:continue
  raw_count+=1;p=item['parts'][0];d=p['departure']['waypoint']['schedule'];a=p['arrival']['waypoint']['schedule'];key=(meta['id'],str(p['busCompany']['id']),str(p['trip_id']),d['date']+'T'+d['time']+':00',a['date']+'T'+a['time']+':00');raw_cents[key]=(float(p['departure']['price']),float(p['departure'].get('offer') or 0))
  if d['date']!=meta['service_date']:badcb.append(meta['id']+':source_date')
for r in cbfacts:
 key=(r['query_id'],r['source_company_id'],r['source_trip_template_id'],r['departure'],r['arrival'])
 if key not in raw_cents:badcb.append(r['id']+':raw_source_missing')
 if r['journey_id'] not in ss or r['canonical_route_id'] not in rs or r['pattern_id'] not in ps:badcb.append(r['id']+':missing_link')
check('clickbus_raw_single_part_counts_dates_and_links',raw_count==len(cbfacts) and not badcb and not http_bad,raw_single_part_rows=raw_count,normalized_factual_rows=len(cbfacts),bad=badcb,http_errors=http_bad)
farebad=[];cents_verified=0
faremap={(r['journey_id'],r['query_id']):r for r in B['fares'] if r['id'].startswith('ei_cb_fare_')}
for r in cbfacts:
 key=(r['query_id'],r['source_company_id'],r['source_trip_template_id'],r['departure'],r['arrival']);base,promo=raw_cents[key];fare=faremap.get((r['journey_id'],r['query_id']))
 if fare is None or abs(fare['normal_amount']-base/100)>1e-8 or abs(fare['amount']-(promo if promo>0 else base)/100)>1e-8:farebad.append(r['id'])
 cents_verified+=1
check('clickbus_price_units_and_unavailable_promotion_sentinels',not farebad,verified=cents_verified,bad=farebad,method='Positive promotion cents if present; otherwise normal positive cents. Real page separately confirms cents display. No zero-field means a free fare.')
matched=[r for r in cbfacts if r['journey_id'].startswith('ei_journey_')];badmatch=[]
for r in matched:
 old=ss[r['journey_id']]
 if old['source_id'].split('_')[-2]!=r['source_trip_template_id'] or old['provider_departure_timestamp']!=r['departure'] or old['provider_arrival_timestamp']!=r['arrival']:badmatch.append(r['id'])
check('exact_existing_tufesa_market_offer_identity_preserved',not badmatch,matching_offer_rows=len(matched),bad=badmatch,method='Same provider trip number and both explicit dates/clocks; no second bus or independent corroboration claimed.')
allstops={r['id']:r for r in BASE['stops']+B['stops']};missing_stops=[]
for r in B['schedules']:
 for k in ['origin_stop_id','destination_stop_id']:
  if r.get(k) and r[k] not in allstops:missing_stops.append(r['id']+':'+k)
check('all_journey_endpoint_stop_references',not missing_stops,bad=missing_stops)
# Re-derive exact provider-event paths independently for geometry proof.
from source_event_graph import build,sequence
GS,BYP,_,_=build(B,BASE);badproof=[]
for a in json.load(open(P/'dated_regional_geometry_audit.json')):
 if a['status']!='approximate_regional_road_corridor':continue
 pid=a['pattern_id'];q=[tuple(v) for v in a['source_event_path']];key=tuple(a['source_provider_template']);g=GS.get(key)
 if g is None or not all(g.has_edge(u,v) for u,v in zip(q,q[1:])):badproof.append(pid)
 if any({u,v}=={'Ensenada','Mexicali'} for u,v in zip(a['mapped_cities'],a['mapped_cities'][1:])):badproof.append(pid+':unsupported_Ensenada_Mexicali_branch')
check('dated_regional_geometry_has_exact_event_edge_proof',not badproof,bad=badproof,mapped=sum(a['status']=='approximate_regional_road_corridor' for a in json.load(open(P/'dated_regional_geometry_audit.json'))))
spacing_path=P/'road_spacing_audit.json'
if spacing_path.exists():
 spacing=json.load(open(spacing_path));check('road_spacing_and_original_geometry_deviation',spacing['status']=='pass' and spacing['maximum_current_drawn_segment_metres']<=2000.01 and spacing['maximum_measured_hausdorff_metres_epsg3857']<=15.01,mapped_patterns=spacing['patterns'],maximum_drawn_edge_metres=spacing['maximum_current_drawn_segment_metres'],maximum_hausdorff_metres_epsg3857=spacing['maximum_measured_hausdorff_metres_epsg3857'],unchanged_service_facts_sha256=spacing['unchanged_service_facts_sha256'])
result=dict(status='pass' if not errors else 'fail',errors=errors,checks=checks,counts=dict(reservamos_queries=len([r for r in B['booking_queries'] if r['id'].startswith('ei_query_')]),reservamos_origin_destination_offers=len([r for r in B['schedules'] if r['id'].startswith('ei_journey_')]),odm_queries=len(Q),odm_market_offers=len(records),odm_reconciled_source_journey_groups=len(groups),odm_corridor_families=len([r for r in B['routes'] if r['id'].startswith('ei_odm')]),odm_direction_patterns=len([r for r in B['patterns'] if r['id'].startswith('ei_odm')]),clickbus_queries=len(CB),clickbus_factual_single_part_offer_rows=len(cbfacts),clickbus_new_unique_market_offers=len([r for r in B['schedules'] if r['id'].startswith('ei_cb_offer_')]),exact_existing_tufesa_matches=len(matched),clickbus_new_route_market_records=len([r for r in B['routes'] if r['id'].startswith('ei_cb_route_')]),mapped_patterns=len(geoms)),limitations='Programmatic research consistency audit, not proof of actual operations, exact bus paths, future seat availability or exhaustive carrier coverage.')
(P/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps(result,ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
