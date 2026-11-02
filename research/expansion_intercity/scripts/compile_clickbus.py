#!/usr/bin/env python3
"""Normalize the ordinary public initial ClickBus listing, rejecting corrupted
auxiliary waypoints/geography. Only single-part offers become route services.
"""
import collections,datetime,hashlib,json,re,unicodedata
from pathlib import Path
P=Path(__file__).resolve().parents[1];C=P/'cache';ROOT=P.parents[1];B=json.load(open(P/'bundle.json'));BASE=json.load(open(ROOT/'research/through_services/bundle.json'))
def norm(x):return re.sub('[^a-z0-9]+','_',unicodedata.normalize('NFKD',str(x)).encode('ascii','ignore').decode().lower()).strip('_')
def hid(x):return hashlib.sha256(str(x).encode()).hexdigest()[:16]
def union(a,b):return list(dict.fromkeys((a or [])+(b or [])))
def city(name):
 n=norm(name)
 for token,value in [('aeropuerto_tijuana','Tijuana'),('tijuana','Tijuana'),('ensenada','Ensenada'),('mexicali','Mexicali'),('tecate','Tecate'),('san_luis_rio_colorado','San Luis Río Colorado'),('sonoyta','Sonoyta'),('hermosillo','Hermosillo'),('guadalajara','Guadalajara'),('central_del_norte','Ciudad de México'),('ciudad_de_mexico','Ciudad de México')]:
  if token in n:return value
 return None
STATES={'Tijuana':'Baja California','Ensenada':'Baja California','Mexicali':'Baja California','Tecate':'Baja California','San Luis Río Colorado':'Sonora','Sonoyta':'Sonora','Hermosillo':'Sonora','Guadalajara':'Jalisco','Ciudad de México':'Ciudad de México'}
TZ={k:'America/Tijuana' if v=='Baja California' else 'America/Hermosillo' if v=='Sonora' else 'America/Mexico_City' for k,v in STATES.items()}
OPS={'ABC':'ts_abc','Aguila':'ts_aguila','Elite Select':'ts_elite','Aguacaliente':'ei_cb_op_aguacaliente','Aguacaliente Select':'ei_cb_op_aguacaliente','Chihuahuenses Select':'ei_cb_op_chihuahuenses','Futura Select':'ei_cb_op_futura','Tufesa':'ts_tufesa'}
S='ei_cb_public_dated_queries';PL='ei_cb_public_place_catalog'
# Remove only this normalizer's prior rows; retain the other expansion stages.
for table,rows in B.items():
 if isinstance(rows,list):B[table]=[r for r in rows if not r.get('id','').startswith(('ei_cb_','ei_clickbus_query_'))]
