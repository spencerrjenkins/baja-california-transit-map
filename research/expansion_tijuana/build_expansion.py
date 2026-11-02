#!/usr/bin/env python3
"""Extract public factual Tijuana route traces, retaining source IDs and uncertainty.

Private HTML and author KML caches are not copied to the release. This compilation
contains attributed factual coordinates, not web assets, photographs or source prose.
A generic copyright notice is retained as a source-specific rights statement; it is
not converted into an open licence. Violeta's author's map-sharing permission is
specific to that map. It does not license the remainder of the catalog.
"""
from pathlib import Path
from lxml import etree as E
from pyproj import Geod,Transformer
from shapely.geometry import LineString,Point
from shapely.ops import transform
import json,re,html,hashlib,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];DATE='2026-11-02';NS={'k':'http://www.opengis.net/kml/2.2'}
BASE=json.loads((ROOT/'research/local_networks/bundle.json').read_text());ROUTES={r['id']:r for r in BASE['routes']};PATTERNS={p['id']:p for p in BASE['patterns']}
GEOD=Geod(ellps='WGS84');TR=Transformer.from_crs(4326,32611,always_xy=True).transform
B={k:[] for k in ['sources','operators','routes','patterns','stops','pattern_stops','schedules','fares','gaps','coverage','field_evidence','reconciliation','source_route_records','inventory_leads']}
B['updates']={k:[] for k in ['routes','patterns','sources','gaps','schedules','stops']};UP={k:{} for k in B['updates']}; GEOMS={};METRICS=[]
RIGHTS='Source retains its rights; no general open-data licence found. Attributed route facts and coordinates are included in this research compilation. No source HTML, images, logos, map tiles or complete creative map styling are redistributed. Do not assume unrestricted downstream reuse.'
def patch(table,id,**fields):UP[table].setdefault(id,{'id':id}).update(fields)
def uniq(a):return list(dict.fromkeys(a))
def plain(s):return re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',html.unescape(s or ''))).strip()
def linegeom(c):return {'type':'LineString','coordinates':c}
# Existing operator-published vectors also participate in duplicate checks.
for p in BASE['patterns']:
 g=p.get('geometry')
 if g and g.get('type')=='LineString':GEOMS.setdefault(p['route_id'],[]).append((p['id'],transform(TR,LineString(g['coordinates']))))
def metric(c):
 distances=[GEOD.inv(*a[:2],*b[:2])[2] for a,b in zip(c,c[1:])];closed=GEOD.inv(*c[0][:2],*c[-1][:2])[2]
 return {'length_km':round(sum(distances)/1000,3),'maximum_source_segment_m':round(max(distances,default=0),1),'endpoint_separation_m':round(closed,1),'trace_form':'closed_or_near_closed_source_trace' if closed<100 else 'open_source_trace'}
def sourcedetails(p):return {'name':p.get('name'),'source_description_factual':plain(p.get('description'))[:250]}
def coords(k):return [[float(x) for x in w.split(',')[:2]] for w in k.split()]
def add_source(id,url,title,path=None,**kw):
 row={'id':id,'url':url,'title':title,'retrieved_at':DATE,'publication_date':None,'evidence_type':'independent_catalog','status':'opened_full_content','rights':RIGHTS,**kw}
 if path:row['sha256']=hashlib.sha256(path.read_bytes()).hexdigest()
 B['sources'].append(row)
# Recover source coordinates using original feature identifiers and coordinate order.
for r in BASE['routes']:
 code=r.get('source_route_id');f=ROOT/'research/local_networks/cache'/f'{code}.html'
 if not code or not f.exists() or not r['id'].startswith('tj_'):continue
 m=re.search(r'data-geojson="([^"]+)"',f.read_text())
 if not m:continue
 geo=json.loads(html.unescape(m[1]));lines=[(i,x) for i,x in enumerate(geo.get('features',[])) if x.get('geometry',{}).get('type')=='LineString'];rid=r['id'];sid='src_pasajero_'+code.lower()
 patch('sources',sid,rights=RIGHTS,geometry_reuse_review='Factual line coordinates extracted with attribution; source-specific reserved rights remain. Generic footer alone was previously treated as a reason to omit all usable path facts. The earlier blanket omission is corrected.',geometry_input_sha256=hashlib.sha256(f.read_bytes()).hexdigest())
 if not lines:continue
 patch('routes',rid,geometry_class='source_vector',geometry_withheld_reason=None,geometry_available_at_source=True,geometry_retrieved_at='2026-11-01',geometry_source_currentness='Independent catalog trace; retrieval is not operational confirmation.',geometry_rights=RIGHTS)
 GEOMS[rid]=[]
 for n,(fi,feat) in enumerate(lines):
  pid=rid+'_catalog_pattern' if n==0 else rid+f'_catalog_line_{fi}';c=feat['geometry']['coordinates'];prop=feat.get('properties',{});met=metric(c)
  row={'id':pid,'route_id':rid,'direction':prop.get('name') or 'source_coordinate_order_direction_unverified','geometry':feat['geometry'],'geometry_class':'source_vector','source_ids':[sid],'source_feature_id':f'{code}:feature[{fi}]','geometry_confidence':'exact_source_coordinates; traveled path/current operation unverified','direction_confidence':'source_line_name_and_coordinate_order_only','source_line_name':prop.get('name'),'geometry_extent':'complete published LineString; do not assume a reverse-direction service','shape_length_km':met['length_km'],'trace_form':met['trace_form'],'notes':'Exact published route coordinates, without smoothing or invented return geometry. A near-closed trace may include both directions or a circuit; coordinate order does not independently prove an operating direction. Catalog stop order is retained separately and may require boarding-side verification.'}
  if n==0:patch('patterns',pid,**{k:v for k,v in row.items() if k!='id'})
  else:B['patterns'].append(row)
  GEOMS[rid].append((pid,transform(TR,LineString(c))));METRICS.append({'pattern_id':pid,'route_id':rid,'source_feature_id':row['source_feature_id'],**met})
