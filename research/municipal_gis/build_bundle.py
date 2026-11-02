"""Normalize public source facts; proprietary RuteaMX paths deliberately omitted.
Run with: .venv/bin/python research/municipal_gis/build_bundle.py
Source caches acquired by fetch_sources.py are internal research inputs.
"""
import json,re,hashlib,collections,pathlib
from bs4 import BeautifulSoup
D=pathlib.Path(__file__).parent
DATE='2026-11-01'
B={k:[] for k in ['sources','operators','routes','patterns','stops','pattern_stops','schedules','fares','gaps','coverage','exclusions','field_evidence','reconciliation']}
WFS='https://www.mexicali.gob.mx/sitioimip/geovisor/geoserver/ows?service=WFS&version=1.0.0&request=GetFeature&typeName={}&outputFormat=application%2Fjson&srsName=EPSG%3A4326'
ops={};routes={};stops={}
def slug(t):return re.sub('[^a-z0-9]+','_',t.lower()).strip('_')
def op(name):
 if name not in ops:
  i='mg_op_'+slug(name);ops[name]=i;B['operators'].append({'id':i,'name':name,'country':'MX','agency_timezone':'America/Tijuana','notes':'Source operator grouping; legal corporate identity not independently resolved.'})
 return ops[name]
def source(i,url,title,pub=None,path=None,rights='Source-specific rights not specified; attribution retained. No blanket open license asserted.',notes=''):
 row={'id':i,'url':url,'title':title,'retrieved_at':DATE,'publication_date':pub,'status':'opened_and_read','rights':rights,'notes':notes}
 if path and (D/path).exists():row['sha256']=hashlib.sha256((D/path).read_bytes()).hexdigest()
 B['sources'].append(row)
def gap(i,kind,entity,missing,action,sources=[]):B['gaps'].append({'id':i,'kind':kind,'entity_id':entity,'description':missing,'required_action':action,'source_ids':sources,'status':'unresolved'})
def addroute(r):
 r.setdefault('accessibility','unknown');r.setdefault('verification_date',DATE);r.setdefault('boarding_instructions','Boarding location and street side require operator confirmation; no inferred stops.');r.setdefault('calendar_note','Applicable weekdays, weekends and exceptions unknown.');r.setdefault('fare_note','unknown');r.setdefault('travel_time_note','unknown');r.setdefault('geometry_class','unknown');B['routes'].append(r);routes[r['id']]=r

def load(n):return json.loads((D/(n+'.geojson')).read_text())['features']
# Government GIS versions: preserve original attributes and request explicit WGS84.
for n,title,year in [('rutas_masivo26','Mexicali urban bus route roster and vectors',2026),('rutas_taxi26','Mexicali shared-taxi route roster and vectors',2026),('rutas_suburbanas26','Mexicali agricultural-valley route roster and vectors',2026),('mxli_rutas_suburbanas','Mexicali suburban routes retained by geovisor as 2025',2025),('rutas_trans_pub_urb_oct25','Mexicali urban route roster October 2025',2025),('mxli_rutas_taxi','Mexicali taxi routes retained as 2025',2025),('ruta_tsu_vallemxl22','Mexicali valley route roster retained as 2022',2022),('transporte_25','Mexicali transport facilities, 2025 update',2025)]:
 source('mg_src_'+n,WFS.format(n),title,str(year)+'-01-01',n+'.geojson',notes='Publication year is the layer label; January 1 is NOT a verified effective date. Original CRS EPSG:32611 for 2026 routes; WFS transformed to EPSG:4326. Availability is not proof of operation. For year-only publication, see publication_year.')
 B['sources'][-1]['publication_date']=None;B['sources'][-1]['publication_year']=year