for table,rows in B['updates'].items():B['updates'][table]=[r for r in rows if not r.get('id','').startswith('ei_cb_')]
R={r['id']:dict(r) for r in BASE['routes']+B['routes']};BP={r['id']:dict(r) for r in BASE['patterns']+B['patterns']};stops={r['id']:r for r in BASE['stops']+B['stops']}
for r in B['updates']['routes']:R[r['id']].update(r)
for r in B['updates'].get('patterns',[]):BP.setdefault(r['id'],{}).update(r)
for r in B['updates'].get('stops',[]):stops[r['id']].update(r)
old_sch={r['id']:r for r in B['schedules']};source_record_rows=[];queries=[];newroutes={};patterns={};newstops={};cal={};schedules={};fares={};rawfacts=[];excluded=[];conflicts=[];matched_tufesa=0
# Real independent terminal locations, not the erroneous seller airport point.
airport_node=next(r for r in json.load(open(ROOT/'research/expansion_core/osm_named_points.json')) if r['id']==8960809499)
OSM='ei_osm_road_reference'
def stop_for(name,part,which,op):
 n=norm(name);ct=city(name)
 shared=None
 if 'central_de_autobuses' in n or 'central_camionera' in n:
  shared={'Tijuana':'ts_terminal_tijuana','Ensenada':'ts_terminal_ensenada','Mexicali':'ts_terminal_mexicali','Tecate':'ts_terminal_tecate'}.get(ct)
 if shared and shared in stops:return shared
 if ct=='Mexicali' and op!='ts_tufesa' and n in ['mexicali_bcn','mexicali_baja_california']:return 'ts_terminal_mexicali'
 if 'aeropuerto' in n and ct=='Tijuana':
  sid='ei_cb_stop_tijuana_airport_bus_terminal'
  newstops[sid]=dict(id=sid,name=name,lon=airport_node['lon'],lat=airport_node['lat'],stop_type='coach_airport_terminal',municipality='Tijuana',state='Baja California',timezone='America/Tijuana',location_precision='mapped_named_airport_bus_station_not_verified_bay',source_ids=[S,OSM],source_feature='https://www.openstreetmap.org/node/8960809499',boarding_instructions='Mexican-side airport ground-bus terminal. Exact ABC counter/platform and current pickup must be confirmed on ticket. This is not the US CBX terminal.',wheelchair_boarding='unknown',notes='Seller catalog airport coordinate is about 7 km from the real airport and is rejected. Named OSM airport bus-terminal point used; no invented city/airport centroid.')
  return sid
 # Specific named TUFESA branches can be reconciled with the independent
 # used-terminal source records, never with a general city centroid.
 if op=='ts_tufesa':
  for word in ['carranza','civico','insurgentes','buenavista']:
   if word in n:
    candidates=[r for r in stops.values() if r['id'].startswith('ei_terminal_t_') and word in norm(r.get('name','')+' '+str(r.get('address') or '')) and (city(r.get('name','')+' '+r.get('city',''))==ct)]
    if len(candidates)==1:return candidates[0]['id']
 keygroup=('tufesa' if op=='ts_tufesa' else 'geb') if ct in ['San Luis Río Colorado','Sonoyta','Guadalajara'] else '';sid='ei_cb_stop_'+(keygroup+'_' if keygroup else '')+hid((keygroup+'|' if keygroup else '')+name);newstops.setdefault(sid,dict(id=sid,name=name,lon=None,lat=None,city=ct,municipality=ct if STATES.get(ct)=='Baja California' else None,state=STATES.get(ct),timezone=TZ.get(ct),stop_type='unlocated_published_coach_terminal',location_precision='unlocated',source_ids=[S],wheelchair_boarding='unknown',boarding_instructions='Use the exact published terminal name and ticket. A unique independent coordinate/entrance has not been resolved; no city centroid substituted.',notes='Unlocated factual boarding record. Seller place/auxiliary waypoint geography is not trusted without an independent match.'))
 return sid
# Existing class records can receive another reseller's exact dated quote.
def resolve_route(op,a,b,cl,airport):
 pool=[r for r in R.values() if r.get('operator_id')==op and {norm(r.get('origin')),norm(r.get('destination'))}=={norm(a),norm(b)}]
 if op=='ts_tufesa':
  t=norm(cl);tag='titanium_doble_piso' if 'doble' in t else 'titanium' if 'titan' in t else 'plus' if 'plus' in t else None
  pool=[r for r in pool if tag and r['id'].endswith('_'+tag)]
 if airport:pool=[]
 if len(pool)==1:return pool[0]['id'],False
 # One operator/city-pair family, with classes and terminals represented as patterns.
 aa,bb=sorted([a,b]);rid='ei_cb_route_'+norm(op)+'_'+norm(aa)+'_'+norm(bb)+('_airport' if airport else '')
 if op=='ts_tufesa':rid+='_'+norm(cl)
 return rid,True
