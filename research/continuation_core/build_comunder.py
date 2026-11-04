#!/usr/bin/env python3
"""Reconcile public COMUNDER eligibility and actual procurement award scope."""
import hashlib,json,re
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2] if HERE.parent.name=='checkpoints' else HERE.parents[1];C=HERE/'cache'
seed=ROOT/'research/core/bundle.json'
if not seed.exists():seed=ROOT/'research/checkpoints/core/bundle.json'
# Patch against the immutable original program facts, not this compiler's own
# previous output embedded in a later assembled canonical file.
BASE=json.loads(seed.read_text());RI={r['id']:r for r in BASE['routes']}
b={k:[] for k in ['sources','operators','source_route_records','field_evidence','inventory_leads','gaps','coverage']};b['updates']={'routes':[]}
RIGHTS='Official public source retains its rights. Attributed administrative and passenger facts only; scanned documents, signatures, personal request pages and document creative assets are not redistributed.'
def source(sid,file,url,title,pub=None,notes=''):
 p=C/file
 r=dict(id=sid,url=url,title=title,publisher='Gobierno del Estado de Baja California',source_type='primary_public_administration',retrieved_at=datetime.fromtimestamp(p.stat().st_mtime,ZoneInfo('America/Los_Angeles')).isoformat(),publication_date=pub,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),rights=RIGHTS,notes=notes)
 b['sources'].append(r);return sid