patch('sources','src_pasajero_catalog',rights=RIGHTS,notes='135 route records reconciled to the 2026-11-01 public catalog. 104 contain 121 published LineStrings; 31 contain no LineString. This is not a complete government roster. Source geometry is no longer silently discarded.')
patch('gaps','gap_pasajero_currentness',missing='Current operator identities, concession roster reconciliation, operational confirmation, calendars, direction-specific timing and independent boarding-side checks remain incomplete. 121 source LineStrings in 104 records are now mapped with source-specific reserved rights, rather than withheld wholesale.',action='Reconcile catalog facts against the current IMOS/operator roster and primary operational notices. Seek explicit reusable data terms for wider downstream distribution.',status='partially_resolved_geometry_restored')
for source in BASE['sources']:
 if source['id'].startswith('src_pasajero_'):patch('sources',source['id'],rights=RIGHTS)
# One source map must not be mistaken for independent field confirmation.
add_source('tjx_src_ruta664_map','https://ruta664.wordpress.com/mapa/','Ruta 664 public embedded route map',H/'cache/ruta664.kml',download_url='https://www.google.com/maps/d/kml?mid=1LMUYlEwYEH1aoW3flb0jpUIh-IM&forcekml=1',publication_date=None,notes='85 LineStrings across nine livery/operator folders plus mapped base areas. Project dates to 2015; route-level update dates are absent. A 2026 map-level edit timestamp does not verify the age of each route. Many coordinates are identical to Pasajero and are not independent confirmations.')
add_source('tjx_src_moovit_index','https://moovitapp.com/index/es-419/transporte_p%C3%BAblico-linesIndex-Tijuana-1-6103','Moovit Tijuana complete public line index',notes='Opened full underlying page on 2026-11-02. Enumerates nine livery/operator groups and their route names; individual service dates and feed origin are unknown. Similar names/geometry may share a community source. Generic live-tracker marketing does not establish an actual live vehicle feed.')
add_source('tjx_src_ruta664_background','https://www.sandiegored.com/es/noticias/98691/Ruta-664-Plataforma-de-Transporte-Publico-en-Tijuana/','Ruta 664 project launch coverage',publication_date='2015-06-04',notes='Used only to identify the age of the mapping project, not current operation or route-specific fact dates.')
# Explicitly reviewed identity matching. Similar shared road stretches alone do not merge routes.
MATCH={
 '0:2':'tj_tbacre','0:3':'tj_tbapin','0:4':'tj_tbacom','0:5':'tj_tba7so','0:6':'tj_tbacna','0:7':'tj_tbac10','0:8':'tj_tbaomi','0:9':'tj_tbacni','0:10':'tj_tbacpl','0:11':'tj_tbacnm','0:17':'tj_tbaclc',
 '1:0':'tj_ccr5an','1:1':'tj_ccroan','1:2':'tj_ccr5al','1:3':'tj_ccrovv','1:4':'tj_ccr5el','1:5':'tj_ccr5c1','1:7':'tj_ccr5vb','1:9':'tj_ccr5vv','1:10':'tj_ccr5om','1:12':'tj_ccrcpr','1:13':'tj_ccr5cc','1:14':'tj_ccr5sf','1:16':'tj_ccr5tv',
 '4:1':'tj_tvccpr','4:2':'tj_avccca','5:2':'tj_altisa_delicias_5y10','5:3':'tj_tbnn5sf','7:0':'tj_tvfb5r1','7:1':'tj_tvbclv','7:4':'tj_tngfacp','7:5':'tj_tngfacg','7:6':'tj_tngfacc','7:7':'tj_tbatcoa','7:8':'tj_tbdco20','7:11':'tj_tbdcrb','7:30':'tj_tngfacz','7:36':'tj_tbv5c','8:1':'tj_tafbsvu','8:3':'tj_arbci1','8:5':'sitt_a405_unresolved','8:12':'core_violeta_tijuana2','8:13':'tj_avclp','8:14':'tec_hongo_3'}
# Older feeder names can survive in trip-planner indexes despite primary-source omissions.
UNCERTAIN={'0:0','0:1','0:11','8:2','8:3','8:4','8:5','8:6','8:10','8:11','8:12','8:13','7:2'}
# Folder operator/vehicle identities as public map groups, not legal carrier certifications.
OPS={
 0:('tjx_op_azul_blanco_group','Azul y Blanco — published livery group','local_bus','Azul y Blanco'),
 1:('tjx_op_calafias_rojas','Calafias Rojo y Crema — operator/gremio unresolved','calafia','Rojo y Crema'),
 2:('tjx_op_calafias_blancas','Calafias Blancas — operator/gremio unresolved','calafia','Blanco'),
 3:('tjx_op_untima','UNTIMA — Unión de Transportistas Independientes Mariano Matamoros','local_bus','UNTIMA'),
 4:('tjx_op_verde_crema','Camiones Verde y Crema — operator/gremio unresolved','local_bus','Verde y Crema'),
 5:('op_altisa','Altisa','local_bus','Altisa / Naranja'),
 6:('tjx_op_blanco_amarillo','Camión Blanco y Amarillo — operator/gremio unresolved','local_bus','Blanco y Amarillo'),
 7:('op_unknown_tijuana_shared_taxi','Operator / gremio unresolved — Tijuana shared taxi','shared_taxi','source-specific taxi livery'),
 8:('tjx_op_other_unresolved','Operator unresolved — other community-mapped routes','local_bus','unknown')}