for f in sorted(C.glob('clickbus_query_*_meta.json')):
 m=json.load(open(f));rf=C/m.get('result_file','missing')
 try:q=json.load(open(rf)) if rf.exists() else {}
 except ValueError:q={}
 raw=q.get('trips',{}).get('going',[]);single=[x for x in raw if len(x.get('parts',[]))==1]
 queries.append(dict(id=m['id'],origin_slug=m['origin_slug'],destination_slug=m['destination_slug'],service_date=m['service_date'],requested_service_date=m['service_date'],retrieved_at=m['retrieved_at'],request_start_utc=m['request_start_utc'],request_end_utc=m['request_end_utc'],source_ids=[S],url='https://www.clickbus.com.mx/trips?departure_place='+m['origin_slug']+'&arrival_place='+m['destination_slug']+'&departure_date='+m['service_date'],status='dated_single_part_offers_returned' if single else 'no_single_part_online_offer_not_absence_of_service',single_part_offer_count=len(single),multi_part_offer_count=len(raw)-len(single),response_sha256=m.get('response_sha256'),notes='Ordinary anonymous initial search only; no offer selected; no seat map, hold, reservation or purchase. Multipart connection products excluded from direct-service normalization. Empty response is not absence/cancellation evidence.'))
 for item in raw:
  if len(item.get('parts',[]))!=1:
   excluded.append(dict(query_id=m['id'],reason='multipart_itinerary_not_added_as_a_direct_service',part_count=len(item.get('parts',[]))));continue
  p=item['parts'][0];brand=p['busCompany']['name'];op=OPS.get(brand)
  if op is None:raise ValueError('Unreviewed ClickBus brand '+brand)
  a,b=city(item['from']),city(item['to'])
  if not a or not b:raise ValueError('Unresolved actual terminal city '+item['from']+' → '+item['to'])
  ds=p['departure']['waypoint']['schedule'];ars=p['arrival']['waypoint']['schedule'];dep=ds['date']+'T'+ds['time']+':00';arr=ars['date']+'T'+ars['time']+':00'
  if ds['date']!=m['service_date']:conflicts.append(dict(query_id=m['id'],field='returned_departure_date',requested=m['service_date'],returned=ds['date']))
  cl=p['bus'].get('serviceClass') or p['bus'].get('name') or 'unknown';airport='aeropuerto' in norm(item['from']+' '+item['to']);rid,isnew=resolve_route(op,a,b,cl,airport)
  if rid not in R:
   aa,bb=sorted([a,b]);rr=dict(id=rid,name=aa+' – '+bb+(' airport / aeropuerto' if airport else '')+' ('+brand+')',operator_id=op,marketed_brand=brand,origin=aa,destination=bb,mode='airport_shuttle' if airport else 'in_state_intercity' if STATES.get(a)==STATES.get(b)=='Baja California' else 'interstate_coach',municipalities=[x for x in [aa,bb] if STATES.get(x)=='Baja California'],external_jurisdictions=list(dict.fromkeys(STATES[x] for x in [aa,bb] if STATES.get(x)!='Baja California')),service_status='published_dated_seller_offers',geometry_class='unknown',source_ids=[S],route_family_id='ei_cb_family_'+norm(op)+'_'+norm(aa)+'_'+norm(bb),counting_unit='operator_marketed_city_pair_not_unique_full_vehicle_run',color='197C9C',eligibility='Ordinary publicly sold adult service; individual concession eligibility and quotas not inferred.',wheelchair_accessibility='unknown',notes='Single-part public listing, not an arbitrary connected itinerary. Full actual vehicle-run endpoints beyond this marketed pair remain unresolved. Different marketed classes, directions and resellers are not independent route families. Auxiliary waypoints contain placeholders and are not used as intermediate stops, geography or clocks. Source timezone metadata is generic/inconsistent for BC; geographic zones kept separately. No UTC conversion claimed. Prices/seat counts are retrieval snapshots, not observed operation or availability guarantees.')
   R[rid]=rr;newroutes[rid]=rr
  rr=R[rid];rr['source_ids']=union(rr.get('source_ids'),[S]);rr['service_status']='published_dated_seller_offers';rr['boarding_instructions']='Use the actual terminal and departure date on the ticket; exact platform/entrance unverified. Airport buses here serve the Mexican side, not CBX.' if airport else 'Use the exact source terminal for this dated departure and verify the headsign/platform on the ticket. A nearby office or city center is not an assumed boarding bay.';rr['fare_notes']='Dated adult base/promotion quotes; final fees and payment conditions not inspected. One-way market fare may cover only part of a through vehicle run.'
  direction='outbound' if a==rr['origin'] else 'inbound';osid=stop_for(item['from'],p,'departure',op);dsid=stop_for(item['to'],p,'arrival',op);ptag=norm(brand+'_'+cl)
  # Preserve canonical broad direction IDs for upgraded ABC records so its
  # existing approximate line opens the newly recovered timetable.
  oldpid=rid+'_'+direction
  pid=oldpid if op=='ts_abc' and oldpid in BP else rid+'_'+direction+'_'+ptag
  if pid not in patterns:
   old=BP.get(pid,{})
   patterns[pid]=dict(old,id=pid,route_id=rid,direction=direction,origin=item['from'],destination=item['to'],headsign=b,geometry=old.get('geometry'),geometry_class=old.get('geometry_class','unknown'),stop_ids=[],source_ids=union(old.get('source_ids'),[S]),service_status='published_dated_seller_offers',marketed_brand=brand,service_class=cl,notes=old.get('notes','')+' Direction-specific dated source terminal associations; not a complete intermediate-stop list. Auxiliary waypoint clocks/geography rejected. Source clock labels and generic timezone metadata remain unverified; no cross-zone elapsed conversion.')
  patterns[pid]['stop_ids']=union(patterns[pid]['stop_ids'],[osid,dsid]);dt=ds['date'];cid='ei_cb_date_'+dt;cal[cid]=dict(id=cid,start_date=dt,end_date=dt,dates=[dt],monday=0,tuesday=0,wednesday=0,thursday=0,friday=0,saturday=0,sunday=0,service_name='Explicit seller-offer date '+dt,source_ids=[S],notes='No recurring daily/weekend calendar inferred.')
  uid='ei_cb_offer_'+hid('|'.join([str(p.get('bookingEngine')),str(p['busCompany']['id']),str(p['trip_id']),osid,dsid,dep,arr]));existing=None
  if op=='ts_tufesa':
   matches=[r for r in old_sch.values() if r.get('route_id')==rid and r.get('provider_departure_timestamp')==dep and r.get('provider_arrival_timestamp')==arr and str(r.get('source_id','')).split('_')[-2:-1]==[str(p['trip_id'])]]
   if len(matches)==1:existing=matches[0];uid=existing['id'];pid=existing['pattern_id'];existing['source_ids']=union(existing['source_ids'],[S]);matched_tufesa+=1
  off=(datetime.date.fromisoformat(ars['date'])-datetime.date.fromisoformat(dt)).days;same=TZ.get(a)==TZ.get(b);wall=(datetime.datetime.fromisoformat(arr)-datetime.datetime.fromisoformat(dep)).total_seconds()/60
  if existing is None:schedules[uid]=dict(id=uid,journey_id=uid,route_id=rid,pattern_id=pid,calendar_id=cid,service_date=dt,date=dt,departure_time=ds['time']+':00',arrival_time=ars['time']+':00',arrival_date=ars['date'],arrival_day_offset=off,origin_stop_id=osid,destination_stop_id=dsid,timezone=None,geographic_origin_timezone=TZ.get(a),destination_geographic_timezone=TZ.get(b),source_timezone_value=ds.get('timezone'),source_arrival_timezone_value=ars.get('timezone'),duration_minutes=wall if same and wall>=0 else None,evidence_type='published_timetable',source_ids=[S],query_id=m['id'],source_trip_id=str(p['trip_id']),source_booking_engine=str(p.get('bookingEngine')),marketed_brand=brand,service_class=cl,available_seats=int(p['availableSeats']) if str(p.get('availableSeats','')).isdigit() else None,booking_status='published_offer_seat_count_snapshot',source_boarding_role_flag=p['bus'].get('transitPoint'),source_boarding_role_visible=p['bus'].get('transitPointVisible'),operating_dates_in_research_window=[dt],notes='Outer source date/clock fields only; explicit arrival date retained. Provider America/Mexico_City timezone conflicts with BC geographic zones, so absolute local/UTC clock convention is unresolved. Same-zone duration is the displayed clock-difference running time, not observed reliability. Source trip template may serve additional markets; this row is not a unique full-vehicle count. No seat/offer was selected.')
  base=float(p['departure']['price'])/100;promo=float(p['departure'].get('offer') or 0)/100;offer=promo if promo>0 else base;fid='ei_cb_fare_'+hid(uid+'|'+m['id']);fares[fid]=dict(id=fid,route_id=rid,pattern_id=pid,journey_id=uid,operator_id=op,service_date=dt,query_id=m['id'],origin_stop_id=osid,destination_stop_id=dsid,category='adult_one_way '+item['from']+' → '+item['to'],amount=offer,currency=p['departure'].get('currency','MXN'),normal_amount=base,evidence_type='dated_booking_query',booking_status='published_offer_seat_count_snapshot',source_ids=[S],payment_methods='Final checkout conditions not inspected',notes='Integer cents converted to MXN; real public page displayed 31200/21800 as MXN312.00/218.00; zero-valued offer fields are unavailable promotions, so the positive normal price is used. Normal and promotional amounts retained separately. Dynamic dated quote, not final all-inclusive or permanent fare.')
  rawfacts.append(dict(id='ei_cb_fact_'+hid(str(m['id'])+'|'+str(p['busCompany']['id'])+'|'+str(p['trip_id'])+'|'+dep+'|'+arr+'|'+osid+'|'+dsid),canonical_route_id=rid,journey_id=uid,pattern_id=pid,query_id=m['id'],origin_stop_id=osid,destination_stop_id=dsid,origin_city=a,destination_city=b,departure=dep,arrival=arr,source_trip_template_id=str(p['trip_id']),source_company_id=str(p['busCompany']['id']),source_booking_engine=str(p.get('bookingEngine')),marketed_brand=brand,service_class=cl,source_ids=[S],source_price_cents=p['departure']['price'],source_offer_cents=p['departure'].get('offer'),source_boarding_role_flag=p['bus'].get('transitPoint'),source_boarding_role_visible=p['bus'].get('transitPointVisible'),advertised_amenity_names=[v.get('name') for v in p.get('busServices',[])],notes='Factual outer fields only. Corrupted auxiliary waypoints, interface assets/logos, raw tracking/session state deliberately excluded. Same run sold in several markets/resellers must not count as independent buses.'))
