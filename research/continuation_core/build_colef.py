#!/usr/bin/env python3
"""Extract all currently listed COLEF institutional bus pages and linked map facts.

Student use is separately evidenced; unrestricted public boarding is not claimed.
Exact published linework is not a navigated track or operating observation.
"""
import json,hashlib,re
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from bs4 import BeautifulSoup
from lxml import etree
from pyproj import Geod,Transformer
from shapely.geometry import LineString,Point
from shapely.ops import transform
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2] if HERE.parent.name=='checkpoints' else HERE.parents[1];C=HERE/'cache';NS={'k':'http://www.opengis.net/kml/2.2'}
b={k:[] for k in ['operators','routes','patterns','stops','pattern_stops','schedules','stop_times','service_calendars','sources','gaps','coverage','source_route_records']}
RIGHTS='Publisher and underlying map provider retain their rights; attributed route, coordinate and timetable facts only. No website code, API keys, logos, basemap tiles, complete map creative styling or raw KML assets redistributed. No blanket open-data license located.'
def clean(s):return ' '.join(s.split())
def source(sid,file,url,title,notes='',pub=None):
 p=C/file;b['sources'].append(dict(id=sid,url=url,title=title,publisher='El Colegio de la Frontera Norte; operator-linked public map',retrieved_at=datetime.fromtimestamp(p.stat().st_mtime,ZoneInfo('America/Los_Angeles')).isoformat(),publication_date=pub,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),source_type='operator_published',rights=RIGHTS,notes=notes));return sid
H=source('cc_src_colef_home','colef_home.html','https://transporte.colef.mx/','COLEF public institutional bus directory','All11 currently listed route-detail links read. This is institutional transport; homepage itself says ordinary public transport does not reach the campus. Current admission, dates, holidays and fares are not established by the list.')
POL='cc_src_colef_student_use';VIS='cc_src_colef_visiting_rules'
b['sources'] += [dict(id=POL,url='https://www.colef.mx/covid19/wp-content/uploads/2022/10/Protocolo-Reincorporacion-Segura-28Oct22.pdf',title='COLEF2022 institutional protocol — staff AND student bus use',publisher='El Colegio de la Frontera Norte',retrieved_at='2026-11-02',publication_date='2022-10-28',source_type='primary_historical_institutional_policy',rights=RIGHTS,locator='PDF pages11–14',notes='Used only as evidence that institutional buses carry students as well as staff; old health rules are not presented as current boarding instructions or medical advice.'),dict(id=VIS,url='https://normateca.colef.mx/wp-content/uploads/2021/07/Lineamientos-de-Estancias-de-Investigadores-Visitantes-julio-2014-version-final.pdf',title='COLEF2014 approved visiting-academic benefits',publisher='El Colegio de la Frontera Norte',retrieved_at='2026-11-02',publication_date=None,publication_month='2014-06',source_type='primary_historical_institutional_policy',rights=RIGHTS,locator='PDF page5',notes='Transport is a benefit of an approved academic stay. This is not permission for ordinary visitor/tourist walk-up boarding; current procedure remains unverified.')]
b['operators'].append(dict(id='cc_op_colef',name='El Colegio de la Frontera Norte — institutional/student transport',agency_timezone='America/Tijuana',operator_identity_status='publishing institution; actual vehicle contractor unknown',source_ids=[H,POL,VIS]))
b['service_calendars'].append(dict(id='cc_colef_weekday_publication',name='COLEF published Monday–Friday; effective term and exceptions unknown',start_date=None,end_date=None,monday=True,tuesday=True,wednesday=True,thursday=True,friday=True,saturday=False,sunday=False,timezone='America/Tijuana',source_ids=[H],notes='Weekday wording is explicit on the live detail pages, but no operating term, public-holiday or school-closure exceptions are provided. Do not extrapolate a guaranteed next28day calendar.'))
families={
 'playas':('COLEF — Playas de Tijuana ↔ San Antonio del Mar','Playas de Tijuana','COLEF San Antonio del Mar',['Tijuana']),
 'refugio':('COLEF — El Refugio/UTT ↔ San Antonio del Mar','El Refugio / UTT','COLEF San Antonio del Mar',['Tijuana']),
 'uabc':('COLEF — San Antonio del Mar → UABC Bahía II','COLEF San Antonio del Mar','UABC campus Tijuana Bahía II',['Tijuana']),
 'centro':('COLEF — Pensión Centro ↔ San Antonio del Mar','Pensión Madero entre5ta y6ta, Centro','COLEF San Antonio del Mar',['Tijuana']),
 'rosarito_santafe':('COLEF — Pensión Centro ↔ Santa Fe ↔ Rosarito ↔ San Antonio del Mar','Pensión Centro viaSantaFe/Rosarito','COLEF San Antonio del Mar',['Tijuana','Playas de Rosarito'])}