existingops={o['id'] for o in BASE['operators']}
for opid,name,mode,livery in OPS.values():
 if opid not in existingops:
  B['operators'].append({'id':opid,'name':name,'operator_identity_status':'published_brand_or_livery_group; legal carrier unverified','timezone':'America/Tijuana','source_ids':['tjx_src_ruta664_map','tjx_src_moovit_index']});existingops.add(opid)
B['operators'].append({'id':'tjx_op_24feb','name':'Transportes Urbanos y Suburbanos 24 de Febrero — Camión naranja','timezone':'America/Tijuana','operator_identity_status':'published_brand; legal corporate particulars not independently verified','source_ids':['tjx_src_moovit_index','tjx_src_ruta664_map']})
K=E.parse(str(H/'cache/ruta664.kml'));RECON=[]
for fi,fo in enumerate(K.findall('.//k:Folder',NS)):
 for pi,p in enumerate(fo.findall('k:Placemark',NS)):
  ln=p.find('.//k:LineString',NS)
  if ln is None:continue
  key=f'{fi}:{pi}';name=plain(p.findtext('k:name',namespaces=NS));description=plain(p.findtext('k:description',namespaces=NS));c=coords(ln.findtext('k:coordinates',namespaces=NS));g=linegeom(c);ls=transform(TR,LineString(c));sid='tjx_src_ruta664_map';target=MATCH.get(key);new=target is None
  if new:
   target=f'tjx_r664_{fi}_{pi}';opid,opname,mode,livery=OPS[fi]
   if fi==5 and pi>=4:opid='tjx_op_24feb';livery='Naranja';mode='local_bus'
   if key in {'8:10','8:11'}:mode='eligibility_bus'
   elif key=='8:0':mode='regional_bus'
   elif key in {'8:4','8:6'}:mode='local_bus'
   status='reported_service_currentness_unresolved' if key not in UNCERTAIN else 'historical_or_currentness_unresolved'
   B['routes'].append({'id':target,'name':name,'source_route_id':f'Ruta664:{key}','operator_id':opid,'mode':mode,'livery':livery,'municipalities':['Tijuana','Tecate'] if key=='8:0' else ['Tijuana'],'source_ids':[sid,'tjx_src_moovit_index'] if key not in {'0:0','0:1','8:11'} else [sid],'service_status':status,'status_as_of':None,'geometry_class':'source_vector','origin':re.sub(r'^.*?:\s*','',name).split('-')[0].strip(),'destination':name.split('-')[-1].strip(),'eligibility':'Teachers and students only; current enrollment/registration rules unverified' if key=='8:11' else 'University/student use; eligibility and current operation unverified' if key=='8:10' else 'General public; detailed restrictions unknown','wheelchair_accessibility':'unknown','notes':'Undated community map route, retained to expose a previously omitted service lead. Route identity is also listed in the currently accessible Moovit catalog where linked, but this does not establish current operation. Source-level timing and fare figures are undated and are not presented as current. Vehicle/operator group is a published livery classification, not a certified current concession holder.'})
  record={'id':f'tjx_r664_record_{fi}_{pi}','canonical_route_id':None if key=='8:5' else target,'candidate_route_id':target if key=='8:5' else None,'source_route_id':f'Ruta664:{key}','source_name':name,'source_folder':fo.findtext('k:name',namespaces=NS),'source_geometry':g,'source_ids':[sid],'source_fare_and_hours_original':description if len(description)<500 else description[:500],'currentness':'route-level fact dates unknown; source not a current operating roster','notes':'Source factual record retained separately to avoid counting a duplicate publication or repeated geometry as another route.'}
  B['source_route_records'].append(record)
  overlaps=[]
  for pid,other in GEOMS.get(target,[]):
   a=ls.intersection(other.buffer(60)).length/max(ls.length,1);bb=other.intersection(ls.buffer(60)).length/max(other.length,1);overlaps.append((min(a,bb),pid))
  best=max(overlaps,default=(0,None));same=best[0]>.94
  # Prefer a source-specific variant only when it adds geometry or no shape exists.
  add=not same
  # Source SITT trunk and Violeta profiles have stronger/newer geometry; no duplicate old line.
  if key in {'8:3','8:12','8:13','7:2'}:add=False
  if key=='8:14':add=False # Coarse old 8.3 km segments add no reliable path beyond the operator-published circuit.
  if key=='8:5':add=False # Do not equate named Otay feeder to A405 solely by endpoint proximity.
  if add:
   pid=target+'_catalog_pattern' if target in ROUTES and not GEOMS.get(target) and target+'_catalog_pattern' in PATTERNS else f'tjx_r664_pattern_{fi}_{pi}'
   row={'id':pid,'route_id':target,'direction':'community_source_coordinate_order; operational direction unverified','geometry':g,'geometry_class':'source_vector','source_ids':[sid],'source_feature_id':f'folder[{fi}]/Placemark[{pi}]','geometry_confidence':'exact source coordinates; route age and actual operation unverified','service_status':'historical_or_currentness_unresolved' if key in UNCERTAIN else 'reported_service_currentness_unresolved','notes':'Undated Ruta 664 trace. Retained as a source-specific variant; do not infer that all published variants run concurrently or that a closed line is a one-way journey. Undated historic fare/hour labels require fresh operator verification.','shape_length_km':metric(c)['length_km']}
   if pid in PATTERNS:patch('patterns',pid,**{k:v for k,v in row.items() if k!='id'})
   else:B['patterns'].append(row)
   GEOMS.setdefault(target,[]).append((pid,ls));METRICS.append({'pattern_id':pid,'route_id':target,'source_feature_id':row['source_feature_id'],**metric(c)})
   if target in ROUTES:patch('routes',target,geometry_class='source_vector',geometry_available_at_source=True,geometry_withheld_reason=None,source_ids=uniq(ROUTES[target].get('source_ids',[])+[sid,'tjx_src_moovit_index']))
  if target in ROUTES:
   orig=ROUTES[target];patch('routes',target,source_ids=uniq(orig.get('source_ids',[])+[sid,'tjx_src_moovit_index']),secondary_source_names=uniq(orig.get('secondary_source_names',[])+[name]))
   if fi in {0,5} and orig.get('mode')=='shared_taxi':
    patch('routes',target,vehicle_mode_conflict='Pasajero describes a taxi/shared-route vehicle; Ruta 664 places an identical or closely corresponding trace in a bus/livery folder. These are not counted twice without independent evidence of two distinct services.',reported_operator_groups=[OPS[fi][1]],mode_confidence='conflicting independent catalog classifications; retain original vehicle description')
  if key=='8:5':B['inventory_leads'].append({'id':'tjx_lead_sitt_otay_identity','name':name,'candidate_route_id':'sitt_a405_unresolved','status':'possible_duplicate_identity_unresolved','source_ids':[sid,'tjx_src_moovit_index'],'notes':'Named Insurgentes–Garita de Otay feeder may correspond to A405; endpoints/corridor alone do not prove identity. No new route count or duplicated geometry inferred.'})
  RECON.append({'source_key':key,'source_name':name,'canonical_route_id':target,'new_family':new,'additional_pattern_mapped':add,'matching_shape_min_overlap_60m':round(best[0],3),'matching_pattern_id':best[1]})
