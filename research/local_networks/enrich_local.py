"""Assemble primary northern-network records and licensed OSM linework.

All imported independent-catalog shape caches remain excluded. Public operator
KML extracts carry their own source-specific rights notice, not an open license.
"""
from pathlib import Path
import json, hashlib, re, xml.etree.ElementTree as E
from collections import Counter

HERE=Path(__file__).resolve().parent
CACHE=HERE/'cache'
DATE='2026-11-01'
NS={'k':'http://www.opengis.net/kml/2.2'}
B=json.loads((HERE/'pasajero_facts.json').read_text())

def source(sid,url,title,file=None,date=None,kind='primary_published',rights=None,notes=None,**kw):
    d=dict(id=sid,url=url,title=title,retrieved_at=DATE,publication_date=date,status='opened_full_content',evidence_type=kind,rights=rights or 'No open license located. Source retains its rights; factual compilation and independently traced information only. No source document/image redistributed.',notes=notes)
    if file and (CACHE/file).exists():d['sha256']=hashlib.sha256((CACHE/file).read_bytes()).hexdigest()
    d.update(kw);B['sources'].append(d);return sid

def operator(oid,name,sid,**kw):
    if oid not in {r['id'] for r in B['operators']}:B['operators'].append(dict(id=oid,name=name,timezone='America/Tijuana',source_ids=[sid],**kw))

def gap(gid,scope,missing,action,sources,status='unresolved'):
    B['gaps'].append(dict(id=gid,scope=scope,status=status,missing=missing,action=action,source_ids=sources))

def route(rid,name,oid,mode,mun,sids,origin=None,dest=None,status='published_service_currentness_unconfirmed',notes='',**kw):
    d=dict(id=rid,name=name,operator_id=oid,mode=mode,municipalities=mun,origin=origin,destination=dest,source_ids=sids,service_status=status,status_as_of=None,notes=notes,geometry_class='unknown',schedule_evidence_type='unknown',wheelchair_accessibility='unknown',eligibility='general public; boarding restrictions unknown',fare_summary=None)
    d.update(kw);B['routes'].append(d);return d

def stop(stid,name,sids,lon=None,lat=None,precision='unlocated',**kw):
    ex=next((s for s in B['stops'] if s['id']==stid),None)
    if ex:return ex
    d=dict(id=stid,name=name,source_ids=sids,lon=lon,lat=lat,location_precision=precision,location_type='named_stop',wheelchair_accessibility='unknown');d.update(kw);B['stops'].append(d);return d

def pattern(pid,rid,sids,direction='unspecified',stops=None,geom=None,cls='unknown',**kw):
    d=dict(id=pid,route_id=rid,source_ids=sids,direction=direction,stops=stops or [],geometry=geom,geometry_class=cls,**kw);B['patterns'].append(d);return d

# ----- SITT: primary diagram/timetable are separate current publications. -----
smap=source('src_sitt_diagram','https://sitt.tijuana.gob.mx/img/rutas_08-2025.jpg','SITT Ruta Troncal station diagram','sitt_map.jpg',notes='Filename indicates 08-2025, no explicit effective date printed. Visually inspected. Source numbering repeats27 and omits40/41; preserved as labels, not IDs.')
stime=source('src_sitt_departures','https://sitt.tijuana.gob.mx/img/horarios_08-2025.jpg','SITT Terminal Insurgentes departures','sitt_times.jpg',notes='Visually inspected full image. Sunday 12:00 appears twice. All listed departures start Terminal Insurgentes per footnote; return departures not provided.')
sfaq=source('src_sitt_faq','https://sitt.tijuana.gob.mx/preguntas.aspx','SITT passenger FAQ, fare/payment and access statements','sitt_faq.html',notes='Undated webpage; some text is prospective and may be old. Published fare14MXN/7MXN concessions, exact coins1/2/5/10. No universal trip-level wheelchair guarantee inferred.')
src_cat_sitt='src_pasajero_arbci1'
r=next(r for r in B['routes'] if r['id']=='tj_arbci1')
r.update(name='SITT Ruta Troncal — Terminal Insurgentes–Terminal Centro',origin='Terminal Insurgentes',destination='Terminal Centro',source_ids=[smap,stime,sfaq,src_cat_sitt],service_status='published_service_currentness_unconfirmed',schedule_evidence_type='published_timetable',schedule_summary='Terminal Insurgentes: Mon–Sat 06:00,07:00,08:00,09:00,10:00,11:00,12:00,13:00,14:30,16:00,17:00,18:30. Sun 08:00,10:00,12:00,16:00,18:00; source prints12:00 twice. Reverse departures unknown.',notes='Primary route diagram covers a full loop with different roads/stations by direction. OSM T101 is a source-vector reconstruction candidate; precise correspondence to currently served stations not field-verified. General map operating window conflicts with specific departure image and independent catalog.',fare_summary='Published undated FAQ:14MXN general;7MXN student/senior/disability with valid credential; confirm current charge. Exact coins1/2/5/10; no change.',boarding='Terminal Insurgentes, Blvd. Insurgentes s/n, colonia Azteca. Use actual platform; some stations may be closed. Do not cross freeway barriers except legal entrances.',accessibility_notes='FAQ describes level boarding, ramps/tactile paving as design features; vehicle/individual-stop availability is unverified.',geometry_class='source_vector')
# Suppress the catalog's uncalendared aggregate timing in preference to primary departures.
for x in B['schedules']:
    if x['route_id']==r['id']:x.update(status='conflicting_secondary_report',notes='Secondary undated catalog timing conflicts with primary departure image; retained for audit, not the recommended schedule.')
for x in B['fares']:
    if x['route_id']==r['id']:x.update(status='secondary_report')
for key,amount,elig in [('general',14,'general public'),('concession',7,'valid student, older-adult or disability credential')]:
    B['fares'].append(dict(id='fare_sitt_'+key,route_id=r['id'],amount=amount,currency='MXN',fare_type=key,evidence_type='published_fare',source_ids=[sfaq],eligibility=elig,payment_method='exact coins MXN1,2,5,10',valid_from=None,notes='Undated FAQ; operational validity in2026 unconfirmed.'))

osm_data={};osm_els={}
if (CACHE/'osm_insurgentes_terminal.osm').exists():
    terminal_tree=E.parse(CACHE/'osm_insurgentes_terminal.osm').getroot()
    osm_els.update({(e.tag,e.get('id')):e for e in terminal_tree})
    source('src_osm_insurgentes_terminal','https://www.openstreetmap.org/way/543428694','OSM Terminal Insurgentes station footprint','osm_insurgentes_terminal.osm',kind='community_vector',rights='© OpenStreetMap contributors, ODbL1.0. https://www.openstreetmap.org/copyright',notes='Representative point computed from building footprint; not an exact entrance/platform.',retrieval_url='https://api.openstreetmap.org/api/0.6/way/543428694/full')