T=source('cc_src_comunder_2026_tender','comunder_2026_tender.pdf','https://tramites.ebajacalifornia.gob.mx/Compras/Licitacion/GetDocumentoLicitacion?DocumentoId=4098','COMUNDER OM-INJUVEN-044-2026 — route and service specifications','2026-02-27','59pages. Specifications are not an operating timetable. Preserve package1 versus package2; route numbers were reused after later changes. Administrative contract end is not every school service date.')
A=source('cc_src_comunder_2026_award','comunder_award.pdf','https://tramites.ebajacalifornia.gob.mx/Compras/Licitacion/GetDocumentoLicitacion?DocumentoId=4381','COMUNDER OM-INJUVEN-044-2026 — actual award act','2026-03-23','Scanned7pages, OCR and relevant page images inspected. Actual March23 act awards PACKAGE1 only to Transportes Bajabus. Portal scheduled March13 and its apparent total are not substituted for the act. Award price is a DAILY procurement amount, never a passenger fare or full contract total.')
J=source('cc_src_comunder_2026_clarifications','comunder_clarifications.pdf','https://tramites.ebajacalifornia.gob.mx/Compras/Licitacion/GetDocumentoLicitacion?DocumentoId=4116','COMUNDER OM-INJUVEN-044-2026 — clarifications','2026-03-03','Scanned4pages. Vehicle and driver papers could be supplied at contract formalization; no route/calendar amendment found. Does not independently establish execution or current operation.')
D=source('cc_src_comunder_tender_detail','comunder_tender_detail.html','https://tramites.ebajacalifornia.gob.mx/Compras/Licitaciones/VerDetalle?folio=OM-INJUVEN-044-2026','COMUNDER procurement public document index',None,'Detail index supplies original documents. Award act datedMarch23 is more specific than scheduledMarch13. 89,234.19 includingVAT is daily package1 pricing, not a passenger fare or full contract amount.')
R=source('cc_src_comunder_july2026_registration','comunder_july2026.html','https://serviciosbc.ebajacalifornia.gob.mx/SAPG.Portal/api/ApiAdmon/NoticiaCompleta?NoticiaId=27108','COMUNDER semester2026-2 — eligibility and enrollment announcement','2026-07-20','Same primary publication also appears at JuventudBC Noticia27111; republications are not independent confirmations. University enrollmentJuly20–25 and high-schoolAugust3–12 are past registration windows, not November walk-up admission or a future semester calendar. Mentions one inclusive Mexicali route without an ID or itinerary.')
b['operators'].append(dict(id='cc_op_bajabus',name='Transportes Bajabus, S.A. de C.V.',aliases=['TRANSPORTES BAJA BUS SA DE CV'],operator_identity_status='awarded_package1_school_transport_contractor; current individual vehicle operator not independently verified',source_ids=[A],notes='COMUNDER public program/authority remains distinct. Award covers package1; it does not assign all44 current website routes or package2 to this company.'))
# Exact published public route number, source pages, and nominal advertised extent.
# Number-to-canonical links retain source-specific differences, not fuzzy merges.
rows=[
(119,[6],'Ejido Lázaro Cárdenas','COBACH Nuevo León',1),
(120,[6],'Ejido Durango','UABC Central',1),
(122,[7,8],'Bodega Aurrera Frontera','Hospital Materno Infantil (3 vueltas)',1),
(123,[8],'Parque Fraccionamiento Ángeles de Puebla','Centro Integrador del Bienestar (3 vueltas)',1),
(201,[9,10],'La Pantalla 5 y 10','UABC Valle de las Palmas',1),
(202,[10],'Macro Plaza','UABC Valle de las Palmas',1),
(203,[10],'La Pantalla 5 y 10','UABC Valle de las Palmas',1),
(204,[10],'DAX Calle 3ra','Universidad Tecnológica de Tijuana',1),
(205,[10,11],'La Pantalla 5 y 10','UABC Valle de las Palmas',1),
(501,[12],'Banorte Rosarito','UABC Otay',1),
(301,[13],'C4 Tecate','UABC Otay',1),
(302,[14],'Central de Autobuses Tecate','UABC Valle de las Palmas',1),
(303,[14],'C4 Tecate','UABC Otay (nocturna)',1),
(304,[14],'Central de Autobuses Tecate','UABC Otay; Otay–CUES shuttles; Tecate return',1),
(305,[14],'C4 Tecate','Otay (vespertina)',1),
(701,[15],'Puente Peatonal CBTA198','UABC El Sauzal (source El Zauzal)',1),
(702,[15],'Puente Peatonal CBTA198','UABC El Sauzal (vespertina)',1),
(601,[17],'UABC Central Mexicali / OXXO Los Arcos San Felipe','OXXO Los Arcos San Felipe / UABC Central Mexicali',1),
(401,[17],'Camalú','CBTA146',1),
(402,[17],'COBACH San Quintín','Ejido Nueva Odisea (nocturna)',1),
(102,[19],'Ejido Irapuato','COBACH Ciudad Morelos',2),
(103,[19],'Ejido Paredones','UABC Artes',2),
(105,[19,20],'Ejido Mezquital','COBACH Ciudad Morelos',2),
(106,[20],'Km43','COBACH Nuevo León',2),
(107,[20],'Ejido Colima','COBACH Nuevo León',2),
(108,[20],'Ejido Quintana Roo','COBACH Nuevo León',2),
(110,[20,21],'Km43','UABC Ciencias Administrativas',2),
(112,[21],'Ejido Cucapah Mayor','COBACH Nuevo León',2),
(113,[21],'Sansón Flores','Ejido Nayarit (COBACH)',2),
(114,[21,22],'Ejido Puebla','COBACH Nuevo León / ICA / Normal Rafael Ramírez / Academia Comercial Morelos',2),
(115,[22],'Pedregal (Medio Bote)','COBACH Nuevo León / ICA / Normal Rafael Ramírez / Academia Comercial Morelos / Ciudad Morelos',2),
(117,[22,23],'Ejido Durango','Km43 (COBACH Guadalupe Victoria / CECYTE)',2),
(118,[23],'Ejido Chiapas1','Km43 (COBACH Guadalupe Victoria)',2)]
by_number={int(re.search(r'RUTA\s+(\d+)',r['name'],re.I).group(1)):r for r in RI.values() if r['id'].startswith('core_comunder_') and re.search(r'RUTA\s+(\d+)',r['name'],re.I)}
for number,pages,origin,destination,package in rows:
 r=by_number[number];rid=r['id'];changed=number in [401,402]
 rec=dict(id=f'cc_comunder_procurement_{number}',canonical_route_id=rid,source_route_id=str(number),source_ids=[T,A] if package==1 else [T],source_locator='PDF pages'+','.join(map(str,pages)),source_origin=origin,source_destination=destination,procurement_package=package,procurement_planned_end_date='2026-12-18',procurement_scope_status='package1_awarded' if package==1 else 'package2_not_established_by_this_award',contracted_provider_id='cc_op_bajabus' if package==1 else None,source_effective_configuration='February2026 specification; later website/September configurations retained separately',disposition='reused_public_number_different_later_extent' if changed else 'related_program_public_route_number_with_source_specific_extent',notes='Administrative award/specification facts, not an observed trip or current operating calendar. Exact endpoint wording differs across dated sources; route number alone does not override current geometry or clocks.')
 b['source_route_records'].append(rec)