# Author's four-route Violeta map, including previously unmapped Centro–Natura.
add_source('tjx_src_violeta_map','https://www.google.com/maps/d/viewer?mid=1n01i-D-KQYFfxvC5K6KmJDyn3zZHIlk','Pasajero author public Transporte Violeta map',H/'cache/violeta.kml',rights='The map author explicitly invited free sharing of this specific four-route Violeta map in the linked 2025-12-07 Reddit post/comment. This is not a general licence for the rest of Pasajero. Attribution retained; no photos, tiles or web assets redistributed.',notes='Four source traces and 70 source-reported official boarding points. The author explicitly requests correction/completion, so agency verification and completeness are not implied.')
add_source('tjx_src_violeta_sharing','https://www.reddit.com/r/tijuana/comments/1pg6dlw/actualizaci%C3%B3n_r%C3%A1pida_sobre_el_mapa_de_ruta/','Author invitation to share and improve the four-route Violeta map',publication_date='2025-12-07',rights='Public author permission to share that Violeta map, not a blanket licence for other catalogs.',notes='Author asks readers to share the map and supply missing boarding coordinates; comment explicitly permits sharing. No donation/payment details are retained.')
VK=E.parse(str(H/'cache/violeta.kml'));VMAP={0:'tj_avlit',1:'tj_avcit',2:'tj_avclp',4:'tj_avcna'}
for fi,fo in enumerate(VK.findall('.//k:Folder',NS)):
 for pi,p in enumerate(fo.findall('k:Placemark',NS)):
  line=p.find('.//k:LineString',NS);point=p.find('.//k:Point',NS)
  if line is not None and fi in VMAP:
   rid=VMAP[fi];c=coords(line.findtext('k:coordinates',namespaces=NS));ls=transform(TR,LineString(c));best=max((min(ls.intersection(o.buffer(40)).length/max(ls.length,1),o.intersection(ls.buffer(40)).length/max(o.length,1)) for _,o in GEOMS.get(rid,[])),default=0)
   B['source_route_records'].append({'id':f'tjx_violeta_source_{fi}','canonical_route_id':rid,'source_name':plain(p.findtext('k:name',namespaces=NS)),'source_geometry':linegeom(c),'source_ids':['tjx_src_violeta_map'],'notes':'Same author as Pasajero, not an independent corroboration. Exact factual coordinates retained.'})
   if best<.95:
    pid=rid+'_catalog_pattern' if rid=='tj_avcna' else f'tjx_violeta_{fi}_pattern';row={'route_id':rid,'geometry':linegeom(c),'geometry_class':'source_vector','direction':'source-coordinate order; loop/direction interpretation unverified','source_ids':['tjx_src_violeta_map','tjx_src_violeta_sharing'],'source_feature_id':f'Violeta/folder[{fi}]/Placemark[{pi}]','notes':'Author-shared community trace. Four Violeta corridors are documented in the linked source; service days/hours remain source-specific. No reverse shape invented.','shape_length_km':metric(c)['length_km']}
    if pid in PATTERNS:patch('patterns',pid,**row)
    else:B['patterns'].append({'id':pid,**row})
    GEOMS.setdefault(rid,[]).append((pid,ls));METRICS.append({'pattern_id':pid,'route_id':rid,**metric(c)})
   patch('routes',rid,geometry_class='source_vector',geometry_available_at_source=True,geometry_withheld_reason=None,source_ids=uniq(ROUTES[rid].get('source_ids',[])+['tjx_src_violeta_map','tjx_src_violeta_sharing']))
  elif point is not None:
   c=coords(point.findtext('k:coordinates',namespaces=NS))[0];name=plain(p.findtext('k:name',namespaces=NS));id=f'tjx_violeta_boarding_{fi}_{pi}'
   B['stops'].append({'id':id,'name':name,'source_stop_id':f'Violeta/folder[{fi}]/Placemark[{pi}]','lon':c[0],'lat':c[1],'location_type':'source_reported_boarding_location','location_precision':'exact_source_point; agency verification and street-side boarding conditions unknown','source_ids':['tjx_src_violeta_map','tjx_src_violeta_sharing'],'wheelchair_accessibility':'unknown','notes':'Community author labels this as an official Violeta stop; it is not independently agency-verified. Source folder does not assign every point to an individual route or direction, so membership/order is not invented. Opposite sides with the same name remain separate. Confirm current boarding with operator.'})