# Latest route versions, plus non-duplicate older discoveries.
name_to_id={}
current_layers=[('rutas_masivo26','urban_bus'),('rutas_taxi26','shared_taxi'),('rutas_suburbanas26','rural_bus')]
def add_mxl(f,layer,mode,older=False):
 p=f['properties'];name=p.get('Route_name') or p.get('Name');sid='mg_src_'+layer
 if not name:
  B['exclusions'].append({'id':'mg_ex_empty','source_id':sid,'source_feature_id':f.get('id'),'reason':'Blank unnamed placeholder feature; not counted as a service.'});return
 rid='mg_route_'+f['id'].replace('.','_');oid=op(p.get('Route_comp') or p.get('Route_Comp') or p.get('Agrup') or 'Operator unresolved')
 status=p.get('Route_stat',''); inactive=status=='Inactiva'
 service='historically_documented' if older else ('source_inactive' if inactive else ('source_operating' if status=='Operando' else 'published_roster_operational_status_unverified'))
 violet='Violeta' in name
 r={'id':rid,'name':name,'operator_id':oid,'mode':'eligibility_bus' if violet else mode,'municipalities':['Mexicali'],'jurisdictions':['Baja California, MX'],'origin':None,'destination':None,'aliases':[p.get('Route_alia') or p.get('Name_alias')],'source_ids':[sid],'source_feature_ids':[f['id']],'service_status':service,'source_status':status,'geometry_class':'source_vector','eligibility':'Women and children; verify program age/registration terms with current official program' if violet else 'unrestricted_public','notes':'Official published route geometry. Direction is not encoded; no reverse route has been invented. '+('Older layer retained because route is absent by name from 2026; absence does not prove closure.' if older else 'Concession/roster listing is not independent evidence of operation.'),'original_attributes':p,'route_length_km':p.get('Route_Long') or p.get('Route_Leng')}
 if mode=='shared_taxi':r['livery']=p.get('Name_alias')
 if violet:r['secondary_memberships']=['Mexicali bus roster','eligibility-based public services']
 time=p.get('Route_time') or p.get('Route_Time');alt=p.get('Route_ti_1')
 if time or alt:r['schedule_note']='Official GIS text: '+str(time)+('; second operating-window field: '+str(alt) if alt else '')+'. Days, direction and effective date are unspecified.'
 if inactive:r['schedule_note']='Source status Inactiva; any surviving time or fleet values are not active timetables.'
 addroute(r);name_to_id[name]=rid
 if f['geometry']:
  B['patterns'].append({'id':rid+'_published','route_id':rid,'direction':'unknown_source_orientation','geometry':f['geometry'],'geometry_class':'source_vector','source_ids':[sid],'notes':'Coordinates returned by official WFS in WGS84. Full source line retained without simplification. This is a roster trace without a direction-specific stop inventory.','source_feature_id':f['id']})
 if time and not inactive:
  # Do not promote generic planning metadata to a guaranteed operational timetable.
  B['schedules'].append({'id':rid+'_window','route_id':rid,'pattern_id':rid+'_published','evidence_type':'reported','source_ids':[sid],'service_days':None,'first_departure':None,'last_departure':None,'headway_min_minutes':None,'headway_max_minutes':None,'published_text':str(time),'alternative_text':alt,'notes':'GIS metadata only, not a direction-specific daily timetable. Generic 05:00–21:00 field and 05:00–23:00 concession field conflict on urban services. Rural 05:00–09:00 source text may be erroneous; not normalized to 21:00.'})
 freq=p.get('Route_Frec')
 if freq and not inactive:
  B['schedules'].append({'id':rid+'_frequency','route_id':rid,'pattern_id':rid+'_published','evidence_type':'reported','source_ids':[sid],'published_text':freq,'service_days':None,'first_departure':None,'last_departure':None,'headway_min_minutes':None,'headway_max_minutes':None,'notes':'Rounded source GIS frequency, current operational applicability unverified. Parallel Route_Freq/Route_spee values are model-like calculations and are not transit travel time measurements.'})
 if time and alt and time!=alt:
  gap(rid+'_time_conflict','conflict',rid,'Source Route_time='+time+' versus Route_ti_1='+alt,'Obtain endpoint-specific operating timetable and weekdays from IMOS/operator.',[sid])
 if older:gap(rid+'_currentness','currentness',rid,'Named route in older official GIS absent by name from latest layer.','Confirm whether renamed, merged, suspended or still operating; do not infer closure.',[sid,'mg_src_rutas_masivo26' if mode=='urban_bus' else 'mg_src_rutas_suburbanas26'])
 B['field_evidence'].append({'id':rid+'_evidence','entity_type':'route','entity_id':rid,'fields':['name','operator_id','geometry','source_status','aliases','schedule_note'],'source_ids':[sid],'locator':f['id'],'evidence_type':'published_roster','interpretation':'Published government GIS facts; present operation and direction-specific stopping not independently verified.'})
for lay,mode in current_layers:
 for f in load(lay):add_mxl(f,lay,mode)