for rid in [8903261,8903260,8903262]:
    f=CACHE/f'osm_relation_{rid}.osm'
    if not f.exists():continue
    t=E.parse(f).getroot();el={(e.tag,e.get('id')):e for e in t};osm_els.update(el)
    rel=el[('relation',str(rid))]
    sid=source('src_osm_rel_'+str(rid),f'https://www.openstreetmap.org/relation/{rid}',f'OSM bus relation {rid}',f.name,date=rel.get('timestamp')[:10],kind='community_vector',rights='© OpenStreetMap contributors. Open Database License1.0 (ODbL); attribution and share-alike for adapted databases. https://www.openstreetmap.org/copyright',notes='OSM edit timestamp records mapping maintenance, not service operation. Full API relation download preserves IDs and ways.',source_version=rel.get('version'),retrieval_url=f'https://api.openstreetmap.org/api/0.6/relation/{rid}/full')
    chunks=[]
    for m in rel.findall('member'):
        if m.get('type')!='way' or m.get('role') in ['stop','platform']:continue
        w=el.get(('way',m.get('ref')))
        if w is None:continue
        coords=[]
        for n in w.findall('nd'):
            nd=el.get(('node',n.get('ref')))
            if nd is not None:coords.append([float(nd.get('lon')),float(nd.get('lat'))])
        if len(coords)<2:continue
        if m.get('role')=='backward':coords=coords[::-1]
        if chunks and chunks[-1][-1]==coords[0]:chunks[-1].extend(coords[1:])
        elif chunks and chunks[-1][-1]==coords[-1]:chunks[-1].extend(coords[-2::-1])
        else:chunks.append(coords)
    geom=dict(type='MultiLineString',coordinates=chunks)
    osm_data[rid]=(sid,geom,rel,el)

def osm_position(typ,oid):
    e=osm_els.get((typ,str(oid)))
    if e is None:return None,None
    if typ=='node':return float(e.get('lon')),float(e.get('lat'))
    coords=[]
    for n in e.findall('nd'):
        p=osm_els.get(('node',n.get('ref')))
        if p is not None:coords.append((float(p.get('lon')),float(p.get('lat'))))
    if coords and coords[0]==coords[-1]:coords=coords[:-1]
    return (sum(c[0] for c in coords)/len(coords),sum(c[1] for c in coords)/len(coords)) if coords else (None,None)

stlist=[('1','Terminal Insurgentes','way',543428694),('2','Simón Bolívar Norte','node',4392415126),('3','Clínica Uno','node',5253386099),('4','Paseo de Guaycura','node',5253386093),('5','Templo','node',5253386089),('6','Parque Morelos','node',5253386081),('7','CEART','node',5253386110),('8','Mezzanine','node',5253386111),('9','Álamos','node',5253386112),('10','Alameda',None,None),('11','Central Camionera','node',5253386113),('12','Guadalupe Victoria','node',6047459177),('13','Álvaro Obregón','node',6047459174),('14','Buena Vista / 20 de Noviembre','node',6047459173),('15','Centinela','node',6047459169),('16','Juan Ojeda Robles','way',1055525966),('17','Hospital General','way',969872092),('18','CREA',None,None),('19','Palacio Municipal',None,None),('20','Diana Cazadora','way',1233410788),('21','Pueblo Amigo','way',1465428113),('22','Garita Puerta México','way',1468089003),('23','Amistad / Chaparral','node',6047459160),('24','Terminal Centro','node',6047459158),('25','Calle Tercera / Av. Revolución','node',6047459157),('26','Jai Alai','node',6047459156),('27','Seminario','node',6047459154),('27','Negrete','node',6047459153),('28','Telefónica','node',6047459155),('29','Quintana Roo','node',6047459152),('30','Plaza Río','node',5253386298),('31','Cuauhtémoc','node',6047459151),('32','Ignacio Zaragoza','node',6047459150),('33','Minarete','node',6047459146),('34','Ferrocarril','node',6047459145),('35','20 de Noviembre','node',6047459170),('36','Américas','node',6047469094),('37','Unidad Deportiva','node',6047469093),('38','Ermita','node',6047469092),('39','Cruz Roja','node',4163961696),('42','Ciénega','node',5253386080),('43','División del Norte','node',5253386092),('44','Constitución del17','node',5253386094),('45','Árboledas','node',5253386101),('46','México Lindo','node',4467189334),('47','Simón Bolívar Sur','node',4392415159)]
ordered=[]
for seq,(num,name,typ,oid) in enumerate(stlist,1):
    lon,lat=osm_position(typ,oid) if typ else (None,None)
    sid='sitt_station_'+str(seq).zfill(2)
    srcs=[smap]+(['src_osm_insurgentes_terminal'] if oid==543428694 and lat else [osm_data[8903261][0],osm_data[8903260][0]] if typ and 8903261 in osm_data and 8903260 in osm_data else [])
    stop(sid,name,srcs,lon,lat,'osm_station_area_centroid' if lat and typ=='way' else 'osm_point_unverified' if lat else 'unlocated',source_stop_id=num,source_osm_type=typ,source_osm_id=str(oid) if oid else None,notes='Official diagram name/sequence. OSM location does not certify station is presently usable. No freeway walking connection inferred.')
    ordered.append(dict(stop_id=sid,sequence=seq,is_timepoint=(seq==1),source_station_label=num))
if 8903261 in osm_data:
    sid,geom,_,_=osm_data[8903261]
    pattern('sitt_t101_source_loop',r['id'],[smap,sid],direction='source_full_loop_with_outbound_and_inbound',stops=ordered+[dict(stop_id='sitt_station_01',sequence=len(ordered)+1,is_timepoint=True)],geom=geom,cls='source_vector',source_pattern_id='T101',geometry_confidence='medium',notes='OSM route ways preserved without interpolating gaps. The official diagram supplies station order; OSM relation stop-member order is unreliable and is not used as timetable sequence. Full loop, not one-way distance.')
    for day,times in [('monday_to_saturday',['06:00','07:00','08:00','09:00','10:00','11:00','12:00','13:00','14:30','16:00','17:00','18:30']),('sunday',['08:00','10:00','12:00','16:00','18:00'])]:
        for tm in times:B['schedules'].append(dict(id='sitt_dep_'+day+'_'+tm.replace(':',''),route_id=r['id'],pattern_id='sitt_t101_source_loop',day_type=day,departure_time=tm+':00',evidence_type='published_timetable',source_ids=[stime],timezone='America/Tijuana',at_stop_id='sitt_station_01',notes='Published Terminal Insurgentes departure; effective dates unstated. Sunday duplicate12:00 in source collapsed to one possible clock departure and conflict retained. Holiday applicability unknown.'))