# Separate dated catalog reporting from older launch timetables and program rules.
add_source('tjx_src_violeta_program','https://gestion.bajacalifornia.gob.mx/emblematicos/programas/','Baja California official Transporte Violeta program eligibility and free-fare policy',evidence_type='government_program_publication',notes='Official program policy: free transport for women and accompanying children under12. Website includes retrospective2023 indicators; no route-specific operating calendar is inferred from its retrieval date.')
add_source('tjx_src_violeta_launch','https://jornadabc.com.mx/bajacalifornia/universitarias-tendran-ruta-violeta-gratuita-en-tijuana/','IMOS announcement of two additional Otay Violeta corridors',publication_date='2025-09-03',evidence_type='news_report_of_operator_announcement',notes='Reports IMOS launch of Centro–ITT and LaPresa–ITT from2025-09-08, adding to the two existing routes; women generally eligible, not only university students. Reports hourly departures beginning05:30; source is a launch announcement, not proof of every later trip.')
add_source('tjx_src_violeta_launch_hours','https://www.elimparcial.com/tij/tijuana/2025/09/05/mujeres-de-uabc-itt-y-en-general-seran-beneficiadas-por-ampliacion-de-la-ruta-violeta/','IMOS local-delegation announcement of Otay Violeta hours',publication_date='2025-09-04',evidence_type='news_report_of_operator_announcement',notes='Article body dates2025-09-04 despite URL2025-09-05. Announced05:30–21:30 hourly Otay services differ from the2026-10-30 catalog description; do not silently combine into a current guaranteed window.')
add_source('tjx_src_red_black_reordering','https://afntijuana.info/informacion_general/152638_salen_taxis_rojo_y_negro_de_ruta_tradicional_van_a_otras_colonias','AguaCaliente red-and-black taxi reordering and replacement',publication_date='2024-07-12',evidence_type='dated_news_field_report',notes='Article body is2024-07-12; current page header date is unrelated. Reports removal of traditional red/black Centro–Presa taxis and reallocation to other corridors. New black vans and buses are separate operating arrangements. This prevents treating an undated old red-taxi map as current.')
for r in B['routes']:
 if r['id']=='tjx_r664_7_2':r.update(service_status='historical_superseded_route_configuration',source_ids=uniq(r['source_ids']+['tjx_src_red_black_reordering']),notes='Undated traditional red/black Centro–Presa taxi trace. July2024 reordering removed these taxis from the corridor; current black vans/buses have different operator arrangements. Kept as history, not a second active Ruta13 trunk.')
for p in B['patterns']:
 if p['route_id']=='tjx_r664_7_2':p['service_status']='historical_superseded_route_configuration'
for rid in ['tj_avcit','tj_avclp','tj_avcna','tj_avlit']:
 original=UP['routes'].get(rid,{}).get('source_ids',ROUTES[rid].get('source_ids',[]))
 patch('routes',rid,source_ids=uniq(original+['tjx_src_violeta_program','tjx_src_violeta_launch']),eligibility='Women and accompanying children under12 per official program; catalog says up to12. Confirm eligibility for a child aged12 with IMOS. University enrollment is not a condition for all women.',fare_summary='Free / gratuito for eligible passengers (official program policy).')
 B['fares'].append({'id':'tjx_fare_'+rid+'_free_program','route_id':rid,'amount':0,'currency':'MXN','fare_type':'eligible_program_free','evidence_type':'published_fare','source_ids':['tjx_src_violeta_program'],'eligibility':'Women and accompanying children under12; age12 wording conflicts with the independent catalog. Confirm with IMOS.','payment_method':'free service; no fare purchase','notes':'Explicit official free-fare policy; zero is a supported fare, not an unknown default. Route-specific access and operating availability still require confirmation.'})
patch('schedules','sched_tj_avcit',day_type='Monday–Friday; no Saturday/Sunday per2026-10-30 catalog',headway_min_minutes=60,headway_max_minutes=60,approximate=True,notes='Source description explicitly reports weekdays05:30–18:00 and about hourly service, updated2026-10-30. No exact departure list or guaranteed headway inferred. Different from older2025 launch announcement ending21:30; recheck before late-evening travel.')
patch('schedules','sched_tj_avclp',day_type='Monday–Friday',notes='Dated2026-10-30 source description gives weekday05:00–19:00, with reported15–30min headway. Weekend window stored separately. No endpoint-specific first/last departures or 28-day exception calendar established.')
B['schedules'].append({'id':'tjx_violeta_centro_presa_weekend','route_id':'tj_avclp','pattern_id':'tj_avclp_catalog_pattern','day_type':'Saturday and Sunday; public-holiday arrangements unverified','start_time':'06:00:00','end_time':'17:00:00','headway_min_minutes':15,'headway_max_minutes':30,'timezone':'America/Tijuana','evidence_type':'reported','source_ids':['src_pasajero_avclp'],'notes':'Weekend window explicitly given in description updated2026-10-30, distinct from the weekday headline. Approximate catalog service, not a date-specific departure guarantee.'})
patch('schedules','sched_tj_avlit',day_type='Monday–Friday only per source description',notes='Source reports weekday operation. Headline05:00 is not enough to establish a departure list or closing time. Older launch announcement began05:30 hourly; current first/last departures require confirmation.')
patch('schedules','sched_tj_avcna',start_time=None,end_time=None,notes='Generic05:00–16:00 headline combines two endpoint windows and must not be interpreted as the same start/end in both directions. The description gives Natura05:00–15:00 and Centro07:00–16:00; retained as separate bands. Service days and precise departure clocks unknown.')
for endpoint,start,end in [('Natura','05:00:00','15:00:00'),('Centro','07:00:00','16:00:00')]:
 B['schedules'].append({'id':'tjx_violeta_natura_'+endpoint.lower()+'_window','route_id':'tj_avcna','pattern_id':'tj_avcna_catalog_pattern','direction':endpoint+'→'+('Centro' if endpoint=='Natura' else 'Natura'),'day_type':'unspecified','start_time':start,'end_time':end,'timezone':'America/Tijuana','evidence_type':'reported','source_ids':['src_pasajero_avcna'],'notes':'Endpoint-specific published departure window; individual departure clocks, day calendar and headways are unverified. It is not a guaranteed continuous every-hour timetable.'})
