#!/usr/bin/env python3
"""Compile public community catalog facts, explicitly reconciled to route families."""
import hashlib,json
from pathlib import Path
from shapely.geometry import LineString
from pyproj import Geod
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
BASE=json.loads((ROOT/'data/canonical.json').read_text())
ROUTES={r['id']:r for r in BASE['routes']}
# These are reviewed identity matches, not fuzzy automatic name matching.
TARGETS=['tj_tbacre','tj_tbacpl','tj_anb5pn','tj_tcg5jd',None,'tj_tbac10','tj_tbacni','tj_tbdcrb','tj_tbacr1','tj_tbac10','tj_anclp','tec_hongo_1','tec_hongo_3','core_comunder_29','core_comunder_25','core_comunder_27','core_comunder_33','core_violeta_tijuana1','tj_avcit','core_violeta_ensenada','core_violeta_mexicali1','tj_arbci1','tj_arbci1','tj_agact','tj_tbdncav','tj_tbdncal','tj_tbdncat','tj_tnjvf','tj_tnr5c','tj_tvfb5r1','tj_avcccb','tj_tvccpr','tj_avccca']
TABLES=['sources','operators','routes','patterns','stops','pattern_stops','service_calendars','schedules','fares','gaps','coverage','reconciliation','source_route_records']
b={k:[] for k in TABLES};b['updates']={}
facts=json.loads((HERE/'cache/enruta_route_facts.json').read_text());order=json.loads((HERE/'cache/enruta_routes.routes.json').read_text());assert len(facts)==len(order)==33
all_stops={};stats={'catalog_records':33,'new_families':0,'source_patterns':0,'source_stops':0,'dated_operation_confirmed':False}
geod=Geod(ellps='WGS84')
for number,(item,target) in enumerate(zip(order,TARGETS)):
 entry=facts[item['id']];d=entry['facts'];uid=d['id'];sid='enruta_source_'+uid;pid='enruta_pattern_'+uid
 b['sources'].append(dict(id=sid,title='Tijuana en Ruta — '+d['name'].strip(),url=entry['url'],source_type='independent_community_route_catalog',publisher='Tijuana en Ruta',publication_date=None,retrieved_at='2026-11-02',source_created_at=d.get('created_at'),sha256=hashlib.sha256(json.dumps(d,sort_keys=True).encode()).hexdigest(),rights='No explicit open-data license located. Source rights retained; attributed route/coordinate/timing/fare facts for this research compilation. No photographs, reviews, creator identifiers, website code or basemap assets distributed.',terms_url='https://tijuanaenruta.com/es/terminos',notes='Catalog active flag and record creation timestamp do not independently establish operation or effective date. Some traces cover an out-and-return path despite endpoint wording.'))
 if target is None:
  target='enruta_route_'+uid;stats['new_families']+=1
  b['routes'].append(dict(id=target,name=d['name'].strip(),operator_id='op_unknown_tijuana_shared_taxi',mode='shared_taxi',municipalities=['Tijuana'],origin=d['start_point'],destination=d['end_point'],service_status='published_catalog_operational_status_unverified',source_ids=[sid],verification_date='2026-11-02',notes='Source-specific route family; legal carrier, detailed branch identity and operating calendar remain unverified.'))
 r=ROUTES.get(target,next((a for a in b['routes'] if a['id']==target),{}))
 # Keep catalog source records and all source geometry even when family already exists.
 b['source_route_records'].append(dict(id='enruta_record_'+uid,canonical_route_id=target,source_route_id=uid,source_ids=[sid],original_route=d,notes='Reviewed family match; retain source-specific trace, endpoint wording, fare and window. Source record is not an additional family.'))
 b['reconciliation'].append(dict(id='enruta_match_'+uid,canonical_route_id=target,source_record_id='enruta_record_'+uid,disposition='source_specific_pattern_of_existing_family' if target in ROUTES else 'additional_catalog_family_identity_unverified',reason='Explicit name, livery, municipality, endpoint and trace review; no assumed additional vehicle service.'))
 is_conflict=number in [14,27]
 for j,co in enumerate(d['route_coordinates']):
  coords=co.get('coordinates')
  if isinstance(coords,str):coords=json.loads(coords)
  if not coords or len(coords)<2:continue
  thispid=pid if j==0 else pid+'_'+str(j)
  pattern=dict(id=thispid,route_id=target,direction='source trace; orientation and out/return segmentation unverified',geometry=dict(type='LineString',coordinates=coords),geometry_class='source_vector',source_ids=[sid],source_feature_id=co['id'],source_created_at=co.get('created_at'),source_updated_at=co.get('updated_at'),service_status='published_catalog_operational_status_unverified',default_visibility=target.startswith('enruta_route_'),verification_date='2026-11-02',notes='Exact community-published coordinates. Supplemental source trace starts off to avoid overpainting better-established/source-specific shapes. Do not infer reverse service, street-side boarding or frequency from linework. Catalog start/end text: '+d['start_point']+' → '+d['end_point'])
  if number==14:pattern.update(quality_flag='source_route_identity_conflict',notes=pattern['notes']+' Catalog401 is Camalú–UABC SanQuintín; operator401 is AlfredoV.Bonfil–PuntaColonet. Shared number does not prove same service; retained here solely as a visibly flagged source identity conflict.')
  if number==27:pattern.update(quality_flag='source_route_identity_conflict',notes=pattern['notes']+' Presa title conflicts with trace overlapping Jardines de la Mesa–Villa Fontana. Association retains a conflicting source record, not independently verified same-service identity.')
  if number in [30,32]:pattern['notes']+=' PARTIAL SOURCE EXTENT: trace covers only the eastern neighborhood/5y10 portion; advertised Centro continuation is absent and has not been drawn.'
  if number==12:pattern['notes']+=' Catalog labels this Hongo Ruta2; actual extent is Tecate–La Rumorosa, corresponding to operator Ruta3. Numbering conflict retained.'
  if number==24:pattern['notes']+=' Catalog Villa del Sol wording conflicts with matching Carrusel–Villa Fontana trace; source-specific naming not independently resolved.'
  if number==28:pattern['notes']+=' Catalog Terrazas de la Presa wording conflicts with identical 5y10–Colinas de la Presa trace; no additional family counted.'
  max_edge=max(geod.inv(a[0],a[1],z[0],z[1])[2] for a,z in zip(coords,coords[1:]))
  if max_edge>5000:
   pattern.update(geometry_confidence='coarse source trace; long consecutive-coordinate gaps, road alignment unverified',max_source_edge_metres=round(max_edge,3),quality_flag=pattern.get('quality_flag','coarse_source_geometry'),default_visibility=False)
   pattern['notes']+=f' COARSE SOURCE GEOMETRY: longest consecutive-coordinate segment is {max_edge/1000:.2f} km. Exact published coordinates retained; connecting chords are not verified traveled roads. This trace remains off by default.'
   b['gaps'].append(dict(id=thispid+'_coarse_geometry',route_id=target,pattern_id=thispid,source_ids=[sid],category='source_geometry_long_chords',severity='high',status='unresolved',description=pattern['notes']))
  b['patterns'].append(pattern);stats['source_patterns']+=1
  for sr in d['route_stops']:
   s=sr['stop'];stopid='enruta_stop_'+s['id']
   if stopid not in all_stops:all_stops[stopid]=dict(id=stopid,name=s['name'],lat=s['latitude'],lon=s['longitude'],source_ids=[sid],stop_type='source_mapped_boarding_location',location_precision='community catalog coordinates; platform/street side unverified',timezone='America/Tijuana',notes='Published source point. A source station/terminal label is not independent confirmation of active boarding. Zero time_estimate_minutes is a default and is not treated as a measured time.')
   elif sid not in all_stops[stopid]['source_ids']:all_stops[stopid]['source_ids'].append(sid)
   b['pattern_stops'].append(dict(id=thispid+'_stop_'+str(sr['stop_order']),pattern_id=thispid,stop_id=stopid,stop_sequence=sr['stop_order'],source_ids=[sid],notes='Source order retained; no inferred passage time.'))
 if number==14:b['gaps'].append(dict(id='enruta_gap_identity_401',route_id=target,category='conflicting_source_identity',severity='high',source_ids=[sid],description='Community401 Camalú–UABC SanQuintín disagrees with current operator401 AlfredoV.Bonfil–PuntaColonet; source trace is off and explicitly conflicting.',status='unresolved'))
 for j,window in enumerate(d['schedule_ranges']):
  if not window.get('is_active'):continue
  b['schedules'].append(dict(id='enruta_window_'+uid+'_'+str(j),route_id=target,pattern_id=pid,evidence_type='reported',record_type='published_service_window_no_headway',start_time=window['start_time'],end_time=window['end_time'],day_type=window['start_day']+'–'+window['end_day'],source_ids=[sid],notes='Community catalog operating window. These clocks are not independently verified terminal departures; no headway or daily recurrence inferred beyond source wording.',first_departure=None,last_departure=None))
 for farefield,category in [('normal_price','adult catalog fare'),('preferential_price','preferential catalog fare; qualification unverified')]:
  amount=d.get(farefield)
  if amount is None and farefield=='normal_price' and d['is_free']:amount=0
  if amount is None or amount==0 and not d['is_free']:continue
  b['fares'].append(dict(id='enruta_fare_'+uid+'_'+farefield,route_id=target,pattern_id=pid,amount=amount,currency='MXN',category=category,evidence_type='reported',source_ids=[sid],notes='Community-published fare; effective date/payment/segment applicability unverified. '+('Free for eligible Violeta passengers; operator eligibility governs.' if d['is_free'] else 'Default/null values were not interpreted as free.')))
 b['gaps'].append(dict(id='enruta_gap_'+uid,route_id=target,source_ids=[sid],category='catalog_currentness_and_direction',severity='medium',status='unresolved',description='Catalog trace and passenger facts retained; independent current operation, effective fare date, exact vehicle operator, direction segmentation and stop-side access not established.'))