if 8903260 in osm_data:
    sid,geom,_,_=osm_data[8903260]
    pattern('sitt_t102_osm_unresolved',r['id'],[sid],direction='source_pattern_direction_unresolved',geom=geom,cls='source_vector',source_pattern_id='T102',service_status='unresolved',default_visibility=False,notes='Separate OSM T102 relation, operational status and correspondence to current official single-loop diagram unresolved. Does not count as a second route family.')
if 8903262 in osm_data:
    sid,geom,_,_=osm_data[8903262]
    rr=route('sitt_a405_unresolved','SITT alimentadora A405 — operating status unresolved','op_sitt','local_bus',['Tijuana'],[sid],origin='Terminal Insurgentes',dest='Otay corridor extent in OSM; actual endpoint unverified',status='unresolved',notes='Community vector exists through Insurgentes/Casablanca/Gato Bronco/Bellas Artes. No current operator timetable or official active feeder roster found. Kept off by default.',geometry_class='source_vector')
    pattern('sitt_a405_osm_source',rr['id'],[sid],geom=geom,cls='source_vector',service_status='unresolved',direction='source_circuit_direction_unresolved',notes='No invented reverse route or stops. OSM maintenance in2026 is not operational confirmation.')
gap('gap_sitt_departure_conflict',r['id'],'Departure image last18:30 Mon–Sat/18:00 Sun; route diagram broad windows end20:00/19:30. Catalog gives other start times. Sunday12:00 printed twice. Return times, holiday calendar, travel times and live feeder roster unknown.','Obtain dated operator departure table in both directions, station closures, holiday exceptions and running times.',[smap,stime,sfaq,src_cat_sitt],status='conflict')
gap('gap_sitt_feeders','SITT feeders including A405','FAQ refers generically to feeders; current official route page only shows one trunk loop. OSM route A405 is not proof it runs.','Request current trunk/feeder operating roster and station list.',[smap,'src_osm_rel_8903262'])

# ----- Tecate operator primary route lists and deliberately public map exports. -----
vsrc=source('src_valle_primary','https://valledelaspalmas.com/','Autotransportes Valle de las Palmas route groups','valle.html',notes='Five route groups listed. Footer1997–2021 is not an operating-data date.')
hsrc=source('src_hongo_primary','https://elhongo.com.mx/','El Hongo urban and suburban route groups','hongo.html',notes='Webpage claims12 routes but enumerates6 groups. Footer1997–2021 not a service-data date.')
operator('op_valle_palmas','Autotransportes del Valle de las Palmas, S.A. de C.V.',vsrc)
operator('op_el_hongo','El Hongo Autotransporte Urbano y Suburbano, S.A. de C.V.',hsrc)
lists=[('valle','op_valle_palmas',vsrc,[['Tecate','Valle de las Palmas'],['Tecate','Nueva Colonia Hindú'],['Rancho El Capiri','Paso del Águila','ISSSTECALI','Encinos','Centro'],['Frac. Hacienda Tecate (Rancho San Pablo)','Col. Maclovio Herrera'],['El Mirador','Clínica39','Hospital de Subzona del IMSS Centro','Col. Maclovio Herrera','Frac. Lomas de Santa Anita Parte Baja','El Escorial','Las Torres','Centro','El Mirador']]),('hongo','op_el_hongo',hsrc,[['Tecate','Col. Luis Echeverría','CERESO El Hongo'],['Col. Luis Echeverría','Ejido Jacumé'],['Tecate','La Rumorosa'],['Tecate','Valle de las Palmas'],['Tecate','El Gandul'],['Frac. Andalucía','Frac. Santa Anita']])]
for prefix,oid,sid,rows in lists:
    for n,places in enumerate(rows,1):
        rid=f'tec_{prefix}_{n}'
        typ='rural_bus' if prefix=='hongo' and n in [1,2,3,4,5] or prefix=='valle' and n in [1,2] else 'local_bus'
        route(rid,'Ruta'+str(n)+' — '+'–'.join(places),oid,typ,['Tecate'],[sid],origin=places[0],dest=places[-1],source_route_id=str(n),notes='Operator-published grouping; exact stopping pattern, calendar, current departures/frequency, fares and travel times not published. Listed waypoints are communities/landmarks, not invented formal bus stops.')
        sl=[]
        for i,name in enumerate(places,1):
            stid=f'{rid}_named_{i}';stop(stid,name,[sid],location_type='locality_or_landmark_unlocated',notes='Named in operator route list; not positioned at a city centroid or asserted to be a formal stop.');sl.append(dict(stop_id=stid,sequence=i,is_timepoint=False))
        pattern(rid+'_named_itinerary',rid,[sid],stops=sl,direction='advertised_order_return_unknown',notes='Text itinerary only; no fictional route line.')
    kmlname=prefix+'.kml';mid='1k7QjmGTZ3vVnYHHbd7KA52peEmCGXemO' if prefix=='valle' else '1eOorLSJ5o2GIiKXU_dHYqhAo7qld7P6R'
    msrc=source('src_'+prefix+'_public_map',f'https://www.google.com/maps/d/viewer?mid={mid}',prefix.title()+' operator-linked public My Maps routes',kmlname,rights='Operator-linked public map with explicit public KML export. No general open-data license stated; route trace source rights remain with creator. No basemap imagery or Google software redistributed.',notes='Fetched public KML export linked from operator site. Only2 map folders exist; no claim these are the whole network.',retrieval_url=f'https://www.google.com/maps/d/kml?mid={mid}&forcekml=1')
    tree=E.parse(CACHE/kmlname).getroot()
    for ni,fold in enumerate(tree.findall('.//k:Folder',NS),1):
        # Hongo map route2 traverses La Rumorosa, while webpage labels La Rumorosa route3.
        actual=ni if prefix=='valle' or ni==1 else 3
        rid=f'tec_{prefix}_{actual}'
        rr=next(q for q in B['routes'] if q['id']==rid);rr['source_ids'].append(msrc);rr['geometry_class']='source_vector'
        for ix,pm in enumerate(fold.findall('k:Placemark',NS),1):
            ln=pm.find('k:LineString/k:coordinates',NS);pt=pm.find('k:Point/k:coordinates',NS)
            if ln is not None:
                coords=[list(map(float,x.split(',')[:2])) for x in ln.text.split()]
                pattern(f'{rid}_public_map_full_circuit',rid,[msrc],direction='source_out_and_return_circuit_not_split',geom=dict(type='LineString',coordinates=coords),cls='source_vector',source_pattern_id=fold.findtext('k:name',namespaces=NS),geometry_confidence='medium',notes='Complete operator-linked trace includes both outward/return travel. Source map undated, no independent current-operation confirmation. Hongo map folder2 corresponds spatially to La Rumorosa but conflicts with webpage route numbering.' if prefix=='hongo' and ni==2 else 'Complete operator-linked out-and-return trace; retain both directional branches as supplied; no invented departure times.')
            if pt is not None:
                c=list(map(float,pt.text.split(',')[:2]));name=pm.findtext('k:name',namespaces=NS)
                stid=f'tec_{prefix}_public_boarding_{ix}'
                stop(stid,name,[msrc],c[0],c[1],'operator_public_map_point',location_type='operator_map_boarding_point',notes='Point supplied by operator-linked public map; platform/entrance not separately verified.')
        if prefix=='hongo' and ni==2:gap('gap_hongo_map_numbering','tec_hongo_3','Web list calls Tecate–La Rumorosa route3, public map labels trace Ruta2; list route2 is El Hongo–Jacumé.','Confirm map legend/version and current route numbering; source label retained as an alias.',[hsrc,msrc],status='conflict')
    gap('gap_'+prefix+'_roster',oid,'Operator lists'+str(len(rows))+' route groups but public map provides2 traces.'+(' Web header additionally claims12 routes.' if prefix=='hongo' else '')+' No dated schedules or fares found.','Obtain current complete route/branch roster, digital derroteros, both-direction stops/calendar/times/fares, accessibility and reuse license.',[sid,msrc])