B['gaps'].append({'id':'tjx_gap_violeta_otay_hours','scope':'Violeta Centro–ITT and LaPresa–ITT','status':'conflict','missing':'2025 launch reports say hourly05:30–21:30; Centro–ITT catalog updated2026-10-30 says weekdays05:30–18:00; LaPresa catalog headline05:00 lacks a closing time. Actual current late-evening and weekend calendars are not established.','action':'Prefer the newer route-specific report for planning, retain older announcement as historical evidence, and confirm first/last departures with IMOS. No exact hourly departures manufactured.','source_ids':['src_pasajero_avcit','src_pasajero_avlit','tjx_src_violeta_launch','tjx_src_violeta_launch_hours']})
B['gaps'].append({'id':'tjx_gap_violeta_natura_extent','scope':'Natura Violeta route-family identity and changed extent','status':'conflict','missing':'Older official Tijuana2 profile maps Natura–CentroComunitarioLaMesa, while the author/current catalog map continues Natura–Centro. State reports four Tijuana families after the two Otay additions, so the old and expanded Natura traces are retained as variants of one family, not claimed as two simultaneous independent current services.','action':'Verify when the Natura route was extended or replaced and which stopping pattern is currently operated. Preserve both source extents.','source_ids':['core_violeta_pdf','tjx_src_violeta_map','tjx_src_violeta_launch']})
B['reconciliation'].append({'id':'tjx_alias_violeta_natura','alias_route_id':'tj_avcna','canonical_route_id':'core_violeta_tijuana2','disposition':'same_program_route_family_changed_extent','reason':'Official old profile is Natura–LaMesa; subsequent reports list two existing corridors plus two newOtay services, totalfourTijuana/ninestatewide. Preserve changed Natura–Centro extent as a source-specific variant rather than counting a fifth current Tijuana family.','source_ids':['core_violeta_pdf','tjx_src_violeta_map','tjx_src_violeta_launch']})
# Additional names in the complete Moovit index need identity/geometry reconciliation.
for code,name,candidate in [
 ('24feb_vallepalmas','Transportes24deFebrero — Valle de las Palmas–Centro','tjx_r664_5_4'),
 ('blancoamarillo_playas5y10','Blanco y Amarillo — Playas–5y10','tj_tboa5pl'),
 ('blancoamarillo_playascentro1','Blanco y Amarillo — Playas–Centro (Ruta1)','tj_tboacp1'),
 ('blancoamarillo_rosarito_r1','Blanco y Amarillo — R1 Rosarito–TijuanaCentro','tj_tbacr1'),
 ('blancoamarillo_rosarito_r3','Blanco y Amarillo — R3 Rosarito–TijuanaCentro',None),
 ('calafia_ojoagua','CalafiasRojoCrema — 5y10–Terrazas–Ojo de Agua (app calls it SITT RUTA TRONCAL)','tj_ccr5tv'),
 ('taxi_postal_ley_murua','Taxis — Centro–PlazaRio–Postal–UABC–RioVista–LeyMurua','tj_tbdcop'),
 ('taxi_refugio_sanpedro','Taxis — Centro–CentralCamionera–Refugio–SanPedro','tj_tbdncel')]:
 B['inventory_leads'].append({'id':'tjx_moovit_lead_'+code,'name':name,'municipality':'Tijuana','status':'reported_catalog_identity_or_variant_unresolved','candidate_route_id':candidate,'source_ids':['tjx_src_moovit_index'],'missing':'Actual vehicle/operator identity, precise pattern/boarding geometry and dated operating confirmation; similar existing service may represent same family or a different livery/branch.','notes':'Retained as a source-listed lead, not counted as another active mapped route without reconciling identity.'})
# Primary retrospective facts, with exact PDF/printed-page locators.
add_source('tjx_src_state_report2025','https://www.bajacalifornia.gob.mx/Documentos/cuarto_informe/Cuarto%20Informe%20de%20Gobierno%20-%20Tomo%20II.pdf','Fourth BajaCalifornia government report — mobility section',H/'cache/state_fourth_report_tomo2.pdf',evidence_type='official_retrospective_report',publication_date=None,service_fact_period='2025, including January–September2025 indicators',locator='PDFpp59,62–64; printedpp533,536–538',notes='Printedp533 reports12reorderedAguaCaliente routes and CentroDurango reopening; p537 reportsfourTijuana/ninestatewideVioleta families; p538 specifiesfree,no card,and women/accompanying childrenunder12. This is2025published evidence, not a2026field observation.')
for rec in B['reconciliation']:
 if rec['id']=='tjx_alias_violeta_natura':rec['source_ids'].append('tjx_src_state_report2025')