# 2025 has 2 additional valley routes and 3 ordinary bus names absent in 2026.
for lay,mode in [('mxli_rutas_suburbanas','rural_bus'),('rutas_trans_pub_urb_oct25','urban_bus')]:
 for f in load(lay):
  name=f['properties'].get('Name') or f['properties'].get('Route_name')
  if name in name_to_id:
   B['reconciliation'].append({'source_id':'mg_src_'+lay,'source_feature_id':f['id'],'canonical_route_id':name_to_id[name],'disposition':'same_named_route_newer_version_used'})
  elif name and name.startswith(('Ruta 123','Ruta 122')):
   B['reconciliation'].append({'source_id':'mg_src_'+lay,'source_feature_id':f['id'],'name':name,'disposition':'COMUNDER_identity_for_parent_deduplication'})
   gap('mg_gap_'+f['id'].replace('.','_'),'duplicate_identity',None,name+' appears in general GIS but belongs to COMUNDER eligibility service.','Reconcile with COMUNDER operator route roster, retain geometry if legal and useful.',['mg_src_'+lay])
  else:add_mxl(f,lay,mode,older=True)
# 2022 named route variants retained separately where not trivially reconciled.
for f in load('ruta_tsu_vallemxl22'):
 n=f['properties']['Name']
 if n in ['RUTA ALGODONES','RUTA DURANGO - KM 57']:
  B['reconciliation'].append({'source_id':'mg_src_ruta_tsu_vallemxl22','source_feature_id':f['id'],'name':n,'disposition':'possible_earlier_corridor_version_of_2025_2026; not_counted_as_additional_route'})
 else:add_mxl(f,'ruta_tsu_vallemxl22','rural_bus',older=True)
# 2025 terminal location points. Freight, parking and depots are excluded.
terminal_types=['TERMINAL CENTRAL DE PASAJEROS (CENTRAL DE AUTOBUSES DE PASAJEROS)','TERMINALES LOCALES DE AUTOBUSES','TERMINAL','PUERTO FRONTERIZO','AEROPUERTO']
for f in load('transporte_25'):
 p=f['properties'];nm=p['NOMBRE'];g=f.get('geometry');kind=p['TIPO'];sid='mg_src_transporte_25'
 if kind not in terminal_types:continue
 if 'PAQUETERIA' in nm:
  B['exclusions'].append({'id':'mg_ex_'+f['id'].replace('.','_'),'source_id':sid,'source_feature_id':f['id'],'name':nm,'reason':'Parcel/cargo listing; passenger boarding not established.'});continue
 if 'TURISTICA SAN CARLOS' in nm or 'SAN CARLOS TOURS' in nm:
  gap('mg_gap_'+f['id'].replace('.','_'),'eligibility',None,'Tour/charter terminal '+nm+' listed in infrastructure GIS; public seat sales unresolved.','Verify point-to-point public availability versus private employee/tour contract before network inclusion.',[sid]);continue
 if not g or g['type']!='Point':continue
 lon,lat=g['coordinates'][:2];st_id='mg_stop_'+f['id'].replace('.','_')
 row={'id':st_id,'name':nm,'lon':lon,'lat':lat,'location_precision':'published_gis_point','stop_type':'airport' if kind=='AEROPUERTO' else 'border_facility' if kind=='PUERTO FRONTERIZO' else 'terminal','municipalities':['Mexicali'],'timezone':'America/Tijuana','address':p['DOMICILIO'],'locality':p['LOC'],'source_ids':[sid],'source_feature_id':f['id'],'accessibility':'unknown','service_status':'published_facility_operating_status_unverified','notes':'2025 infrastructure location; does not establish current public service, exact entrance, bay, pedestrian path or terminal opening hours.','original_attributes':p}
 B['stops'].append(row);stops[st_id]=row
 # Associate only explicit taxi route numbers; no proximity-based stop merges.
 m=re.match(r'RUTA (\d+):',nm)
 if m:
  for r in B['routes']:
   if r['mode']=='shared_taxi' and re.match(r'Ruta '+m.group(1)+r'\b',r['name']):
    r.setdefault('stop_ids',[]).append(st_id)
    B['pattern_stops'].append({'id':r['id']+'_facility_'+st_id,'pattern_id':r['id']+'_published','stop_id':st_id,'sequence':None,'source_ids':[sid],'notes':'Explicit named route terminal association; order and boarding side unknown.'})