# ----- Ruta13 corridor identities and payment system. -----
rsrc=source('src_ruta13_primary','https://ruta-13.com/','Ruta13 / BajaPass corridor and payment information','ruta13.html',notes='Two corridor maps (raster embedded in SVG) visually inspected. Card purchase/reload desk hours are not departure schedules.')
source('src_ruta13_map','https://ruta-13.com/corredor13.svg','Corredor Agua Caliente map','corredor13.svg',notes='Map labels endpoints Centro and Parque Esperanto; no coordinate data or effective date. Source map not redistributed.')
source('src_ruta13_tecate_map','https://ruta-13.com/corredortecate.svg','Corredor Tecate Villa del Campo–Andalucía map','corredortecate.svg',notes='Visually read geographic raster. Villa del Campo is on Tijuana side of municipal boundary; map spans to Andalucía in Tecate.')
operator('op_ruta13_brand','Ruta13 / Corredor Agua Caliente (operating concession entity unresolved)',rsrc,operator_identity_status='brand_only')
rr=next(q for q in B['routes'] if q['id']=='tj_anclp')
rr.update(name='Ruta13 — Corredor Agua Caliente, Centro–Parque Esperanto',operator_id='op_ruta13_brand',origin='Centro',destination='Parque Esperanto',source_ids=[rsrc,'src_ruta13_map','src_pasajero_anclp'],service_status='published_service_currentness_unconfirmed',notes='Primary map shows Parque Esperanto endpoint; catalog calls it El Centro–La Presa. Same corridor; exact stop/extension status and last boarding location require confirmation. Primary payment methods cash, BajaPass general/preferente, QR via STOPBUS. Card office/Oxxo hours are not bus departures.',payment_method='cash; BajaPass card; STOPBUS QR',geometry_class='unknown')
route('tec_ruta13_corridor','Corredor Tecate — Villa del Campo–Andalucía','op_el_hongo','regional_bus',['Tijuana','Tecate'],[rsrc,'src_ruta13_tecate_map'],origin='Villa del Campo',dest='Andalucía',notes='Operator-branded corridor on Ruta13/BajaPass site; El Hongo logo present. Operating concession attribution needs confirmation. Public map shows route via Paso del Águila and Tecate; boarding positions, fares and departures not published.',payment_method='cash; BajaPass; STOPBUS QR')
gap('gap_ruta13_current_endpoint','tj_anclp','Primary corridor map labels Parque Esperanto; older catalog route title saysLa Presa. Exact stop positions and direction-specific schedule not found.','Obtain current stop list, endpoint platforms and dated frequency bands; digitize independently only with defensible geographic control points.',[rsrc,'src_ruta13_map','src_pasajero_anclp'],status='conflict')

# ----- Rosarito2023 draft: finite source inventory, explicitly historical. -----
ros='https://implanplayasderosarito.gob.mx/wp-content/uploads/2023/12/PPMU-ZR_2023_borrador-final_18AGO2023-v12.pdf'
rosrc=source('src_rosarito_2023_table38',ros,'Rosarito PPMU ZR2023 draft, tables38–39','rosarito.pdf',date='2023-08-18',kind='historical_planning',notes='PDF page75, printed76. Explicit BORRADOR. Tables contain14 local bus patterns and7 shared taxi variants; narrative18-route total uses incompatible counting. Fare paragraph cites2017 and is not a current fare. No full GIS geometry supplied in document.')
vop='op_v_municipio';aop='op_amaro';yop='op_ros_taxis_amarillos';gop='op_ros_taxis_verdes'
operator(vop,'Transporte Urbano y Suburbano del V Municipio S.A. de C.V.',rosrc)
operator(aop,'Transportes Urbanos Suburbanos y Personal para la Industria de B.C., Amaro S.A. de C.V.',rosrc)
operator(yop,'Taxis Amarillos — Rosarito–Tijuana gremios unresolved',rosrc)
operator(gop,'Taxis Verdes — Rosarito–Tijuana gremios unresolved',rosrc)
rows={vop:['Colonia Aztlán–Los Volcanes','Colonia Colinas de Rosarito–Ampliación Plan Libertador–Real de Rosarito (Blvd. Guerrero)','Colonia Colinas de Rosarito–Baja Wood–Colinas del Sol–Los Ramos–Real de Rosarito (Blvd. Guerrero)','Colonia Colinas de Rosarito–C4–Real de Rosarito–Centro–Periferia','Colonia Constitución–Primo Tapia','Colonia Real de Rosarito–Los Ramos–Ampliación Plan Libertador–Primo Tapia'],aop:['Aztlán–Fracc. Lomas de Rosarito–La Mina–Puesta del Sol–Volcanes','Colonia Mazatlán–Rosarito Centro–Colonia Aztlán–Colonia Constitución–Puente Machado–Centro','Fracc. Caracoles–Misión del Mar I y II–Plan Libertador–Fracc. Los Ramos–Fracc. Bonilla','Plan Libertador–Lomas Altas–Ejido Morelos (por Constitución y Lucio Blanco)','Plan Libertador–Zona Industrial–Lucio Blanco–Constitución3ra Secc.–Zona Centro','Popotla–Aztlán (por Blvd. Guerrero)–Zona Industrial SHARP','Popotla–Rosarito–Aztlán–Lomas de San Antonio','Zona Industrial–Lucio Blanco–Centro']}
for oid,names in rows.items():
    for n,name in enumerate(names,1):
        rid='ros_'+('vmunicipio' if oid==vop else 'amaro')+'_'+str(n)
        route(rid,name,oid,'local_bus',['Playas de Rosarito'],[rosrc],status='historically_documented',notes='Listed in2023 draft from IMOS planning layers; current2026 service unresolved. Amaro has mixed industrial work but this table explicitly identifies these as public routes. No employee-only service invented.',source_route_id='table38_row'+str(n),livery='Amarillo y blanco' if oid==vop else 'Blanco franja roja',status_as_of='2023',geometry_class='unknown')
        pattern(rid+'_listed',rid,[rosrc],direction='unspecified',notes='Text derrotero only; full shape/stops/time/fare not obtained.')