used_patterns={r['pattern_id'] for r in rawfacts}
patterns={pid:p for pid,p in patterns.items() if pid in used_patterns}
# Apply patches without deleting immutable baseline evidence.
def patch(table,row):
 xs=B['updates'].setdefault(table,[]);old=next((x for x in xs if x['id']==row['id']),None)
 if old is None:xs.append(row)
 else:old.update(row)
for rid,r in R.items():
 if S not in r.get('source_ids',[]):continue
 if rid in newroutes:continue
 own=next((x for x in B['routes'] if x['id']==rid),None)
 if own is not None:own.update(r)
 else:patch('routes',r)
for pid,p in patterns.items():
 if pid in BP:patch('patterns',p)
 else:B['patterns'].append(p)
 for i,sid in enumerate(p['stop_ids'],1):B['pattern_stops'].append(dict(id='ei_cb_ps_'+hid(pid+'|'+sid),pattern_id=pid,stop_id=sid,stop_sequence=i if len(p['stop_ids'])==2 else None,source_ids=[S],notes='Published direction/terminal association, possibly alternate terminals. Exact per-journey endpoints are retained; no universal intermediate-stop order inferred.'))
B['routes']+=list(newroutes.values());B['stops']+=list(newstops.values());B['schedules']+=list(schedules.values());B['fares']+=list(fares.values());B['service_calendars']+=list(cal.values());B['booking_queries']+=queries;B.setdefault('source_route_records',[]).extend(rawfacts)
for oid,name in [('ei_cb_op_aguacaliente','Autobuses Aguacaliente / Select'),('ei_cb_op_chihuahuenses','Autobuses Chihuahuenses / Select'),('ei_cb_op_futura','Autobuses Futura / Select')]:B['operators'].append(dict(id=oid,name=name,source_ids=[S],notes='Marketed GEB brand in dated seller listings. Exact legal operating company behind the brand unverified; not substituted with the reseller.'))
B['sources'] += [dict(id=S,url='https://www.clickbus.com.mx/trips',title='ClickBus ordinary public dated initial trip listings',retrieved_at='2026-11-02',publication_date=None,status='retrieved',rights='Attributed factual offer extraction; seller/carrier reserved rights. No logos, copied interface, raw browser headers/session state or blanket open license.',notes='Normalfrontend calls adapter.clickbus.com.mx/api/trips/search. Outer dates, clocks, terminal names, line, class, price and seat facts are displayed to public users. A real browser verified cents conversion. No offer selected; no seat map, hold, reservation or purchase. Auxiliary Ankara placeholders, wrong coordinates and generic timezones are excluded from geographic and UTC claims.'),dict(id=PL,url='https://www.clickbus.com.mx/trips',title='ClickBus public place options:1642entries, used for exact query slugs only',retrieved_at='2026-11-02',status='retrieved',rights='Factual option names and IDs attributed; no blanket license.',notes='Ordinary frontend /api/places/get-all. Geography is unreliable: airport TIJ, Insurgentes, Santa Rosalía and BCS state codes contain errors. Groups are not boarding points. Slugs are query options only; physical terminal coordinates require an independent source.')]
B['gaps'] += [dict(id='ei_cb_metadata_errors',field='auxiliary_waypoints_geography_and_timezones',severity='high',status='open',source_ids=[S,PL],description='Auxiliary waypoints contain Ankara and duplicate clocks; the publisher airport point is 7 km off, Insurgentes/Santa Rosalía points have wrong geography, and BCS places are classified as BC. Generic America/Mexico_City timestamp metadata is not the BC geographic zone. Outer published facts are retained and faulty auxiliary data rejected. Exact cross-zone clock conventions and legal operating companies need confirmation.'),dict(id='ei_cb_missing_sanfelipe_menu',field='seller_coverage',severity='medium',status='open',source_ids=[PL],description='San Felipe BC was not found in the inspected public place menu; same-name Hidalgo, Oaxaca, Guanajuato and Coahuila options are not BC. No fabricated slug or no-service claim.')]
B['coverage'].append(dict(id='ei_cb_dated_search_coverage',date='2026-11-02',area='78 selected public corridor/terminal pair leads × 5 dates',status='expanded_dated_single_part_offers',queries_executed=len(queries),normalized_unique_market_offers=len(schedules),existing_exact_tufesa_offers_corroborated=matched_tufesa,new_market_route_records=len(newroutes),source_ids=[S,PL],denominator='Selected query matrix only; not an exhaustive operating roster',findings='ABC airport/regional and GEB brand departures recovered. Multipart itineraries excluded. Existing TUFESA provider trip ID plus exact dates/clocks matched when unique; another reseller quote is not another bus. Unknown full-run extent beyond the queried market remains explicit.'))
(P/'bundle.pending.json').write_text(json.dumps(B,ensure_ascii=False,indent=2));(P/'bundle.pending.json').replace(P/'bundle.json');(P/'clickbus_normalized_offers.json').write_text(json.dumps(rawfacts,ensure_ascii=False,indent=2));(P/'clickbus_exclusions.json').write_text(json.dumps(excluded,ensure_ascii=False,indent=2));(P/'clickbus_conflicts.json').write_text(json.dumps(conflicts,ensure_ascii=False,indent=2));summary=dict(queries=len(queries),new_unique_market_offer_rows=len(schedules),factual_offer_records=len(rawfacts),exact_existing_tufesa_offer_matches=matched_tufesa,new_route_market_records=len(newroutes),direction_class_patterns=len(patterns),new_located_airport_point=1,new_unlocated_terminal_records=sum(r.get('lon') is None for r in newstops.values()),date_conflicts=len(conflicts));(P/'clickbus_summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