# Ensenada independent catalog: factual names/schedules/fares/stops; proprietary path arrays excluded.
for p in sorted(D.glob('rutea_*.html')):
 if p.name=='rutea_sauzal.html':continue
 slugname=p.stem[6:];s=p.read_text();soup=BeautifulSoup(s,'html.parser');title=soup.h1.get_text();chip=soup.find(class_=re.compile('operatorChip'));oname=chip.get_text() if chip else 'Operator unresolved';props={}
 for arr in re.findall(r'self\.__next_f\.push\((.*?)\)</script>',s):
  try:a=json.loads(arr)
  except:continue
  if len(a)<2 or not isinstance(a[1],str):continue
  t=a[1]
  for match in re.finditer(r'\{"routeId"|\{"path"',t):
   try:o,j=json.JSONDecoder().raw_decode(t[match.start():]);props.update(o)
   except:pass
 if not props:continue
 sid='mg_src_rutea_'+slugname.replace('-','_');source(sid,'https://ruteamx.app/rutas/'+slugname,'RuteaMX '+title,None,p.name,rights='Rutea MX all rights reserved. Only attributed passenger facts and mapped point facts extracted. Proprietary full route paths withheld pending reuse permission.',notes='Undated independent catalog. Page fallback data extracted; current operation and day applicability unverified. No official agency-feed status asserted.')
 rid='mg_route_ens_'+slugname.replace('-','_');pid=rid+'_catalog';fb=props.get('fallback',{});violet=slugname=='ruta-violeta'
 r={'id':rid,'name':title,'operator_id':op(oname),'mode':'eligibility_bus' if violet else 'urban_bus','municipalities':['Ensenada'],'jurisdictions':['Baja California, MX'],'origin':None,'destination':None,'source_ids':[sid],'source_feature_ids':[props.get('routeId')],'service_status':'published_catalog_operational_status_unverified','geometry_class':'unknown','geometry_restriction':'Proprietary source path excluded pending reuse permission; public mapped stops retained as attributed point facts.','eligibility':'Women and children; confirm official program rules' if violet else 'unrestricted_public','notes':'Independent route catalog; source day types, effective date, trip duration, stop accessibility and direction split absent.','boarding_instructions':'Mapped numbered points are catalog stop locations, with exact entrance/side and signs unverified. The source generally labels them by sequence rather than a street name.','color':props.get('color')}
 addroute(r)
 B['patterns'].append({'id':pid,'route_id':rid,'direction':'source_combined_circuit_or_direction_unknown','geometry':None,'geometry_class':'unknown','source_ids':[sid],'notes':'Source map path withheld pending reuse permission. Ordered catalog stops retained; not split into invented inbound/outbound patterns.'})
 def tm(x):return '%02d:%02d'%(x['hour'],x['minute']) if x else None
 first,last=tm(fb.get('firstDeparture')),tm(fb.get('lastDeparture'));freq=fb.get('frequencyMinutes');initial=fb.get('initialFrequencyMinutes')
 if first or last or freq:
  B['schedules'].append({'id':rid+'_catalog_frequency','route_id':rid,'pattern_id':pid,'evidence_type':'reported','source_ids':[sid],'first_departure':first,'last_departure':last,'headway_min_minutes':initial if initial else freq,'headway_max_minutes':freq,'service_days':None,'published_text':str(fb),'notes':'Undated independent catalog with no direction, service-day or effective-date condition. Initial frequency value (if present) has no specified time-band boundary. Not a guaranteed November 2026 timetable.'})
  r['schedule_note']='Independent undated catalog: '+str(first)+'–'+str(last)+'; '+str(initial)+'/'+str(freq)+' minute frequencies. Days and directions unverified.'
 fare=fb.get('fare',{})
 for label,key in [('adult','general'),('student','preferente')]:
  if fare.get(key) is not None:
   B['fares'].append({'id':rid+'_fare_'+label,'route_id':rid,'amount':fare[key],'currency':'MXN','category':label,'evidence_type':'reported','source_ids':[sid],'effective_date':None,'payment_methods':None,'notes':'Undated catalog fare, not a dated current operator quotation. Preferred category displayed as student in page; eligibility credential rules unknown.'})
 r['fare_note']='Independent undated catalog: adult MXN '+str(fare.get('general'))+', student MXN '+str(fare.get('preferente'))+'. Confirm validity/payment/eligibility.'
 for j,point in enumerate(props.get('stops',[]),1):
  lon,lat=point['lng'],point['lat'];hid=hashlib.sha1(('%0.6f,%0.6f'%(lon,lat)).encode()).hexdigest()[:12];st_id='mg_ens_point_'+hid
  if st_id not in stops:
   st={'id':st_id,'name':title+' — punto '+str(point.get('label') or j),'lon':lon,'lat':lat,'location_precision':'independent_catalog_point_unverified','stop_type':'terminal' if point.get('isTerminal') else 'mapped_boarding_point','municipalities':['Ensenada'],'timezone':'America/Tijuana','source_ids':[sid],'accessibility':'unknown','notes':'Numbered source map point; actual name, side, entrance and signage unknown. Coincident coordinates merged exactly, no distance-based opposite-side merge.'};B['stops'].append(st);stops[st_id]=st
  else:
   stops[st_id]['source_ids'].append(sid)
  B['pattern_stops'].append({'id':pid+'_stop_'+str(j),'pattern_id':pid,'stop_id':st_id,'sequence':j,'source_stop_label':point['label'],'is_timepoint':False,'source_ids':[sid],'notes':'Source map order only; no timing or independently verified boarding-side claim.'})
  r.setdefault('stop_ids',[]).append(st_id)
 gap(rid+'_license','rights',rid,'Published route path lacks explicit reusable license; detailed geometry withheld.','Seek permission or acquire official/ODbL equivalent geometry.',[sid])
 gap(rid+'_calendar','service_calendar',rid,'Undated catalog lacks service-day and direction-specific calendar.','Confirm both endpoint departures for weekdays/Saturday/Sunday and holidays with operating company.',[sid])