for oid,variants in [(yop,['1','1 alternativa por Santa Fe','2 no oficial','2 oficial']),(gop,['1','1 alternativa por Santa Fe','2'])]:
    for n,var in enumerate(variants,1):
        rid='ros_taxi_'+('amarillo' if oid==yop else 'verde')+'_'+str(n)
        route(rid,('Taxis Amarillos' if oid==yop else 'Taxis Verdes')+' — Ruta'+var,oid,'shared_taxi',['Playas de Rosarito','Tijuana'],[rosrc],origin='Playas de Rosarito',dest='Tijuana; actual terminus varies',status='historically_documented',notes='Table39 direction/stop pattern unspecified. Variant retained as source pattern; may overlap a Pasajero record and is not proof of a new distinct2026 route.',source_route_id=var,status_as_of='2023',possible_duplicate_scope='Pasajero Rosarito routes; reconciliation unresolved')
        pattern(rid+'_listed',rid,[rosrc],direction='unspecified',notes='Branch identity retained, no fabricated straight-line road shape.')
gap('gap_rosarito_draft_reconciliation','Playas de Rosarito local/shared networks','2023 draft narrative states18routes; table38 lists14 bus patterns and table39 lists7 taxi patterns.2025 municipal plan mentions6 V Municipio routes;2026 reporting describes suspensions and planned additions. Full current denominator unknown.','Obtain current IMOS registry with branch/permit status, distinguish local bus routes from taxi alternatives, digitize current derroteros and obtain fares/calendar.',[rosrc],status='conflict')

# ----- Metropolitan primary planning additions and reconciliations. -----
metro_url='https://www.bajacalifornia.gob.mx/Documentos/coplade/consulta-publica/Programa%20Metropolitano%20de%20Tijuana%2C%20B.C.%20versi%C3%B3n%20Consulta%20P%C3%BAblica.pdf'
msrc=source('src_metro_2023_tables',metro_url,'Programa Metropolitano consultation draft, tables62–65','metropolitano.pdf',kind='historical_planning',notes='PDF pages124–127; printed123–126. IMPLAN2023 source tables; consultation draft. Regional roster and demand operators are discovery evidence, not current booking confirmation.')
sub=next(x for x in B['operators'] if x['id']=='op_suburbaja');sub.update(name='Autotransportes Misioneros de la Baja S.A. de C.V. / Suburbaja',source_ids=sub['source_ids']+[msrc])
for rr in B['routes']:
    if rr['operator_id']=='op_suburbaja':rr['source_ids'].append(msrc)
route('metro_florido_uabc_palmas','El Florido–UABC Valle de las Palmas',vop,'regional_bus',['Tijuana','Playas de Rosarito'],[msrc],origin='El Florido',dest='UABC Valle de las Palmas',status='historically_documented',notes='Table62 assigns metropolitan coverageRosarito–Tijuana; actual campus/route municipal overlay needs current INEGI check. Public microbus attributed to V Municipio, not restricted to students. Source2023, current operation unresolved.',historical_geography='Table62: Playas de Rosarito–Tijuana')
# Existing catalog El Centro–Villa del Campo (El Hongo) matches a named primary operator.
rr=next(q for q in B['routes'] if q['id']=='tj_arcbcv')
rr.update(operator_id='op_el_hongo',source_ids=rr['source_ids']+[msrc],notes=rr['notes']+' Metropolitan table62 identifies El Hongo as Villa del Campo1ra/2da–Carretera Libre Tijuana–Tecate operator; exact correspondence remains a reconciliation lead.')
for oid,name,service in [('op_uber','Uber México Technology & Software, S.A. de C.V.','Uber'),('op_didi','Didi Mobility México, S.A. de C.V.','DiDi')]:
    operator(oid,name,msrc)
    route('metro_demand_'+service.lower(),service+' — metropolitan on-demand service',oid,'on_demand',['Tijuana','Tecate','Playas de Rosarito'],[msrc],status='historically_documented',notes='Table65 lists registered operators in2023. No fixed route, invented rank or polygon. Live app pickup permissions/availability, fares, accessibility and2026 coverage not independently queried.',service_zone='metropolitan municipalities named in source; precise coverage unknown')
gap('gap_metro_coach_rows','Metropolitan coach table63','ABC Plus, ACN, Águila/Eco Baja Tours, Chihuahuenses, Elite and TIM Premier routes listed in2023 primary planning table. Dynamic2026 schedules and distinct through journeys need coach-team reconciliation.','Reconcile table63 Tijuana–Tecate/Tijuana–Rosarito/Tecate–Rosarito listings with operator terminals and both-direction booking results.',[msrc])