which={4:'playas',10:'playas',16:'playas',22:'refugio',23:'refugio',11:'uabc',26:'centro',27:'centro',28:'centro',24:'rosarito_santafe',25:'rosarito_santafe'}
index={int(r['id']):r for r in json.loads((C/'colef_route_index.json').read_text())};maps={int(r['route_id']):r for r in json.loads((C/'colef_mymap_retrievals.json').read_text())}
for key,(name,origin,destination,muns) in families.items():
 b['routes'].append(dict(id='cc_colef_'+key,name=name,operator_id='cc_op_colef',mode='eligibility_bus',municipalities=muns,origin=origin,destination=destination,service_status='institutional_operator_publication_currentness_unconfirmed',eligibility='Institutional students/staff and approved academic visitors; exact current authorization/credential procedure unknown. General-public walk-up boarding is not established. Institutional student use is evidenced separately from the public timetable.',boarding='Use only the institution-published boarding location after confirming eligibility. Map markers are source references, not independently verified accessible platforms.',wheelchair_accessibility='unknown',source_ids=[H,POL,VIS],notes='Source-specific institutional/student service under the eligibility layer. University transport is not merged into ordinary public taxis or unrestricted city buses. Fare, current operating dates and assistance conditions unknown.'))
# Explicit HTML schedule-row to operator-map marker correspondence. Missing
# markers stay unlocated; old directions do not fill them by guessed snapping.
assignment={4:{2:'Inicio de ruta',3:'Destino'},10:{0:'Inicio de ruta',1:'Destino'},16:{0:'Inicio de ruta',1:'Destino'},23:{0:'Inicio de Ruta El Colegio de la Frontera Norte',1:'Destino'},22:{0:'Inicio de Ruta',1:'Destino. El Colegio de la Frontera Norte'},11:{0:'Inicio de ruta',1:'Destino'},27:{0:'Salida El Colegio de la Frontera Norte',1:'Llegada Pensión (Madero Entre 5ta y 6ta Centro)'},28:{0:'Salida El Colegio de la Frontera Norte',1:'Llegada Pensión (Madero Entre 5ta y 6ta Centro)'},25:{0:'Salida El Colegio de la Frontera Norte',1:'Parada Rosarito',2:'Parada Santa Fe',3:'Llegada Pensión (Madero Entre 5ta y 6ta Centro)'},26:{0:'Inicio de ruta',1:'Destino El Colegio de la Frontera Norte'},24:{0:'Inicio de ruta',1:'Parada Santa Fe',2:'Parada Rosarito',3:'Destino El Colegio de la Frontera Norte'}}
stops={};done_patterns={};audits=[];geod=Geod(ellps='WGS84');tx=Transformer.from_crs(4326,32611,always_xy=True).transform
for rid,row in index.items():
 sid=source('cc_src_colef_route_'+str(rid),f'colef_route_{rid}.html',row['url'],'COLEF published route detail '+str(rid),'Source clocks/stop order retained exactly; effective date and current exceptions unprovided.')
 msid=source('cc_src_colef_map_'+str(rid),f'colef_mymap_{rid}.kml',maps[rid]['url'],'COLEF linked public My Maps vector '+str(rid),'The public map is explicitly embedded on this route page. Published directions are retained as source vectors, not treated as measured bus tracks. Legacy network-link files are not the exported geometry.')
 soup=BeautifulSoup((C/f'colef_route_{rid}.html').read_text(),'html.parser');events=[]
 for table in soup.find_all('table'):
  heading=clean(table.find('tr').get_text(' ',strip=True)).lower()
  time_type='departure' if heading.startswith('salida') else 'arrival' if heading.startswith('llegada') else None
  if time_type is None:raise ValueError(('Unrecognized source timetable heading',rid,heading))
  for tr in table.find_all('tr')[1:]:
   cells=[clean(td.get_text(' ',strip=True)) for td in tr.find_all(['td','th'])]
   if len(cells)!=2:continue
   m=re.match(r'(\d\d:\d\d)',cells[0])
   if m:events.append(dict(name=cells[1],time=m.group(1)+':00',time_type=time_type))
 assert len(events)>=2,rid
 t=etree.parse(str(C/f'colef_mymap_{rid}.kml'));lines=t.xpath('//k:LineString/k:coordinates/text()',namespaces=NS);assert len(lines)==1
 coords=[[float(a) for a in word.split(',')[:2]] for word in lines[0].split()];assert all(-117.3<x<-116.6 and 32.2<y<32.7 for x,y in coords)
 pms=t.xpath('//k:Placemark[k:Point]',namespaces=NS);point_rows=[]
 for pm in pms:
  name=clean(pm.findtext('k:name',namespaces=NS));co=[float(v) for v in pm.findtext('k:Point/k:coordinates',namespaces=NS).strip().split(',')[:2]];point_rows.append(dict(name=name,coordinates=co))
 # Match exact custom marker labels after whitespace normalization. For route23
 # source wraps 'RutaEl' without a separator; explicitly normalize that spelling.
 candidates={p['name'].replace('RutaEl','Ruta El'):p for p in point_rows}
 ids=[];offsets=[];line=transform(tx,LineString(coords))
 for i,event in enumerate(events):
  label=assignment[rid].get(i);marker=candidates.get(label) if label else None
  if label and marker is None:raise ValueError((rid,label,list(candidates)))
  xy=marker['coordinates'] if marker else None
  key=clean(event['name']).lower()+'|'+(str(xy) if xy else 'unlocated')
  stopid='cc_colef_stop_'+hashlib.sha256(key.encode()).hexdigest()[:14]
  if stopid not in stops:stops[stopid]=dict(id=stopid,name=event['name'],lat=xy[1] if xy else None,lon=xy[0] if xy else None,stop_type='institutional_source_boarding_reference',municipalities=['Playas de Rosarito'] if 'Rosarito' in event['name'] else ['Tijuana'],timezone='America/Tijuana',source_ids=[sid,msid],location_precision='institution-published named map marker; street side/entrance/current boarding unverified' if marker else 'unlocated published named timepoint; absent from linked source map',notes='Source timetable row and matching named custom map marker linked explicitly; no coordinate guessed or snapped. Different published campus marker positions are retained separately rather than assumed the same bay.')
  else:stops[stopid]['source_ids']=list(dict.fromkeys(stops[stopid]['source_ids']+[sid,msid]))
  ids.append(stopid)
  if xy:offsets.append(dict(stop_id=stopid,distance_to_source_path_m=round(line.distance(transform(tx,Point(xy))),3)))
 pid='cc_colef_pattern_27_28' if rid in [27,28] else 'cc_colef_pattern_'+str(rid);routeid='cc_colef_'+which[rid]
 notes='Exact institution-linked vector; direction and named timetable are source-specific. Current term dates, exceptions, admission and precise boarding entrances unknown.'
 if rid in [4,16]:notes+=' PARTIAL SOURCE EXTENT: source map follows only the Corales–campus portion; two additional Playas schedule points are absent and remain unlocated. No missing pickup continuation is drawn.'
 if rid==4:notes+=' This map campus marker differs from other return-map campus markers; it is a source reference, not confirmation of the correct entrance.'
 if rid==26:notes+=' SOURCE CLOCK CONFLICT: homepage says08:30; this detail says08:15. Both retained; neither is certified as the current departure.'
 if pid not in done_patterns:
  pattern=dict(id=pid,route_id=routeid,direction=events[0]['name']+' → '+events[-1]['name'],geometry=dict(type='LineString',coordinates=coords),geometry_class='source_vector',geometry_confidence='exact publisher-linked directions vector; actual bus path/current operation unverified',geometry_extent='partial published route extent' if rid in [4,16] else 'complete published line; source operational correspondence unverified',service_status='institutional_operator_publication_currentness_unconfirmed',source_ids=[sid,msid],source_pattern_ids=[str(rid)],calendar_id='cc_colef_weekday_publication',stop_ids=ids,default_visibility=False,notes=notes)
  b['patterns'].append(pattern);done_patterns[pid]=pattern
 else:
  pat=done_patterns[pid];assert pat['geometry']['coordinates']==coords and pat['stop_ids']==ids
  pat['source_ids']+= [sid,msid];pat['source_pattern_ids'].append(str(rid))
 dep=events[0]['time'];arr=events[-1]['time'];mins=lambda a:int(a[:2])*60+int(a[3:5]);duration=mins(arr)-mins(dep);assert duration>0
 jid='cc_colef_journey_'+str(rid)
 b['schedules'].append(dict(id=jid,journey_id=jid,route_id=routeid,pattern_id=pid,calendar_id='cc_colef_weekday_publication',departure_time=dep,arrival_time=arr,origin_stop_id=ids[0],destination_stop_id=ids[-1],duration_minutes=duration,timezone='America/Tijuana',arrival_timezone='America/Tijuana',evidence_type='published_timetable',source_ids=[sid],notes='PublishedMonday–Friday institutional trip template; no specific operating date/term/holiday exception established. Duration is the same-zone published clock difference, not observed running time.'+(' Homepage08:30 versus detail08:15 departure conflict remains unresolved.' if rid==26 else '')))
 for seq,(event,stopid) in enumerate(zip(events,ids),1):b['stop_times'].append(dict(id=jid+'_time_'+str(seq),journey_id=jid,route_id=routeid,pattern_id=pid,calendar_id='cc_colef_weekday_publication',stop_id=stopid,stop_sequence=seq,**{event['time_type']+'_time':event['time']},time_original=event['time'][:5],source_time_role=event['time_type'],timezone='America/Tijuana',evidence_type='published_timetable',source_ids=[sid],notes='An explicit source timetable '+event['time_type']+' timepoint, not interpolated or assumed to be both arrival and departure. Eligibility and effective dates remain unverified.'))
 b['source_route_records'].append(dict(id='cc_colef_record_'+str(rid),canonical_route_id=routeid,source_route_id=str(rid),source_ids=[sid,msid],published_timetable=events,published_map_points=point_rows,homepage_departure_time='08:30:00' if rid==26 else dep,disposition='same_exact_direction_shape_and_stop_pattern_as27' if rid==28 else 'source_specific_direction_or_stopping_pattern',notes=notes))
 audits.append(dict(source_route_id=str(rid),pattern_id=pid,geometry_vertices=len(coords),max_geodesic_edge_m=round(max(geod.inv(*a,*z)[2] for a,z in zip(coords,coords[1:])),3),located_timepoints=len(offsets),unlocated_timepoints=len(ids)-len(offsets),stop_path_offsets=offsets))
 r=next(r for r in b['routes'] if r['id']==routeid);r['source_ids']=list(dict.fromkeys(r['source_ids']+[sid,msid]))