# Official 2024 Ensenada plan: additional corridor facts, no invented geometry.
sid='mg_src_ensenada_pdu';source(sid,'https://copladem.ensenada.gob.mx/planesyprogramas/docs/20240726_PDUCPE_2024-2036_Publicado_POE.pdf','Ensenada PDUCPE 2024–2036, printed p40/PDF p49', '2024-07-26','ensenada_pdu.pdf',notes='Section Transporte público urbano de ruta fija. Listed operational geography is 2024 evidence, not 2026 certification.')
for oname,dests in [('Brisa',['El Sauzal','La Misión','Santa Anita','Ojos Negros','Maneadero','El Zorrillo']),('Vigía',['Ejido El Porvenir vía Francisco Zarco','Maneadero','El Zorrillo']),('Amarillos y Blancos',['El Sauzal'])]:
 for dest in dests:
  # Sauzal Vigia is already represented by catalog; plan Brisa SanMiguel is distinct destination.
  rid='mg_route_ens_pdu_'+slug(oname+'_'+dest)
  addroute({'id':rid,'name':'Ensenada — '+dest,'operator_id':op(oname),'mode':'rural_bus','municipalities':['Ensenada'],'jurisdictions':['Baja California, MX'],'origin':'Ensenada','destination':dest,'source_ids':[sid],'service_status':'historically_documented','geometry_class':'unknown','eligibility':'unrestricted_public','notes':'2024 official plan corridor description; relation to catalog patterns and November 2026 operation unverified. Santa Anita jurisdiction must be geolocated; source locality name retained.'})
  gap(rid+'_gap','route_details',rid,'Current operation, terminal, both directions, geometry, calendar, times, fare and route identity versus other patterns unresolved.','Obtain current operator corridor roster and terminal-level departures.',[sid])
