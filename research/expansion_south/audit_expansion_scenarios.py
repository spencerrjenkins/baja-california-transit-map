#!/usr/bin/env python3
"""Refresh source-question passenger scenarios from current canonical data.

Writes only expanded_scenarios.json/md beside this script. Re-running after a
new source bundle arrives reselects real dated offers and exact matching fare
segments. No itinerary router, inferred connections, purchases or holds.
"""
import argparse,collections,copy,datetime,hashlib,json,pathlib,re,unicodedata
D=pathlib.Path(__file__).resolve().parent;ROOT=D.parents[2] if D.parent.name=='checkpoints' else D.parents[1]
def normalized(v):return re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',str(v)).encode('ascii','ignore').decode().lower())
def unique(xs):return list(dict.fromkeys(x for x in xs if x is not None))

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--canonical',type=pathlib.Path,default=ROOT/'data/canonical.json');ap.add_argument('--test-date',default='2026-11-03');args=ap.parse_args()
 raw=args.canonical.read_bytes();data=json.loads(raw);cutoff=data['metadata']['cutoff'];test=args.test_date;datetime.date.fromisoformat(test)
 R={r['id']:r for r in data['routes']};P={p['id']:p for p in data['route_patterns']};S={s['id']:s for s in data['stops']};C={s['id']:s for s in data['service_calendars']};SRC={s['id']:s for s in data['sources']};SCH={s['id']:s for s in data['departures_or_frequency_bands']};FARE={s['id']:s for s in data['fares']};PS=collections.defaultdict(list)
 for ps in data['pattern_stops']:PS[ps['pattern_id']].append(ps)
 for pid in PS:PS[pid].sort(key=lambda p:p.get('stop_sequence',p.get('sequence',0)) or 0)
 baseline_path=ROOT/'research/through_services/PASSENGER_SCENARIOS.json'
 if not baseline_path.exists():baseline_path=ROOT/'research/checkpoints/through_services/PASSENGER_SCENARIOS.json'
 base=json.loads(baseline_path.read_text());baseline={s['id']:s for s in base['scenarios']};rows=[]
 def source_refs(ids):return [dict(id=i,title=SRC[i].get('title',i),url=SRC[i].get('url'),retrieved_at=SRC[i].get('retrieved_at'),publication_date=SRC[i].get('publication_date')) for i in unique(ids) if i in SRC]
 def citymatch(stop_id,city):
  st=S.get(stop_id,{})
  if st.get('city'):return normalized(city) in normalized(st['city'])
  return normalized(city) in normalized(' '.join(str(st.get(k,'')) for k in ['name','id','locality','municipality']))
 def is_coach(route):return 'coach' in route.get('mode','') or route.get('mode') in ['in_state_intercity','regional_bus']
 def offers(origin,dest,operator=None,route_id=None):
  result=[]
  for s in SCH.values():
   r=R.get(s.get('route_id'),{})
   if not is_coach(r) or not s.get('departure_time') or not s.get('origin_stop_id') or not s.get('destination_stop_id'):continue
   date=s.get('service_date') or s.get('date')
   if not date or date<test:continue
   if route_id and r.get('id')!=route_id:continue
   if operator and normalized(operator) not in normalized(r.get('operator_id','')+' '+r.get('name','')):continue
   if not citymatch(s['origin_stop_id'],origin) or not citymatch(s['destination_stop_id'],dest):continue
   status=str(s.get('booking_status','')).lower()
   if any(v in status for v in ['sold_out','no_online_seats','not_operating','unavailable']):continue
   result.append(s)
  return sorted(result,key=lambda s:((s.get('service_date') or s.get('date')),s.get('departure_time',''),s['id']))
 def choose(candidates,prefer_clock=None):
  if not candidates:return None
  date=candidates[0].get('service_date',candidates[0].get('date'));same=[s for s in candidates if s.get('service_date',s.get('date'))==date]
  if prefer_clock:
   exact=[s for s in same if s.get('departure_time')==prefer_clock]
   if exact:return exact[0]
  return same[0]
 def matching_fares(s):
  out=[]
  for f in FARE.values():
   if f.get('amount') is None or not f.get('currency'):continue
   # Missing journey IDs are not a match. A fare needs a positive source-offer
   # identity before the dated segment checks below can establish applicability.
   linked_journey=bool(s.get('journey_id')) and f.get('journey_id')==s['journey_id']
   if not linked_journey and f.get('schedule_id')!=s['id'] and f.get('id') not in [s['id']+'_adult_fare',s['id']+'_fare']:continue
   if f.get('route_id')!=s.get('route_id'):continue
   if f.get('pattern_id') and f['pattern_id']!=s.get('pattern_id'):continue
   if f.get('origin_stop_id') and f['origin_stop_id']!=s.get('origin_stop_id'):continue
   if f.get('destination_stop_id') and f['destination_stop_id']!=s.get('destination_stop_id'):continue
   if f.get('service_date') and f['service_date']!=s.get('service_date',s.get('date')):continue
   if f.get('departure_time') and f['departure_time']!=s.get('departure_time'):continue
   category=str(f.get('category','')).lower()
   if any(v in category for v in ['child','student','senior']) and 'adult' not in category:continue
   out.append(f)
  return sorted(out,key=lambda f:f['id'])
 def snapshot(s):
  fields=['id','journey_id','route_id','pattern_id','calendar_id','service_date','date','departure_time','arrival_time','arrival_date','arrival_day_offset','origin_stop_id','destination_stop_id','timezone','arrival_timezone','destination_geographic_timezone','duration_minutes','provider_duration_minutes','arrival_clock_convention','evidence_type','booking_status','available_seats','seats_at_retrieval','source_flight_number','source_ids','query_id','booking_query_id','query_ids','source_template_id','source_run_anchor_event','full_advertised_extent_queried_for_this_run']
  ex={k:s[k] for k in fields if k in s};ex['schedule_id']=s['id'];ex['origin']=S.get(s.get('origin_stop_id'),{}).get('name');ex['destination']=S.get(s.get('destination_stop_id'),{}).get('name');ex['fare_ids']=[f['id'] for f in matching_fares(s)];ex['geometry_available']=bool(P.get(s.get('pattern_id'),{}).get('geometry'));ex['geometry_class']=P.get(s.get('pattern_id'),{}).get('geometry_class');ex['scope']='Independent source offer; not an operating observation, hold, purchase, guaranteed connection or proof every intermediate stop is known.'
  return ex
 def offer_text(s):
  date=s.get('service_date',s.get('date'));arrival_date=s.get('arrival_date');origin=S.get(s.get('origin_stop_id'),{});dest=S.get(s.get('destination_stop_id'),{})
  text=f"{date}: {origin.get('city',origin.get('name',s.get('origin_stop_id')))} {s.get('departure_time')} → {dest.get('city',dest.get('name',s.get('destination_stop_id')))} {s.get('arrival_time')}"
  if arrival_date:text+=' on '+arrival_date
  if s.get('duration_minutes') is not None:text+=f"; published/normalized elapsed {s['duration_minutes']} minutes"
  else:text+='; elapsed time withheld because the source clock convention is unverified or incomplete'
  if s.get('timezone'):text+='; departure timezone '+s['timezone']
  if s.get('arrival_timezone'):text+='; arrival timezone '+s['arrival_timezone']
  elif s.get('destination_geographic_timezone'):text+='; destination geographic zone '+s['destination_geographic_timezone']+' does not establish the displayed arrival-clock convention'
  return text+'.'
 def cost_text(examples):
  texts=[]
  for s in examples:
   fs=matching_fares(s)
   if not fs:texts.append(f"No exact dated full-segment fare matched to {s['id']}; fares for shorter segments are not substituted.");continue
   facts=unique([f"{f['amount']:g} {f['currency']}" for f in fs]);text=f"{s.get('service_date',s.get('date'))} {s.get('departure_time')}: exact matched one-way fare field "+' / '.join(facts)
   totals=unique([f"{f['api_total_with_markup']:g} {f['currency']}" for f in fs if f.get('api_total_with_markup') is not None])
   if totals:text+='; seller API total including returned markup '+ ' / '.join(totals)
   normal=unique([f"{f['normal_amount']:g} {f['currency']}" for f in fs if f.get('normal_amount') is not None and f['normal_amount']!=f['amount']])
   if normal:text+='; separate normal fare field '+ ' / '.join(normal)
   texts.append(text+'.')
  return ' '.join(texts)+' These are retrieval-time source quotes; final checkout, additional fees, availability and payment conditions require reconfirmation.'
 def terminal_text(stop_ids):
  parts=[]
  for sid in unique(stop_ids):
   s=S[sid];p=f"{s['name']} [{sid}]"
   if s.get('address'):p+=': '+s['address'].replace('\r',' ').replace('\n',' ')
   p+='; '+('located '+str(s.get('location_precision','source point')) if s.get('lon') is not None else 'unlocated reference; no city-centroid substitute')
   parts.append(p+'.')
  return ' '.join(parts)+' A mapped office/facility point does not establish a boarding entrance, bay, accessible path or legal walk.'
 def finalise(row):
  row.setdefault('cutoff',cutoff);row.setdefault('test_service_date',test);row.setdefault('status','partial');row.setdefault('end_to_end_trip_ready',False);row.setdefault('crossing_ids',[]);row.setdefault('examples',[])
  row['route_ids']=unique(row.get('route_ids',[])+[x['route_id'] for x in row['examples'] if x.get('route_id')]);row['pattern_ids']=unique(row.get('pattern_ids',[])+[x['pattern_id'] for x in row['examples'] if x.get('pattern_id')]);row['schedule_ids']=unique(row.get('schedule_ids',[])+[x.get('schedule_id',x.get('id')) for x in row['examples']]);row['fare_ids']=unique(row.get('fare_ids',[])+[f for x in row['examples'] for f in x.get('fare_ids',[])]);row['calendar_ids']=unique(row.get('calendar_ids',[])+[x.get('calendar_id') for x in row['examples']]);row['stop_ids']=unique(row.get('stop_ids',[])+[x[k] for x in row['examples'] for k in ['origin_stop_id','destination_stop_id'] if x.get(k)])
  sources=list(row.get('source_ids',[]))
  for table,ids in [(R,row['route_ids']),(P,row['pattern_ids']),(S,row['stop_ids']),(SCH,row['schedule_ids']),(FARE,row['fare_ids'])]:
   for i in ids:sources+=table[i].get('source_ids',[])
  row['selected_actual_service_dates']=sorted(set(x.get('service_date',x.get('date')) for x in row['examples'] if x.get('service_date',x.get('date'))));row['source_ids']=unique(sources);row['sources']=source_refs(row['source_ids']);row['geometry_evidence']=[dict(pattern_id=pid,geometry_available=bool(P[pid].get('geometry')),geometry_class=P[pid].get('geometry_class'),geometry_extent=P[pid].get('geometry_extent',P[pid].get('geometry_completeness')),service_status=P[pid].get('service_status',R[P[pid]['route_id']].get('service_status')),default_visibility=P[pid].get('default_visibility')) for pid in row['pattern_ids']]
  row['boarding_location_evidence']=[dict(stop_id=sid,name=S[sid]['name'],located=S[sid].get('lon') is not None,location_precision=S[sid].get('location_precision'),stop_type=S[sid].get('stop_type',S[sid].get('location_type'))) for sid in row['stop_ids']]
  row.setdefault('finding','Known source facts can be read from the delivered map/tables; the listed essential gaps prevent an independently verified complete itinerary.');row['refreshes_baseline_id']=row['id'] if row['id'] in baseline else None;rows.append(row)
 # Actual restored Ensenada route/points: catalog timings remain undated.
 rid='mg_route_ens_popular_juarez';pid=rid+'_catalog';ordered=PS[pid];chosen=[ordered[0]['stop_id'],ordered[len(ordered)//2]['stop_id'],ordered[-1]['stop_id']];freq=[s for s in SCH.values() if s.get('pattern_id')==pid];fares=[f for f in FARE.values() if f.get('route_id')==rid and f.get('evidence_type')=='reported']
 finalise(dict(id='scenario_ensenada_restored_boarding_line',name='Ensenada: find Popular Juarez boarding points and their restored route line',route_ids=[rid],pattern_ids=[pid],stop_ids=chosen,schedule_ids=[s['id'] for s in freq],fare_ids=[f['id'] for f in fares],boarding='The source path is now present with 544 exact catalog coordinates. '+terminal_text(chosen)+' Catalog markers describe mapped boarding/end locations; they are not independently verified physical stations. The 772-association Ensenada audit found 770 within 30 m and 2 within 78 m, without moving source points.',direction='Published source stop order is retained, but the path can combine directions or a circuit. Do not interpret the point sequence or reverse one polyline as a verified directional trip.',timing='Undated catalog frequency record: first 05:00, last 21:40, reported 14-minute frequency. Weekday/weekend/holiday applicability and direction are unknown; no clock-face departures are invented for '+test+'.',cost='Undated source quotes adult MXN 15.50 and student MXN 7.75; current validity, concession proof and payment method unverified.',transfers='No transfer, legal walking link or minimum connection time is established from source point proximity.',eligibility_and_access='Ordinary public category; exact curb, boarding sign and vehicle/stop wheelchair access unknown.',unknowns=['Current service-date applicability and operating reliability','Direction-specific boarding side and whether source endpoints are actual terminals','Current payment/concession rules and accessibility'],finding='The prior orphan-marker presentation is corrected: this catalog has both line and associated points. These geographic facts do not establish a travel-ready dated itinerary.'))
 # Unrestricted peripheral corridor, keeping source-specific fare/trace facts distinct.
 rid='tj_anb5pn';pids=[p['id'] for p in P.values() if p['route_id']==rid];primary='tj_anb5pn_catalog_pattern';named=[ps['stop_id'] for ps in PS[primary]];picked=[named[0],named[len(named)//2],named[-1]];fs=[f for f in FARE.values() if f.get('route_id')==rid]
 finalise(dict(id='scenario_urban_peripheral',name='Tijuana periphery: 5 y 10 → Natura por Pinos',route_ids=[rid],pattern_ids=pids,stop_ids=picked,fare_ids=[f['id'] for f in fs],boarding='The restored Pasajero line gives the named 5 y 10–Natura por Pinos corridor and orange/white bus livery. The linked 5 y 10, Clínica 27 and Natura landmark records are retained; their coordinates/curb positions remain unlocated rather than invented.',direction='Pasajero supplies the named outward corridor; a separate Tijuana en Ruta trace is supplemental and starts off. Coordinate order alone does not verify reverse divergence or terminal street sides.',timing='No defensible dated departures, headway bands or running time are stored for this route. A path is not a timetable.',cost='Supplemental Tijuana en Ruta source quotes adult MXN 17 and preferential MXN 8. These belong to that community source/pattern; effective date, exact segment, eligibility and payment are unverified and are not promoted to an official Pasajero/operator fare.',transfers='No guaranteed interchange or walking connection from another 5 y 10 service is supplied.',eligibility_and_access='Reported ordinary public bus corridor; operator corporate identity and vehicle/stop wheelchair access unresolved.',unknowns=['Current operating calendar and direction-specific boarding points','Exact current operator and terminal frontage','Current fare applicability, payment and concession proof','Running time, night/weekend differences and accessibility']))
 def dated_row(id,name,origin,dest,operator=None,route_id=None,prefer_clock=None,extra_gap=None):
  outall=offers(origin,dest,operator,route_id);backall=offers(dest,origin,operator,route_id);selected=[s for s in [choose(outall,prefer_clock),choose(backall)] if s]
  row=dict(id=id,name=name,route_ids=[route_id] if route_id else [],pattern_ids=[],stop_ids=[],examples=[snapshot(s) for s in selected],boarding=terminal_text([s[k] for s in selected for k in ['origin_stop_id','destination_stop_id']]),direction='Outbound and return are independently selected published offers. They are examples, not a proposed round trip or a guaranteed connection.',timing=' '.join(offer_text(s) for s in selected)+' The dated publication is a retrieval-time snapshot; source offers establish only their actual dates, not daily operation or reliability. Seat availability remains subject to the exact source booking-status field.',cost=cost_text(selected),transfers='Use only the source-supported journey. A no-connections seller flag is not proof of non-stop operation, all intermediate boarding points, or the full vehicle run beyond the searched endpoints. No arbitrary transfer chain is inserted.',eligibility_and_access='Public adult coach offer; current seat inventory, check-in, baggage, cancellation and assistance terms require operator confirmation. Wheelchair boarding remains unknown.',unknowns=['Live availability and final payable fare','Exact boarding entrance/platform and legal accessible access','Complete intermediate stopping pattern and any operator-mandated vehicle-change rules','Operational reliability and disruptions'])
  if extra_gap:row['unknowns'].append(extra_gap)
  row['available_offer_service_dates']=dict(outbound=sorted(set(s.get('service_date',s.get('date')) for s in outall)),inbound=sorted(set(s.get('service_date',s.get('date')) for s in backall)))
  row['selected_dated_offer_count']=len(selected);return row
 finalise(dated_row('scenario_dated_tufesa_intercity','Dated TUFESA: Tijuana Insurgentes ↔ Ensenada','Tijuana','Ensenada','tufesa',route_id='ei_tufesa_ensenada_tijuana_plus',prefer_clock='09:05:00',extra_gap='No source-traveled geometry for this exact terminal pair; do not substitute a schematic road chord'))
 son=dated_row('scenario_sonora','Dated TUFESA: Mexicali ↔ San Luis Río Colorado, Sonora','Mexicali','San Luis Río Colorado','tufesa',route_id='ts_tufesa_reported_mexicali_slrc_plus');son['timing']+=' Baja California and Sonora geographic timezones differ in November. Cross-zone source display-clock convention is unverified; short provider-duration values must not be read as actual elapsed time.';finalise(son)
 odm=dated_row('scenario_odm_mainland_full_endpoint','Ómnibus de México: Tijuana ↔ Uruapan, full advertised mainland endpoint','Tijuana','Uruapan',route_id='ei_odm_route_tijuana_uruapan');odm['transfers']='The operator source joins major city offers only when carrier/template share the same dated terminal event. The selected full TIJ–UPN or UPN–TIJ extent is explicitly queried; it is not a sum of arbitrary multi-transfer offers. Source Viaje=Escalas is retained and does not certify no stops or no vehicle change.';odm['direction']+=' Route identity continues throughSonora, Sinaloa, Nayarit, Jalisco and Michoacán; linked major points do not constitute a complete stop roster.';odm['unknowns'].append('Cross-zone source clock convention; no elapsed duration inferred from geographic zones');finalise(odm)
 cdmx=dated_row('scenario_odm_cdmx_partial_map','Ómnibus de México: Tijuana ↔ Ciudad de México, full identity with partial map extent','Tijuana','Ciudad de México',route_id='ei_odm_route_tijuana_ciudad_de_mexico')
 # Registry stop city is MexicoCdmx, so use exact code-defined endpoints when an
 # otherwise legitimate spelling differs; never substitute a shorter segment.
 if not cdmx['examples']:
  selected=[]
  for a,b in [('ei_odm_stop_TIJ','ei_odm_stop_MEX'),('ei_odm_stop_MEX','ei_odm_stop_TIJ')]:
   available=sorted([s for s in SCH.values() if s.get('route_id')=='ei_odm_route_tijuana_ciudad_de_mexico' and s.get('origin_stop_id')==a and s.get('destination_stop_id')==b and s.get('service_date','')>=test and s.get('full_advertised_extent_queried_for_this_run')],key=lambda s:(s['service_date'],s['departure_time'],s['id']));selected+=[available[0]] if available else []
  cdmx['examples']=[snapshot(s) for s in selected];cdmx['boarding']=terminal_text([s[k] for s in selected for k in ['origin_stop_id','destination_stop_id']]);cdmx['timing']=' '.join(offer_text(s) for s in selected)+' Published operator price/schedule offers do not verify seat availability or actual operation.';cdmx['cost']=cost_text(selected);cdmx['selected_dated_offer_count']=len(selected)
 cdmx['transfers']='Full advertised endpoint remainsCiudad de México, with dated source offers. The map has only the reconstructedTijuana–Guadalajara portion; Guadalajara–Ciudad de México and the exactMexico City boarding terminal remain unresolved. Do not truncate the service identity at the end of the drawn line or invent the missing road continuation.';cdmx['unknowns']+=['Guadalajara–Ciudad de México traveled geometry and exact Mexico City terminal','Cross-zone source display-clock convention and elapsed duration'];finalise(cdmx)
 # These queries are deliberately dynamic: new ClickBus offers, if assembled,
 # replace the previous no-dated-offer findings without hardcoding new IDs.
 def corridor(id,name,origin,dest,fallback):
  dated=dated_row(id,name,origin,dest)
  if dated['examples']:
   dated['finding']='Newly assembled dated operator/seller offers replace the earlier no-timetable claim. Exact examples and matched fares are source-linked; essential boarding/operation gaps remain.';return dated
  ids=[rid for rid in fallback if rid in R];pids=[p['id'] for p in P.values() if p['route_id'] in ids]
  return dict(id=id,name=name,route_ids=ids,pattern_ids=pids,stop_ids=unique([sid for rid in ids for sid in R[rid].get('stop_ids',[]) if sid in S]),examples=[],boarding='Reported terminal identities and any actual source coordinates are retained. No unknown terminal is replaced with a town centroid; confirm the exact provider, frontage and bay.',direction='Both reported direction patterns are retained where sourced. Their approximate road reconstructions are not independent operating observations.',timing='No usable dated departure for this city pair is present in the current canonical subset. Approximate highway geometry and historical directory information do not establish current clocks, days or frequency.',cost='No exact dated adult fare is linked to this corridor in the current subset. Unknown is not zero.',transfers='Approximate highway corridor only; service-specific toll/free choices, intermediate boarding, full through terminus and vehicle changes remain unverified. No connection or route is inferred from a road alone.',eligibility_and_access='Reported public coach category; current operation, booking/check-in, luggage and accessibility require operator confirmation.',unknowns=['Current dated outbound/return operation and seat availability','Current exact terminal/boarding frontage and intermediate stops','Dated fare/payment and in-vehicle duration','Exact service-specific traveled geometry and any vehicle changes'],available_offer_service_dates=dict(outbound=[],inbound=[]),selected_dated_offer_count=0,finding='The corridor is now geographically represented as approximate source-constrained highway linework, while current dated travel facts remain unknown. This row refreshes automatically if new qualifying offers are assembled.')
 finalise(corridor('scenario_sanfelipe','Mexicali ↔ San Felipe: source-backed corridor and dated-offer check','Mexicali','San Felipe',['ts_abc_reported_mexicali_san_felipe','ts_aguila_reported_mexicali_san_felipe']))
 finalise(corridor('scenario_southern_bc','Ensenada ↔ San Quintín: southern-community corridor and dated-offer check','Ensenada','San Quintín',['ts_abc_reported_ensenada_san_quint_n']))
 trans=corridor('scenario_transpeninsular','Tijuana/Ensenada ↔ La Paz, Baja California Sur','Tijuana','La Paz',['ts_aguila_reported_tijuana_la_paz','ts_abc_reported_ensenada_la_paz','ts_abc_reported_ensenada_cabo_san_lucas'])
 if not trans['examples']:
  alt=corridor('scenario_transpeninsular',trans['name'],'Ensenada','La Paz',['ts_aguila_reported_tijuana_la_paz','ts_abc_reported_ensenada_la_paz','ts_abc_reported_ensenada_cabo_san_lucas'])
  if alt['examples']:trans=alt
 trans['unknowns']+=['BC–BCS exact state-line stopping and last-mile boarding','Source departure/arrival clock convention across Baja California/BCS zones; no naive duration subtraction'];finalise(trans)
 # Island flights: keep separate offers and separate island ground-access status.
 airrid='core_asg_ensenada_cedros_guerrero'
 def air_offer(origin,dest):
  ss=[s for s in SCH.values() if s.get('route_id')==airrid and s.get('origin_stop_id')==origin and s.get('destination_stop_id')==dest and s.get('service_date','')>=test and s.get('booking_status')=='available'];return choose(sorted(ss,key=lambda s:(s['service_date'],s['departure_time'],s['id'])))
 selected=[s for s in [air_offer('core_airport_ENS','core_airport_ICD'),air_offer('core_airport_ICD','core_airport_ENS')] if s];islandids=[r['id'] for r in R.values() if r['id'].startswith('tjx_cedros_osm_')]
 finalise(dict(id='scenario_cedros',name='Ensenada/El Ciprés ↔ Isla de Cedros: dated ASG seats and unresolved island ground access',route_ids=[airrid]+islandids,pattern_ids=[p['id'] for p in P.values() if p['route_id'] in islandids],stop_ids=['core_airport_ENS','core_airport_ICD'],examples=[snapshot(s) for s in selected],boarding=terminal_text(['core_airport_ENS','core_airport_ICD'])+' Exact ASG check-in desk, deadline and airport-to-settlement boarding are unverified.',direction='Outbound and return are separate available-at-query dated seat offers. They are not a proposed same-day connection. A TIJ prefix in a source flight label does not establish public Tijuana boarding.',timing=' '.join(offer_text(s) for s in selected)+' Seat counts are retrieval-time snapshots; no flight-operation observation is claimed.',cost=cost_text(selected),transfers='Flight lines are schematic airport connections, not flight tracks. Cedros OSM Pueblo–Morro 002 and Ruta Secundaria have mapped community-source road fragments, but public eligibility/operator/currentness are unresolved; they do not establish an airport transfer. No boat or guaranteed onward island journey is supplied.',eligibility_and_access='Public individual ASG seat offers were listed; reconfirm seat availability, identification, baggage, assistance and check-in terms. Island employee transport must not be assumed unrestricted public transport.',unknowns=['Current ASG seat/fare confirmation and check-in requirements','Airport–settlement public ground service, fare and eligibility','Whether community-mapped island bus fragments are publicly usable/current','Vehicle/terminal wheelchair access and any boat connection']))
 grn=air_offer('core_airport_ENS','core_airport_GRN');finalise(dict(id='scenario_guerrero_gateway',name='Guerrero Negro airport gateway: flight evidence does not establish a BCS ground connection',route_ids=[airrid],stop_ids=['core_airport_GRN'],examples=[snapshot(grn)] if grn else [],boarding='Guerrero Negro airport is physically in Baja California in the reference geography; Guerrero Negro town is in Baja California Sur. They are not interchangeable boarding locations.',direction='A dated ASG airport segment is separate from an unverified onward ground crossing into the town/state.',timing=offer_text(grn) if grn else 'No available dated example selected; source query results remain in canonical tables.',cost=cost_text([grn]) if grn else 'No selected dated quote; onward ground fare unknown.',transfers='No public airport–town bus, taxi fare, boat connection, walking route or guaranteed state-line ground transfer has been established.',eligibility_and_access='Airline seat booking/check-in and onward ground eligibility are separate. Airport and vehicle assistance/accessibility unknown.',unknowns=['GRN source displayed clock convention and elapsed time','Public airport–town operator, route, boarding, calendar and price','State-line ground transfer and exact accessibility']))
 errors=[]
 for row in rows:
  for key,table in [('route_ids',R),('pattern_ids',P),('stop_ids',S),('schedule_ids',SCH),('fare_ids',FARE),('calendar_ids',C),('source_ids',SRC)]:
   for i in row[key]:
    if i not in table:errors.append(row['id']+': unknown '+key+' '+str(i))
  for ex in row['examples']:
   s=SCH[ex['schedule_id']]
   if s.get('pattern_id') not in row['pattern_ids']:errors.append(row['id']+': example missing pattern')
   for fid in ex['fare_ids']:
    if fid not in [f['id'] for f in matching_fares(s)]:errors.append(row['id']+': mismatched dated segment fare '+fid)
  if row['end_to_end_trip_ready']:errors.append(row['id']+': unsupported ready assertion')
 report=dict(metadata=dict(cutoff=cutoff,test_service_date=test,canonical_input=str(args.canonical.relative_to(ROOT)) if args.canonical.is_relative_to(ROOT) else str(args.canonical),canonical_sha256=hashlib.sha256(raw).hexdigest(),baseline_input=str(baseline_path.relative_to(ROOT)),scenario_count=len(rows),method='Read-only source-question audit. Exact canonical route/pattern/stop/schedule/fare IDs and dated full-segment matches; no routing, guessed walks, vehicle observation, holds or bookings. Re-run after assembling additional ClickBus/operator facts.',reference_validation_errors=errors,dated_scenarios=sum(bool(r['examples']) for r in rows),dated_examples=sum(len(r['examples']) for r in rows),scenario_merge_key='id; same-ID refreshed rows supersede stale prose, baseline file remains unchanged'),scenarios=rows)
 (D/'expanded_scenarios.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 md=['# Expanded passenger scenario audit','',f'Research cutoff: **{cutoff}**. Requested illustrative service date: **{test}**. These are source-question checks, not promised itineraries. Dated offers apply only to their actual dates; every row retains essential gaps.','',f'Canonical SHA256: `{report["metadata"]["canonical_sha256"]}`. Reference validation errors: **{len(errors)}**.']
 for row in rows:
  md+=['','## '+row['name'],'']
  for label,field in [('Boarding','boarding'),('Direction','direction'),('Timing','timing'),('Cost','cost'),('Transfers','transfers'),('Eligibility/access','eligibility_and_access')]:md+=['**'+label+':** '+row[field],'']
  if row['examples']:
   md+=['| Source offer | Departure | Arrival | Pattern | Matched fare IDs |','| --- | --- | --- | --- | --- |']
   for ex in row['examples']:md.append('| `'+ex['schedule_id']+'` | '+str(ex.get('service_date',ex.get('date')))+' '+str(ex.get('departure_time'))+' | '+str(ex.get('arrival_date','date not separately supplied'))+' '+str(ex.get('arrival_time'))+' | `'+str(ex.get('pattern_id'))+'` | '+', '.join('`'+v+'`' for v in ex['fare_ids'])+' |')
   md.append('')
  for label,key in [('Routes','route_ids'),('Patterns','pattern_ids'),('Stops','stop_ids'),('Schedule/frequency rows','schedule_ids'),('Fares','fare_ids')]:md.append('**'+label+':** '+(', '.join('`'+v+'`' for v in row[key]) or 'No sourced record selected')+'.')
  md+=['','**Remaining essential gaps:** '+'; '.join(row['unknowns'])+'.','','**Sources:** '+', '.join('['+str(s['title']).replace('[','').replace(']','')+']('+s['url']+')' if s.get('url') else '`'+s['id']+'`' for s in row['sources'])+'.','','**Finding:** '+row['finding']+' End-to-end ready: **no**.']
 (D/'expanded_scenarios.md').write_text('\n'.join(md)+'\n')
 print(json.dumps(report['metadata'],indent=2));assert not errors
if __name__=='__main__':main()