for r in RI.values():
 if not r['id'].startswith('core_comunder_'):continue
 violeta=r['mode']=='student_violeta';number=int(re.search(r'RUTA\s+(\d+)',r['name'],re.I).group(1))
 elig='Selected high-school/university students; semester2026-2 announcement requires age14–29, enrollment, registration and approval. Electronic credential required. Published enrollment windows (universityJuly20–25; high-schoolAugust3–12) have passed; current late admission/waitlist is unknown.'
 if violeta:elig='COMUNDER Violeta: procurement describes transport for young women. General COMUNDER semester2026-2 enrollment age14–29/student rules are published, but their exact application to this Violeta service and current admission/credential rules require program confirmation.'
 patch=dict(id=r['id'],eligibility=elig,eligibility_registration_url='https://transportecomunderbc.com.mx/',eligibility_source_ids=[R,'core_comunder_rules'],source_ids=list(dict.fromkeys(r.get('source_ids',[])+[R])),notes=r.get('notes','')+' Semester2026-2 eligibility/enrollment source retained separately from route timetables; a closed registration window is not a service suspension.')
 related=next((a for a in b['source_route_records'] if a['canonical_route_id']==r['id']),None)
 if related:
  patch['procurement_reference_ids']=[related['id']]
  patch['source_ids']=list(dict.fromkeys(patch['source_ids']+related['source_ids']))
  patch['contracted_provider_reference']='Transportes Bajabus, S.A. de C.V. — March23 package1 award; source-specific route configuration/current vehicle operation not independently verified' if related['procurement_package']==1 else 'Package2 is not awarded by the inspected March23 package1 act; contractor unknown from this evidence'
  patch['notes']+=' Procurement reference '+related['id']+' retains its February itinerary, award scope and planned end; these are not substituted for an operational calendar.'
 b['updates']['routes'].append(patch)
 b['field_evidence'].append(dict(id='cc_eligibility_'+r['id'],entity_type='routes',entity_id=r['id'],field_group='eligibility and semester2026-2 registration windows',source_ids=[R],evidence_type='primary_published',locator='July20 primary announcement paragraphs4–5',retrieved_at=b['sources'][-1]['retrieved_at'],interpretation='Past enrollment window and qualification, not open November registration or actual school service dates. Violeta-specific admission remains qualified.'))
b['inventory_leads'].append(dict(id='cc_lead_comunder_inclusive_mexicali',name='COMUNDER ruta incluyente — Mexicali',municipality='Mexicali',mode='eligibility_bus',status='reported_operating_identity_and_extent_unresolved',source_ids=[R],description='PrimaryJuly2026 announcement says one inclusive route operates. Public route ID/endpoints/vehicle/boarding accessibility and overlap with current44 records not resolved; not counted as an extra active family or assigned guessed geometry.'))
b['gaps'].extend([dict(id='cc_gap_comunder_inclusive_identity',category='missing_eligibility_service_identity',severity='high',status='unresolved',source_ids=[R],description='Match the announced Mexicali inclusive service to its actual route ID, stops, admission and current calendar; no claim that generic school buses are wheelchair accessible.'),dict(id='cc_gap_comunder_award_scope',category='contractor_and_calendar_scope',severity='medium',status='partially_resolved',source_ids=[T,A,J,D],description='March23 award establishes Bajabus for package1 only. It does not establish package2 provider, exact current vehicle operation, school holidays, September SanQuintín revisions, or daily service throughDecember18. Daily procurement pricing is not a passenger fare.')])
(HERE/'comunder_bundle.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));(HERE/'comunder_procurement_reconciliation.json').write_text(json.dumps(dict(public_route_numbers=len(rows),package1_public_route_groups=sum(r[-1]==1 for r in rows),website_routes_with_eligibility_updates=len(b['updates']['routes']),award_actual_date='2026-03-23',award_scope='package1_only',records=b['source_route_records']),ensure_ascii=False,indent=2));print('COMUNDER:33 source configurations,44 eligibility updates; package1-only contractor facts; no invented school calendars.')