# State map evidence and San Felipe conflicting currentness.
state='mg_src_state_mobility';source(state,'https://www.bajacalifornia.gob.mx/Documentos/coplade/planeacion/programas/Programa%20Sectorial%20de%20Movilidad%20Sustentable.pdf','Programa Sectorial de Movilidad y Transporte Sustentable 2023–2027',None,'state_mobility.pdf',notes='PDF p55/printed53: San Quintín 497.72km coverage map. PDF p56/printed54: San Felipe 22.02km map. Coverage-distance totals are not route counts; map has no operator-route roster. No 2026 operation inference.')
news='mg_src_sanfelipe_2024';source(news,'https://www.elimparcial.com/mxl/mexicali/2024/06/06/analizan-creacion-de-rutas-de-transporte-publico-en-san-felipe/','San Felipe local bus proposed; taxis and Mexicali coaches reported', '2024-06-06',rights='El Imparcial rights reserved; concise attributed factual summary only.',notes='Report says local urban bus not yet implemented in June 2024, in tension with state planning map. Neither source certifies current November2026 status.')
gap('mg_gap_sanfelipe_urban','conflict',None,'State sector plan shows 22.02km mass-transit coverage; June2024 reporting says only taxis and private Mexicali coaches, local bus proposed.','Resolve whether state map represents proposed/inactive service; obtain IMOS SanFelipe current roster, inauguration and timetable.',[state,news])
gap('mg_gap_sanquintin_roster','inventory',None,'State PDF maps San Quintín routes but does not supply route/operator identities, direction stops, or schedules.','Acquire current IMOS SanQuintín digitized traces and roster; separately verify Camalú, VicenteGuerrero, LázaroCárdenas, ElRosario and small-community services.',[state])
gap('mg_gap_sanfelipe_rural','inventory',None,'Rural east-coast routes south of SanFelipe, Puertecitos/Gonzaga/Chapala unverified. No absence claim.','Search current operator bookings, community boards and official concessions; distinguish public seats from private transfers.',[state])
# Date-conflicted event is a lead/exclusion, never ordinary nightly service.
source('mg_src_ens_grito','https://www.ensenada.gob.mx/?p=31369','Ensenada Grito transport notice: 13 event routes',None,'ensenada_grito.html',notes='Public search index and public HTTP page read. Body date conflicts with event September15–16; event is not recurring night service. MXN50 and22:00–01:00 apply to described event only.')
B['exclusions'].append({'id':'mg_ex_grito_normal_service','source_id':'mg_src_ens_grito','reason':'September15–16 event service outside research November1–28 window; date inconsistencies prevent assigning a verified year. Does not establish ordinary night timetable. Route names retained as leads in gaps.'})
gap('mg_gap_ens_event_routes','inventory',None,'Event-only route leads: AmarilloBlanco Villas6-7, Villas4-TodosSantos, Villas1-2-3, Escorpión, VillasdelRoble; RojoBlanco Encinos, Presa8; Brisa/Maneadero/CañónBuenaVista; Vigía/Maneadero/CañónBuenaVista.','Reconcile against ordinary route roster; do not add event variants to normal 2026 service counts.',['mg_src_ens_grito'])
# Coverage audit against actual located rosters, not statewide completeness percentages.
for municipality in ['Mexicali','Ensenada','San Quintín','San Felipe']:
 rr=[r for r in B['routes'] if municipality in r['municipalities']]
 for mode in ['urban_bus','shared_taxi','rural_bus','eligibility_bus']:
  rows=[r for r in rr if r['mode']==mode]
  B['coverage'].append({'municipality':municipality,'mode':mode,'inventory_source_ids':sorted({s for r in rows for s in r['source_ids']}) or [state],'checked_at':DATE,'known_records':len(rows),'mapped_route_shapes':sum(r['geometry_class']=='source_vector' for r in rows),'with_catalog_stops':sum(bool(r.get('stop_ids')) for r in rows),'denominator_known':False,'status':'found' if rows else 'unresolved','notes':'Second pass checked older GIS versions, current geovisor layer metadata, Ensenada official2024 plan and2026 event-change leads. Counts refer to assembled records including historical; no exhaustive current-service denominator.'})
# CSW publication dates are real metadata dates, distinct from retrieval and service validity.
meta_file=D/'metadata_summary.json'
if meta_file.exists():
 for md in json.loads(meta_file.read_text()):
  src=next((x for x in B['sources'] if x['id']=='mg_src_'+md['layer']),None)
  if src:
   vals=md.get('publication_date_and_type',[])
   if vals:src['publication_date']=vals[0].split('T')[0]
   src['metadata_url']=md['url'];src['rights']='; '.join(md.get('rights',[])) or src['rights']
   src['notes']+=' CSW publication date is data publication, not verified service effective date.'