for fare in B['fares']:
 if fare['id'].startswith('tjx_fare_'):fare['source_ids'].append('tjx_src_state_report2025')
B['inventory_leads'].append({'id':'tjx_lead_aguacaliente12','name':'Twelve reordering routes serving AguaCaliente–DíazOrdaz,2025official count','status':'official_aggregate_roster_names_unreconciled','source_ids':['tjx_src_state_report2025'],'source_locator':'printedp533/PDFp59','count':12,'count_definition':'routes resulting from the corridor reordering, not necessarily12newfamilies beyond the catalog','missing':'Complete named roster, legal operators, current patterns and overlap with mapped CentroDurango and other redistributed taxi corridors. Do not add12inventedlines or12placeholderfamilies.'})
# Remove only newly introduced, unambiguous same-place duplicates. Source coordinate variants remain explicit.
original_boarding=list(B['stops']);B['stops']=[];existing_stops={v['id']:v for v in BASE['stops']}
for st in original_boarding:
 match={'tjx_violeta_boarding_3_0':'sitt_station_25','tjx_violeta_boarding_3_11':'pasajero_stop_841'}.get(st['id'])
 if match:
  old=existing_stops[match];patch('stops',match,source_ids=uniq(old.get('source_ids',[])+st['source_ids']),aliases=uniq(old.get('aliases',[])+[st['name']]),source_location_variants=[{'source_ids':st['source_ids'],'lon':st['lon'],'lat':st['lat'],'source_name':st['name']}],notes=old.get('notes','')+' The author Violeta map supplies a matching coordinate for the same named SITT intersection/boarding position within1m. Its exact source point is retained in source_location_variants. No street-side merge based only on proximity was used.')
 else:B['stops'].append(st)
(H/'violeta_boarding_inventory.json').write_text(json.dumps(original_boarding,ensure_ascii=False,indent=2))
B['gaps'].append({'id':'tjx_gap_violeta_station_names','scope':'Source-named SITT/Violeta boarding points','status':'conflict','missing':'Community Violeta JuanSarabia and OSM-derived SITT Seminario occupy nearly the same coordinate; Violeta Calle5ta and catalog Calle4ta also overlap. Names/identity require verification. They are not silently merged or renamed.','action':'Verify official station names and boarding sides. Preserve source coordinates, names and disputed records pending identity evidence.','source_ids':['tjx_src_violeta_map','src_pasajero_catalog']})
# Historical official roster: all129sourceentries retained once, not counted as current services.
add_source('tjx_src_roster2017','https://www.tijuana.gob.mx/dependencias/cabildo/pdf/sesion/2017/11-11.pdf','Tijuana Cabildo tariff agreement — complete129-entry historical mass-transit route table',H/'cache/2017_cabildo_11-11.pdf',evidence_type='official_historical_tariff_roster',publication_date=None,document_event_date='2017-07-12',locator='Annex1,PDFpp10–17,routeIDs1–129; Annex2 repeats the roster under older-vehicle tariffs',notes='Scanned26-page document retrieved in full. Route table transcribed using OCR grid cells plus numbering continuity and visual checks; route125reads5TA DE CEDROS,notIsla de Cedros. Different tariffs/annexes are not extra routes.2017existence/authorisation does not establish2026operation.')
for row in json.loads((H/'roster_2017_inventory.json').read_text()):
 B['inventory_leads'].append({'id':'tjx_roster2017_'+row['source_route_id'],'name':row['name'],'municipality':'Tijuana','operator_name_as_published':row['operator_name_as_published_group'],'source_route_id':row['source_route_id'],'service_fact_date':row['service_fact_date'],'status':'historical_roster_current_identity_unreconciled','source_ids':['tjx_src_roster2017'],'source_locator':f"Annex1/PDFp{row['source_pdf_page']}/route{row['source_route_id']}",'missing':'Current identity/concession/operation; variant/alias correspondence with current catalogs; geometry and passenger information if stilloperating.','notes':row['notes']})
B['coverage'].append({'id':'tjx_coverage_roster2017','municipality':'Tijuana','mode':'mass_transit_historical','checked_at':DATE,'source_ids':['tjx_src_roster2017'],'documented_denominator':129,'denominator_date':'2017-07-12','denominator_basis':'Numbered tariff-table entries1–129,Annex1; Annex2 is a duplicate vehicle-age tariff version.','status':'historical_denominator_only','notes':'Cannot compare raw totals with the135Pasajero mix of taxis,buses,branches and program services, or claim current completeness. All129historicentries are individually retained as dated leads without fabricated geometry.'})
# Explicit identity joins avoid duplicate current Violeta families when a catalog title omits the brand.
B['reconciliation'].append({'id':'tjx_alias_violeta_centro_presa','alias_route_id':'tj_avclp','canonical_route_id':'core_violeta_tijuana1','disposition':'same_service_different_publications','reason':'Both sources explicitly identify the women-oriented Centro–LaPresa corridor viaAguaCaliente/DiazOrdaz. Pasajero title omitsVioleta, so the older name-only automatic matcher missed this duplicate. Patterns and source calendars remain separate.','source_ids':['core_violeta_pdf','src_pasajero_avclp','tjx_src_state_report2025']})
# Published full extents must not be truncated by an abbreviated catalog title.
r=ROUTES['tj_agact'];patch('routes','tj_agact',name='Suburbaja — Centro Tijuana–Tecate–El Hongo por carretera libre',aliases=uniq(r.get('aliases',[])+[r['name']]),origin='Centro Tijuana',destination='El Hongo, via Tecate',via_points=['El Refugio','Tecate'],notes=r.get('notes','')+' The source fare description explicitly continues beyondTecate toElHongo, and both published traces extendthere. The abbreviated catalog title endingTecate must not truncate the advertised extent. Dated operation and precise short-turn patterns remain unverified.')
for endpoint,amount in [('ElRefugio',20),('Tecate',40),('ElHongo',80)]:
 B['fares'].append({'id':'tjx_fare_suburbaja_tijuana_'+endpoint.lower(),'route_id':'tj_agact','amount':amount,'currency':'MXN','category':'CentroTijuana→'+endpoint+' (reported segment fare)','fare_type':'reported_segment','origin':'Centro Tijuana','destination':endpoint,'source_ids':['src_pasajero_agact'],'evidence_type':'reported','payment_method':'unknown','notes':'Segment fare explicitly stated in the independent catalog description. Undated report, not a current operator quotation. Endpoint applicability is retained; do not apply the local20MXN fare to the entire ElHongo journey.'})