# ----- Expanded second-pass operator timetables and2026 operating notices. -----
subsite=source('src_suburbaja_branded_site','https://sites.google.com/view/suburbaja/amb','Suburbaja-branded Google Sites service directory',kind='operator_branded_site',notes='Brand/authorship not independently authenticated. Site links current-sounding destinations but timing images include an explicit2020 timetable and pandemic contingencies. All old image times below are historical reference, not advice forNovember2026.')
subterm=source('src_suburbaja_terminal_maps','https://sites.google.com/view/suburbaja/ubicaciones','Suburbaja-branded five terminal/address map embeds','suburbaja_terminals.html',kind='operator_branded_site',notes='Five named terminals. Coordinates are embedded map view centers, approximate address locations rather than certified platforms; terminal office hours never treated as departures.')
termdata=[('tijuana','Suburbaja Tijuana Centro','Calle Benito Juárez2da8233, Centro, Tijuana',-117.035558,32.535482,'Tijuana'),('tecate','Suburbaja Tecate','Av. Benito Juárez272, Primera Sección, Tecate',-116.624784,32.573721,'Tecate'),('hongo','Suburbaja El Hongo','Benito Juárez, Col. Luis Echeverría Álvarez',-116.306607,32.511830,'Tecate'),('ensenada_central','Central de Autobuses ABC Ensenada','Av. Riveroll1015, Ensenada',-116.619340,31.872084,'Ensenada'),('ensenada_sexta','ABC Plus Calle Sexta Ensenada','Calle Sexta575, Zona Centro, Ensenada',-116.620984,31.869179,'Ensenada')]
for key,name,addr,lon,lat,mun in termdata:stop('suburbaja_terminal_'+key,name,[subterm],lon,lat,'published_address_map_center_approximate',location_type='terminal',municipality=mun,boarding=addr,notes='Approximate map center from source embed. Confirm entrance/platform and that terminal remains open before travel; do not confuse nearby operators/terminal buildings.')
airport_src=source('src_suburbaja_airport_2026','https://verazinforma.com/suburbaja-anuncia-nueva-ruta-directa-entre-el-aeropuerto-de-tijuana-y-tecate/','Suburbaja airport–Tecate announcement','suburbaja_airport.html',date='2026-02-19',kind='reported',rights='Veraz Informa copyright. Facts summarized; no article/photo redistributed.',notes='Underlying article opened and reproduced operator timetable image visually inspected. No days-of-week, effective end date, fare or intermediate stop commitment stated.')
airport_img=source('src_suburbaja_airport_graphic','https://verazinforma.com/wp-content/uploads/2026/02/suburbaja-salidad-llegadas-aeropuerto-tijuana-tecate-veraz-informa-central-baja-california.jpg','Suburbaja-branded airport departure graphic reproduced byVeraz','suburbaja_airport_timetable.jpg',date='2026-02-19',kind='reported_operator_timetable',notes='Visually inspected original graphic: Tecate05:20,13:30,19:30; airport08:00,15:00,21:00. Source does not state daily operation or running time.')
rr=next(q for q in B['routes'] if q['id']=='tj_agatae')
rr['source_ids'] += [airport_src,airport_img]
rr.update(schedule_summary='Reported Feb19,2026 timetable: Tecate→TIJ05:20,13:30,19:30; TIJ→Tecate08:00,15:00,21:00. Service days/current validity unknown; reconfirm.',schedule_evidence_type='reported',notes=rr['notes']+' Six direction-specific times recovered from reproduced operator graphic. No daily-service assumption. Airport boarding platform not confirmed.')
for direct,times in [('Tecate_to_TIJ',['05:20','13:30','19:30']),('TIJ_to_Tecate',['08:00','15:00','21:00'])]:
    pid='suburbaja_airport_'+direct
    pattern(pid,rr['id'],[airport_src,airport_img],direction=direct,notes='Departure direction published; full road itinerary, terminal-side pickup point and service calendar unresolved.')
    for tm in times:B['schedules'].append(dict(id='suburbaja_airport_dep_'+direct+'_'+tm.replace(':',''),route_id=rr['id'],pattern_id=pid,day_type='unspecified',departure_time=tm+':00',timezone='America/Tijuana',evidence_type='reported',source_ids=[airport_src,airport_img],status='published_report_currentness_unconfirmed',valid_from=None,notes='Report datedFeb19,2026; no days-of-week/season/current validity specified. Do not infer daily departures.'))
gap('gap_suburbaja_airport_calendar',rr['id'],'Operator graphic establishes six clock times but no operating day calendar, current November validity, fare, trip duration, intermediate boarding or exact airport curb.','Confirm all six trips for representative weekdays/weekend and holidays directly through public operator booking/dated notice.',[airport_src,airport_img])

hist_sids={}
for key,path,title in [('toll','corridas-vìa-autopista','Tijuana–Tecate vía autopista'),('free','corridas-vìa-carr-libre-tijuana-tecate','Tijuana–Tecate vía libre andTecate–El Hongo'),('ensenada','corridas-vìa-corta-ensenada','Tecate–Ensenada vía corta')]:
    hist_sids[key]=source('src_suburbaja_historical_'+key,'https://sites.google.com/view/suburbaja/servicio/'+path,'Historical Suburbaja-branded timetable: '+title,'suburbaja_'+('toll' if key=='toll' else 'free' if key=='free' else 'ensenada')+'_0.jpg',date='2020-10-05' if key=='toll' else None,kind='historical_timetable',notes='Visually inspected. Toll image explicitly effectiveOctober5,2020; other images carry pandemic-contingency warning without date. Not usable as currentNovember2026 timetable. Full images not redistributed.')
for rid,key in [('tj_agactc','toll'),('tj_agact','free')]:
    rr=next(q for q in B['routes'] if q['id']==rid);rr['source_ids'].append(hist_sids[key]);rr['historical_timetable_available']=True
route('suburbaja_tecate_hongo','Suburbaja — Tecate–El Hongo','op_suburbaja','regional_bus',['Tecate'],[hist_sids['free'],subsite],origin='Tecate',dest='El Hongo',status='historically_documented',notes='Distinct named pair on pandemic-era image. Relationship to Tijuana–Tecate–El Hongo through service/branch unresolved. Current2026 operation and timetable not established.',possible_duplicate_scope='tj_agact through-service/short-turn relationship unresolved')
route('suburbaja_tecate_ensenada','Suburbaja — Tecate–Ensenada vía corta','op_suburbaja','regional_bus',['Tecate','Ensenada'],[hist_sids['ensenada'],subsite],origin='Tecate',dest='Ensenada',status='historically_documented',notes='Both-direction timetable image recovered from branded site, undated with pandemic warning. No2026 operator verification. Full intermediate valley stopping pattern unknown.')
historic=[('tj_agactc','toll','Tijuana_to_Tecate',['05:00','09:30','11:50','15:30'],'suburbaja_terminal_tijuana','suburbaja_terminal_tecate'),('tj_agactc','toll','Tecate_to_Tijuana',['06:50','09:30','12:30','14:10'],'suburbaja_terminal_tecate','suburbaja_terminal_tijuana'),('tj_agact','free','Tecate_to_Tijuana',['05:00','07:00','09:00','11:00','13:00','15:00','17:00','19:00','21:00'],'suburbaja_terminal_tecate','suburbaja_terminal_tijuana'),('tj_agact','free','Tijuana_to_Tecate',['05:00','07:00','09:00','11:00','13:00','15:00','17:00','19:00','21:00'],'suburbaja_terminal_tijuana','suburbaja_terminal_tecate'),('suburbaja_tecate_hongo','free','Tecate_to_El_Hongo',[f'{i:02d}:00' for i in range(7,22)],'suburbaja_terminal_tecate','suburbaja_terminal_hongo'),('suburbaja_tecate_hongo','free','El_Hongo_to_Tecate',[f'{i:02d}:00' for i in range(6,21)],'suburbaja_terminal_hongo','suburbaja_terminal_tecate'),('suburbaja_tecate_ensenada','ensenada','Tecate_to_Ensenada',['07:00','13:00','20:00'],'suburbaja_terminal_tecate','suburbaja_terminal_ensenada_central'),('suburbaja_tecate_ensenada','ensenada','Ensenada_to_Tecate',['07:00','13:00','18:45'],'suburbaja_terminal_ensenada_central','suburbaja_terminal_tecate')]
for rid,key,direct,times,first,last in historic:
    pid=rid+'_historical_'+direct
    pattern(pid,rid,[hist_sids[key],subterm],direction=direct,stops=[dict(stop_id=first,sequence=1,is_timepoint=True),dict(stop_id=last,sequence=2,is_timepoint=True)],service_status='historical_pattern_currentness_unconfirmed',notes='Only independently identified approximate terminals mapped; no straight-line road route. Historical time table is not current travel advice. Ensenada arrival terminal choice betweenCentral/Sexta not established; both recorded separately.')
    for tm in times:B['schedules'].append(dict(id=pid+'_'+tm.replace(':',''),route_id=rid,pattern_id=pid,day_type='unspecified',departure_time=tm+':00',timezone='America/Tijuana',evidence_type='published_timetable',source_ids=[hist_sids[key]],status='historical_only_do_not_use_for_current_travel',valid_from='2020-10-05' if key=='toll' else None,notes='Pandemic-era notice. No demonstrated2026 applicability. Toll05:00 Tijuana departure specificallyviaVíaRápida.'))