# Current fare report applies to urban bus category, never taxis/rural or free Violeta.
fare_src='mg_src_mxl_fares_oct2026'
source(fare_src,'https://canal66.tv/el-imos-sanciona-a-33-transportistas-por-no-encender-el-aire-acondicionado-en-mexicali/','Canal66 reports IMOS Mexicali post-summer fares','2026-10-14',rights='Canal66 rights reserved; attributed fare facts only.',notes='Report quotes local IMOS delegate. Summer period ends October15; cash20, card15.50, student/senior card7.75 reported. Not observed fares or route-specific reader availability.')
for r in B['routes']:
 if r['municipalities']==['Mexicali'] and r['mode']=='urban_bus' and r['service_status']!='historically_documented':
  r['fare_note']='Reported post-summer urban fare: MXN20 cash;15.50 transport card;7.75 student/senior card. Route-specific card acceptance and proof rules require confirmation.'
  r['source_ids'].append(fare_src)
  for label,amount,pay in [('adult_cash',20,'cash'),('adult_card',15.5,'transport_card'),('student_or_senior_card',7.75,'transport_card')]:
   B['fares'].append({'id':r['id']+'_fare_'+label,'route_id':r['id'],'amount':amount,'currency':'MXN','category':label,'payment_methods':[pay],'evidence_type':'reported','source_ids':[fare_src],'effective_date':'2026-10-16','notes':'General urban fare report; route-specific acceptance not independently verified. Summer recurrence next year is not assumed.'})
source('mg_src_mxl_fares_oct16','https://saidbetanzos.com/2026/10/16/imos-inspecciono-unidades-y-aplico-sanciones-durante-la-temporada-de-calor/','IMOS post-summer Mexicali tariff report','2026-10-16',rights='Publisher rights retained; attributed numeric fare facts only.',notes='Explicit October16 onset of20cash;15.50adultcard;7.75student/senior/disabilitycard. May repeat same IMOS release as Canal66, not independent field confirmation.')
for fare in B['fares']:
 if fare_src in fare['source_ids']:fare['source_ids'].append('mg_src_mxl_fares_oct16')
source('mg_src_sanquintin_mia2022','https://dsiappsdev.semarnat.gob.mx/inai/F69/2023/122/3T/02BC2022PD029MIA.pdf','SanQuintín aquaculture public environmental-impact assessment; printedp33/PDFp34',None,'sanquintin_mia2022.pdf',notes='Assessment2022 file posted in2023 folder. Section Transporte urbano names2fixed-route public bus companies alongMex1; not transport authority route roster nor2026 operation certification.')

# Additional primary and historical rural discovery; operator existence does not establish precise routes.
source('mg_src_sanquintin_pmdu','https://www.bajacalifornia.gob.mx/Documentos/coplade/consulta-publica/Plan%20Municipal%20de%20Desarrollo%20Urbano%20de%20San%20Quint%C3%ADn%20%28PMDUSQ%29%20versi%C3%B3n%20Consulta%20P%C3%BAblica.pdf','SanQuintín PMDU public-consultation draft',None,'sanquintin_pmdu_draft.pdf',notes='PDFp327/printed314. Draft proposes SanQuintín–BahíadelosÁngeles–JesúsMaría suburban service and Camalú–LázaroCárdenas trunk. Proposals do not prove operating services.')
source('mg_src_ensenada_draft2022','https://copladem.ensenada.gob.mx/consultas/pmdu-pducpe/pducp-e-docs/PROYECTO_PDUCPE_VERSION_ABREVIADA_230318.pdf','Ensenada draft PDU December2022 transport section','2022-12-01',notes='Date precision month; day01 placeholder for metadata only. Claims no regional/urban-suburban coverage at eastern HéroesdelaIndependencia, ValledelaTrinidad, Puertecitos; outdated and not proof of2026 absence. Transpeninsular intermediate destinations include ElRosario/PuntaPrieta.')
B['sources'][-1]['publication_date']=None;B['sources'][-1]['publication_month']='2022-12'
source('mg_src_sanquintin_nunez2014','https://zetatijuana.com/2014/08/transportistas-someten-al-cabildo/','ZETA SanQuintín concession dispute','2014-08-04',rights='ZETA rights reserved; concise attributed historical facts only.',notes='TransportesNúñez operating suspension and3proposed routes reported in2014; no contemporary operation inference.')
for name in ['Transportes Inter Ejidales del Valle de San Quintín S.A. de C.V.','Transportes de Pasajeros San Quintín S.A.','Transportes Núñez de San Quintín S.A. de C.V.']:
 oid=op(name);gap('mg_gap_operator_'+slug(name),'operator_inventory',oid,'Historically documented SanQuintín operator; current route roster, public seat availability, status, terminal, both directions and timetable unresolved.','Acquire current IMOS/operator route identities; distinguish agricultural/school contract service from public seats.',['mg_src_sanquintin_nunez2014','mg_src_sanquintin_mia2022'])