r=ROUTES['tj_tvfb5r1'];patch('routes','tj_tvfb5r1',name='Taxis verdes — Rosarito–5 y 10–UABC Otay / Tecnológico',aliases=uniq(r.get('aliases',[])+[r['name']]),origin='Rosarito',destination='UABC Otay / Tecnológico (source-listed full extent)',notes=r.get('notes','')+' Ruta664/Moovit list the fullRosarito–5y10–Tec/UABCextent, also represented by the source circuit. Preserve this continuation rather than truncating the family name at5y10; endpoint-specific departures and short workings remain unknown.')
# Source association audit detects landmarks that do not lie on a drawn path.
AUDIT=[];stops={s['id']:s for s in BASE['stops']}
for p in BASE['patterns']:
 for st in p.get('stops',[]):
  s=stops.get(st.get('stop_id'),{});rid=p['route_id']
  if s.get('lon') is None or s.get('lat') is None or not GEOMS.get(rid):continue
  pt=transform(TR,Point(s['lon'],s['lat']));d=min(pt.distance(g) for _,g in GEOMS[rid]);AUDIT.append({'pattern_id':p['id'],'stop_id':s['id'],'distance_to_any_source_pattern_m':round(d,1),'flag':'off_source_path_over_150m' if d>150 else 'near_source_path','interpretation':'Spatial check only; not proof of boarding, direction, pedestrian access or same street side.'})
far=[a for a in AUDIT if a['distance_to_any_source_pattern_m']>150]
B['gaps'].append({'id':'tjx_gap_stop_alignment','scope':'Tijuana public catalog boarding/landmark associations','status':'unresolved','missing':f'{len(far)} of {len(AUDIT)} located associations are farther than 150 m from every source line linked to that route. Catalog lists may include broad landmarks or incomplete paths; do not assume every name is a formal boarding stop.','action':'Check source direction, path extent and actual boarding positions; retain original coordinates and source association without snapping. See tijuana_stop_alignment.json.','source_ids':['src_pasajero_catalog','tjx_src_ruta664_map']})
B['gaps'].append({'id':'tjx_gap_catalog_mode_identity','scope':'Tijuana bus versus route-taxi livery classifications','status':'conflict','missing':'Several identical route traces are called taxi by Pasajero and placed in bus/livery groups by Ruta 664/Moovit. Legal carrier identities and whether separate vehicle types operate concurrently remain unverified.','action':'Obtain current IMOS operating roster and vehicle/concession particulars. Do not inflate counts by treating catalog wording as independent services.','source_ids':['src_pasajero_catalog','tjx_src_ruta664_map','tjx_src_moovit_index']})
B['coverage'].append({'id':'tjx_coverage_geometry_recovery','municipality':'Tijuana','mode':'bus_calafia_shared_taxi','source_ids':['src_pasajero_catalog','tjx_src_ruta664_map','tjx_src_moovit_index','tjx_src_violeta_map'],'checked_at':DATE,'status':'expanded_evidence_inventory_not_exhaustive','notes':f'Recovered 121 Pasajero LineStrings across 104/135 catalog records, reviewed all85 Ruta664 lines against existing route IDs, recovered fourth Violeta Centro–Natura trace, and retained70 source-reported boarding points. No statewide/exhaustive denominator inferred.'})
B['updates']={k:list(v.values()) for k,v in UP.items()}
B['metadata']={'cutoff':DATE,'scope':'Tijuana geometry recovery and additional community-map route inventory','exhaustive':False,'rights_policy':RIGHTS,'recovery_counts':{'pasajero_source_lines':121,'pasajero_records_with_line':104,'pasajero_records_without_line':31,'ruta664_source_lines':len(RECON),'ruta664_new_route_records':sum(r['new_family'] for r in RECON),'ruta664_additional_mapped_patterns':sum(r['additional_pattern_mapped'] for r in RECON),'violeta_source_boarding_points':70},'source_inputs_immutable':True}
(H/'bundle.json').write_text(json.dumps(B,ensure_ascii=False,indent=2));(H/'ruta664_reconciliation.json').write_text(json.dumps(RECON,ensure_ascii=False,indent=2));(H/'source_geometry_quality.json').write_text(json.dumps(METRICS,ensure_ascii=False,indent=2));(H/'tijuana_stop_alignment.json').write_text(json.dumps(AUDIT,ensure_ascii=False,indent=2));print(json.dumps({'tables':{k:len(v) for k,v in B.items() if isinstance(v,list)},'updates':{k:len(v) for k,v in B['updates'].items()},'recovery':B['metadata']['recovery_counts'],'alignment_checked':len(AUDIT),'alignment_over150m':len(far)},indent=2))