gap('gap_suburbaja_historical_timetables','Suburbaja toll/free/El Hongo/Ensenada','Current live Google Sites pages expose pandemic-era timetable images; toll explicitly effectiveOct5,2020. Retrieval now does not make clock times current. Terminal status/EnsenadaCentral versusSexta trip assignment also unknown.','Obtain current dated timetables, both-direction calendars, stopping patterns, fares and duration; keep historic rows excluded from passenger current timetable summaries.',list(hist_sids.values()),status='conflict')

alt=source('src_altisa_imos_report_2026','https://bcdirecto.com/2026/05/imos-garantiza-operacion-ordenada-de-servicios-de-transporte-en-tijuana/','IMOS-attributed May2026 Tijuana route/operator clarification','altisa2026.html',date='2026-05-25',kind='reported',rights='BC Directo retains article rights; factual summary only.',notes='Underlying full article read. Press-release reproduction attributed toIMOS; not independent field observation. It differentiates public AltisaDelicias–5y10 from FernandoAmilpaDel28 Centro–CECyTE route.')
operator('op_altisa','ALTISA (operating legal entity not verified)',alt,operator_identity_status='published_brand')
operator('op_fernando_amilpa_28','Unión de Taxis La Gloria Fernando Amilpa Delegación28',alt)
for rid,name,oid,mode,places,col in [('tj_altisa_delicias_5y10','Delicias–5y10','op_altisa','local_bus',['Delicias','UrbiVilla del PradoI','Ampliación Ejido Lázaro Cárdenas','Barcelona Residencial','5y10'],'Blanco y naranja'),('tj_amilpa28_cecyte_centro','Centro–La Gloria–El Tecolote–CECyTE Ejido Lázaro Cárdenas','op_fernando_amilpa_28','shared_taxi',['Centro','La Gloria','El Tecolote','CECyTE Ejido Lázaro Cárdenas'],'Blanco con línea amarilla')]:
    route(rid,name,oid,mode,['Tijuana'],[alt],origin=places[0],dest=places[-1],status='reported_current_unconfirmed',status_as_of='2026-05-25',livery=col,notes='IMOS-attributed operating description publishedMay2026. General public route; no student-only eligibility stated. Timing/fare/geometry unknown. Match against aliases in catalog before treating as a distinct route family.',possible_duplicate_scope='Tijuana independent catalog aliases; precise registry match unknown')
    sl=[]
    for i,n in enumerate(places,1):
        sid=rid+'_named_'+str(i);stop(sid,n,[alt],location_type='locality_or_landmark_unlocated');sl.append(dict(stop_id=sid,sequence=i,is_timepoint=False))
    pattern(rid+'_reported_itinerary',rid,[alt],stops=sl,direction='source_advertised_order',notes='Text itinerary retained, no unsupported road line or opposite-direction assumption.')
sf=source('src_santafe_agreement_2026','https://www.sandiegored.com/noticia/imos-y-transportistas-logran-acuerdo-para-mejorar-movilidad-en-santa-fe/','IMOS-attributed April2026 SantaFe–Rosarito operating agreement','santafe2026.html',date='2026-04-29',kind='reported',rights='San DiegoRed copyright; factual summary only.',notes='MorelosRosarito→InstitutoKolbeSantaFe route/operator specified. Requested TaxisSantaFe local route not proof of new authorized active service.')
operator('op_fernando_amilpa_15','Sindicato Nacional de Trabajadores de Autotransportes y Conexos Fernando Amilpa, Delegación15',sf)
rr=next(q for q in B['routes'] if q['id']=='tj_tbfaagr');rr.update(operator_id='op_fernando_amilpa_15',source_ids=rr['source_ids']+[sf],origin='Colonia Morelos, Playas de Rosarito',destination='Instituto Kolbe, SantaFe, Tijuana',notes='Catalog route corresponds to Morelos–SantaFe corridor inApril2026 IMOS-attributed agreement. Fleet/permit identity match remains to be confirmed. Named roads: LázaroCárdenas,JoséMaríaMorelos,VicenteGuerrero,AlfredoBonfil,BenitoJuárez,MEX1libre,rampaQuetzalcóatl,Cuauhtémoc,Popocatépetl,PórticosSanAntonio,Blvd.ElRosario. Current departures/fare not verified.')
gap('gap_santafe_local_request','TaxisSantaFe local El Teco–La Gloria–fábrica de aluminios–Plaza Montaña','April2026 report says local route application would be presented, without confirmation or complete endpoints.','Check subsequent IMOS concession/operating notice; do not convert application into active new service.',[sf],status='proposed')
ros2025=source('src_rosarito_plan2025_historical_transport','https://www.rosarito.gob.mx/archivo_nuevo/2025-03/plan-municipal-po-2025-2027.pdf','Rosarito2025–2027 municipal plan transport baseline','rosarito2025.pdf',date='2025-02-28',kind='historical_planning',notes='PDF page144, printedplan134/POE252. Passage explicitly citesPMDU2015–2035 historical routes:8Amaro,4TransportesUrbanosSuburbanosRosarito,6VMunicipio;20-route headline not reconciled with four numbered entries. Do not date underlying services2025 merely because plan publishedthen.')
operator('op_transportes_rosarito_roster_unresolved','Transportes Urbanos y Suburbanos de Playas de Rosarito (identity unresolved)',ros2025)
route('ros_santaanita_centrocivico_roster_group','Historical roster group: SantaAnita–CentroCívico,4 unnamed routes','op_transportes_rosarito_roster_unresolved','local_bus',['Playas de Rosarito'],[ros2025],origin='SantaAnita (exact locality unresolved)',dest='CentroCívico Playas de Rosarito',status='historically_documented',notes='Municipal plan historical baseline describes4routes but supplies no route IDs/branches. One unresolved roster group retained, not four fabricated services. Exact contemporary geography and current operation unresolved.',record_kind='unresolved_roster_group',known_unnamed_pattern_count=4)
gap('gap_rosarito_unnamed_four','Rosarito historical operator roster','2025 plan cites2015–2035 baseline4unnamed SantaAnita–CentroCívico routes and unreconciled20-route total. No safe current branch identities.','Recover underlying old roster and current IMOS registry, identify four branches and overlap withVMunicipio/Amaro andsource2023.',[ros2025],status='conflict')