b['stops']=list(all_stops.values());stats['source_stops']=len(all_stops)
b['coverage'].append(dict(id='enruta_coverage_33',municipality='Tijuana and listed external municipalities',mode='community_catalog_multiple_modes',source_ids=[r['id'] for r in b['sources']],checked_at='2026-11-02',catalog_records=33,denominator_known=True,scope='All33 currently listed Tijuana en Ruta public route detail pages, not the city operating network',notes='All details read through ordinary public page responses. Reconciled to existing families where supported; supplemental traces initially off. Source active flags are not independent current-service evidence.'))
b['updates']['gaps']=[dict(id='mg_gap_ens_osm',status='partially_resolved_geometry_restored',description='Initial bounded Overpass search found no mainland Ensenada bus relations. All12 discovered RuteaMX source paths are now restored, and official2018 street itineraries provide additional explicitly historical partial geometry. A complete current operating roster is still missing; the early geometry-withheld statement is superseded.',required_action='Reconcile current Ensenada operators, route families, variants and operating calendars; preserve source-specific rights and geometry evidence.',source_ids=['mg_src_osm_ensenada','mg_src_rutea_amp_indeco','mg_src_rutea_popular_juarez'])]
(HERE/'bundle.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));(HERE/'enruta_summary.json').write_text(json.dumps(stats,indent=2));print(json.dumps(stats,indent=2))