b['stops']=list(stops.values())
b['gaps'] += [dict(id='cc_gap_colef_eligibility_calendar_fare',category='institutional_service_conditions',severity='medium',status='unresolved',source_ids=[H,POL,VIS],description='Five institutional/student corridor families and all11 currently listed timetable rows are retained. General-public boarding, current authorization, exact term/holiday dates, fares and accessibility remain unknown. Old staff/student/visiting rules do not certify current admission.'),dict(id='cc_gap_colef_centro_clock',route_id='cc_colef_centro',pattern_id='cc_colef_pattern_26',category='conflicting_published_departure',severity='high',status='unresolved',source_ids=[H,'cc_src_colef_route_26'],description='Live home directory listsPensión→campus08:30, but its detail page lists08:15. Retain both source facts and do not promise either as a current trip.'),dict(id='cc_gap_colef_playas_partial',route_id='cc_colef_playas',category='missing_source_shape_extent',severity='medium',status='unresolved',source_ids=['cc_src_colef_route_4','cc_src_colef_map_4','cc_src_colef_route_16','cc_src_colef_map_16'],description='Playas schedules includePedregal/Grieta andDelegación before/afterCorales, but published lines only coverCorales–campus. Missing pickup points stay unlocated; no endpoint road guess fills the extent.')]
b['coverage'].append(dict(id='cc_colef_all_live_index_links',municipality='Tijuana',mode='eligibility_bus',source_ids=[H,POL],checked_at='2026-11-03',denominator_known=True,denominator=11,scope='All11 timetable rows linked on the inspected institutional directory, not all city institutional transport or active service dates',patterns=10,families=5,notes='Two identicalCentro return shapes/stop patterns share onepattern with two published departures. DifferentPlayas stopping patterns remain separate.'))
(HERE/'colef_bundle.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));(HERE/'colef_geometry_audit.json').write_text(json.dumps(dict(source_detail_pages=11,route_families=5,direction_stopping_patterns=10,schedules=11,stops=len(stops),located_stops=sum(s['lon'] is not None for s in stops.values()),patterns=audits),ensure_ascii=False,indent=2));print(json.dumps(dict(families=5,patterns=10,schedules=11,stops=len(stops),located=sum(s['lon'] is not None for s in stops.values())),indent=2))