# ----- Discovery/status ledger and a second pass, with no false absence claims. -----
source('src_rosarito_change_2026','https://www.elimparcial.com/tij/rosarito/2026/01/08/expansion-del-transporte-publico-en-rosarito-sujeta-a-mejoras-en-infraestructura/','Rosarito2026 route expansion and suspensions report','rosarito_change.html',date='2026-01-09',kind='reported',rights='Copyright El Imparcial; factual summary only, article not redistributed.',notes='Displayed dateJan9 differs from URLJan8. IMOS says two new routes under study; road condition suspensions. No new route identity/operation confirmation; no active new lines created.')
source('src_tecate_pilot_2026','https://ndtnoticiasdetijuana.com/ruta-piloto-de-cerro-azul/','Tecate Cerro Azul pilot extension reported June2026','tecate_pilot.html',date='2026-06-18',kind='reported',rights='Publisher copyright; factual summary only.',status='opened_full_content',notes='Opened underlying article. Cafetalera→Cerro Azul→Encinos→Villas Campestre in one direction. Pilot throughJune/July; return service requested, not confirmed. November operation unresolved.')
operator('op_cerro_azul_pilot_unknown','Cerro Azul pilot concessionaire — identity unresolved','src_tecate_pilot_2026',operator_identity_status='unresolved')
rr=route('tec_cerro_azul_pilot','Ruta piloto Cafetalera–Cerro Azul–Encinos–Villas Campestre','op_cerro_azul_pilot_unknown','rural_bus',['Tecate'],['src_tecate_pilot_2026'],origin='Cafetalera',dest='Villas Campestre',status='historically_documented',status_as_of='2026-06-18',notes='June18 report describes one-way pilot operating throughJune/July. Reverse-direction route was a passenger request; no return pattern invented. Continued service inNovember not established.')
pilotst=[]
for i,n in enumerate(['Cafetalera','Cerro Azul','Encinos','Villas Campestre'],1):
    sid='tec_cerro_azul_pilot_named_'+str(i);stop(sid,n,['src_tecate_pilot_2026'],location_type='locality_or_landmark_unlocated');pilotst.append(dict(stop_id=sid,sequence=i,is_timepoint=False))
pattern('tec_cerro_azul_pilot_reported_order',rr['id'],['src_tecate_pilot_2026'],stops=pilotst,direction='reported_one_way_Cafetalera_to_Villas_Campestre',notes='Reverse service requested, not established; timing/fare/geometry unknown.')
gap('gap_tecate_cerro_azul_pilot','Nueva Colonia Hindú / Cerro Azul','June2026 reported pilot continuation throughJuly; no November operator schedule or definitive status established. May overlap VallePalmas Ruta2.','Verify municipal/IMOS subsequent operating notice and distinguish pilot from existing concession.',[vsrc,'src_tecate_pilot_2026'])
gap('gap_implan_gis','Tijuana/Rosarito IMPLAN GIS','Catalog page opens but maps17/18 point to legacy http://fcarquitectosurb.ddns.net:8080/geoexplorer/ host. BothHTTP/HTTPS attempts fail DNS resolution. Public current vector endpoint/redistribution license not established.','Obtain current public WFS/vector download for bus/shared taxi layers and dates/rights.','src_implan_catalog'.split(),status='source_inaccessible')
source('src_implan_catalog','https://implan.tijuana.gob.mx/mapasconsulta.aspx','Tijuana IMPLAN map catalog','implan.html',notes='HTML checked. Transport map18 and taxis Tijuana–Rosarito map17 use legacy external GeoExplorer host; JS empty render not treated as no data.')
gap('gap_osm_north_discovery','Northern OSM transport search','Overpass primary host returned406/502; two alternate global hosts timed out. Tiny OSM map extracts recovered SITT T101/T102/A405 and MTS894, no exhaustive Mexican route roster established.','Repeat state-area Overpass query when available; recover and reconcile all licensed relations with operating evidence.',['src_osm_rel_8903261','src_osm_rel_8903260','src_osm_rel_8903262'])
gap('gap_tijuana_roster','Tijuana local buses/shared taxis/calafias','135 catalog records are a discovery inventory; statewide534 dated benchmark cannot serve as Tijuana denominator. Operator identities, branches/night patterns and duplicate families need route-registry matching.','Acquire IMOS current roster, concessions and branch IDs; compare all catalog aliases/liveries, route geometry and temporal patterns.',['src_pasajero_catalog','src_implan_catalog'])

for r in B['routes']:
    if not any(e['entity_id']==r['id'] for e in B['field_evidence']):
        B['field_evidence'].append(dict(id='ev_'+r['id']+'_primary',entity_type='route',entity_id=r['id'],field_group='identity; named itinerary; operating status limitations',source_ids=r['source_ids'],evidence_type='historical_document' if r['service_status']=='historically_documented' else 'published' if r['service_status']!='unresolved' else 'unresolved',retrieved_at=DATE,interpretation='Publication checked. Current operation, timings, access and geometry confidence are independent dimensions.'))
for p in B['patterns']:
    if p.get('geometry'):B['field_evidence'].append(dict(id='ev_'+p['id']+'_geometry',entity_type='pattern',entity_id=p['id'],field_group='source vector geometry; direction limitations',source_ids=p['source_ids'],evidence_type='source_vector',retrieved_at=DATE,interpretation=p.get('notes','')))
for mun in ['Tijuana','Tecate','Playas de Rosarito']:
    for mode in ['local_bus','trunk_bus','shared_taxi','calafia','rural_bus','regional_bus','on_demand']:
        rr=[r for r in B['routes'] if mun in r['municipalities'] and r['mode']==mode]
        ids={r['id'] for r in rr};pats=[p for p in B['patterns'] if p['route_id'] in ids]
        B['coverage'].append(dict(municipality=mun,mode=mode,status='found' if rr else 'unresolved',known_source_records=len(rr),routes_with_shape=len({p['route_id'] for p in pats if p.get('geometry')}),routes_with_timing=len({s['route_id'] for s in B['schedules'] if s['route_id'] in ids and s.get('status')!='conflicting_secondary_report'}),routes_with_fares=len({s['route_id'] for s in B['fares'] if s['route_id'] in ids}),source_ids=sorted({s for r in rr for s in r['source_ids']}),checked_at=DATE,denominator=None,notes='Counts are source records; historical/uncertain/possible duplicate families included. No exhaustive or active-operation count asserted. Second pass checked primary operators, planning rosters, recent change reports, OSM and feed discovery.'))

B['metadata'].update(second_pass_completed_for_assigned_scope=True,redistribution='Do not package cache/. Operator-linked map trace extracts retain unspecified creator rights. OSM subset ODbL. Derived factual text has no blanket source relicensing.',counts={k:len(v) for k,v in B.items() if isinstance(v,list)})
(HERE/'bundle.json').write_text(json.dumps(B,ensure_ascii=False,indent=2))
print(json.dumps(B['metadata']['counts']))
print('line patterns',sum(bool(p.get('geometry')) for p in B['patterns']))