gap('mg_gap_nunez_routes','historical_proposed_routes',None,'2014 requested patterns: Camalú–Colonet–Camalú; Camalú–VicenteGuerrero–Camalú; VicenteGuerrero–LázaroCárdenas–VicenteGuerrero.','Confirm concession outcome/renaming and current operation before mapping active routes.',['mg_src_sanquintin_nunez2014'])
localities=[('Camalú','San Quintín','mg_src_sanquintin_pmdu'),('Vicente Guerrero','San Quintín','mg_src_sanquintin_nunez2014'),('San Quintín / Lázaro Cárdenas','San Quintín','mg_src_sanquintin_pmdu'),('El Rosario','San Quintín','mg_src_ensenada_draft2022'),('Cataviña','San Quintín','mg_src_state_mobility'),('Punta Prieta','San Quintín','mg_src_ensenada_draft2022'),('Bahía de los Ángeles','San Quintín','mg_src_sanquintin_pmdu'),('Jesús María / Villa Jesús María','San Quintín','mg_src_sanquintin_pmdu'),('Ojos Negros','Ensenada','mg_src_ensenada_pdu'),('Valle de la Trinidad','Ensenada','mg_src_ensenada_draft2022'),('San Felipe','San Felipe','mg_src_sanfelipe_2024'),('Puertecitos','San Felipe','mg_src_ensenada_draft2022'),('Bahía San Luis Gonzaga','San Felipe','mg_src_state_mobility'),('Chapala / southern highway5 junction','San Felipe','mg_src_state_mobility')]
B['discovery_log']=[]
for locality,municipality,sid in localities:
 q='"'+locality.split(' / ')[0]+'" "Baja California" transporte público rutas horarios'
 B['discovery_log'].append({'id':'mg_discovery_'+slug(locality),'locality':locality,'municipality':municipality,'query':q,'checked_at':DATE,'pass':2,'source_ids':[sid],'status':'unresolved_local_route_roster','notes':'Direct public research and planning-source crosscheck; generic place-name matches in Mexicali/BCS/other states rejected. Intercity coach findings must be reconciled separately.'})
 gap('mg_gap_locality_'+slug(locality),'locality_coverage',None,locality+' ('+municipality+'): ordinary local/rural public-service denominator, endpoint boarding and current calendars remain unresolved.','Run exact-locality query '+q+'; acquire IMOS/operating-company records and separate coach through-stops from local networks.',[sid])
# Source geometry contains long coarse segments: preserve without falsely claiming detailed precision.
for pat in B['patterns']:
 if pat.get('geometry'):
  pat['geometry_confidence']='Official roster trace; positional precision and direction-specific lanes unverified. Coarse rural segments retained as published.'

source('mg_src_osm_ensenada','https://overpass-api.de/api/interpreter','OpenStreetMap Ensenada-region bus/share_taxi/minibus relation query',None,'osm_ensenada.json',rights='© OpenStreetMap contributors; ODbL1.0. No geometries returned or distributed.',notes='Query [out:json];relation[route~bus|share_taxi|minibus](31.55,-116.95,32.25,-116.20);out geom; returned0elements. This establishes only no matching OSMrelations in query, never no public transport.')
gap('mg_gap_ens_osm','geometry_inventory',None,'No matching bus/share_taxi/minibus route relations in Ensenada bbox returned byOverpass. ProprietaryRuteaMXpaths still withheld.','Seek official route traces or licensed operator release; do not substitute road shortest paths for proven service.', ['mg_src_osm_ensenada'])

B['metadata']={'cutoff':DATE,'window_start':DATE,'window_end':'2026-11-28','seasonal_review_end':'2027-11-01','scope':'Mexicali GIS; Ensenada/SanQuintín/SanFelipe local discovery','claim':'Partial evidence-backed inventory; current complete statewide network not established.','raw_cache_distribution':'Do not distribute raw PDFs, HTML, RuteaMX paths, .venv or unrestricted filesystem research cache. Include factual bundle and reproducible scripts/source URLs/attribution.'}
(D/'bundle.json').write_text(json.dumps(B,ensure_ascii=False,indent=2))
print(json.dumps({k:len(v) for k,v in B.items() if isinstance(v,list)},indent=2))
