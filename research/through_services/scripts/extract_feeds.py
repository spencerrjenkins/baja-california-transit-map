"""Extract relevant official input-feed subsets; no invented stops/times/shapes.
Run after fetch_public.py or use existing local input archives. Outputs preserve
original IDs and full calendars, including dates outside the research window.
"""
from pathlib import Path
from collections import defaultdict
import csv,io,json,zipfile,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];CACHE=ROOT/'private_cache';OUT=ROOT/'feed_extracts';OUT.mkdir(exist_ok=True)
CUTOFF='2026-11-01'
B={k:[] for k in ['sources','operators','routes','patterns','stops','pattern_stops','service_calendars','calendar_exceptions','schedules','fares','travel_time_estimates','transfers','crossings','gaps','coverage']}
def source(id,url,title,rights,filename=None,**kw):
 d=dict(id=id,url=url,title=title,retrieved_at=CUTOFF,publication_date=None,status='retrieved',rights=rights,**kw)
 if filename:d.update(sha256=hashlib.sha256((CACHE/filename).read_bytes()).hexdigest(),bytes=(CACHE/filename).stat().st_size)
 B['sources'].append(d)
source('ts_mts_feed','https://www.sdmts.com/google_transit_files/google_transit.zip','MTS official GTFS generated 2026-10-27','Use/reproduction/redistribution allowed under MTS Developer License Agreement; no MTS logos/trademarks. https://www.sdmts.com/business-center/app-developers/terms-and-conditions','mts_zip.zip',effective_start='2026-09-06',effective_end='2027-01-30',notes='Official input GTFS feed; relevant route subset extracted without reconstructed schedules.')
source('ts_ivt_feed','https://schedule.ivtransit.com/gtfs/data.zip','IVT official GTFS version 2026-08-27','Use/reproduction/redistribution under IVT Developer License Agreement; https://www.ivtransit.com/policies/gtfs-data','data.zip',effective_start='2026-01-01',effective_end='2026-12-31')
source('ts_ycat_feed','https://rapid.nationalrtap.org/GTFSFileManagement/UserUploadFiles/11462/ycatfeed1.zip','YCAT producer GTFS version 20260319','Producer retains rights; factual extraction with attribution; raw archive not included. Source-specific redistribution license not established.','ycat_current.zip',effective_start='2026-01-01',effective_end='2027-03-15',notes='Current producer URL discovered from Transitland f-9my-ycat. Legacy ycipta.org endpoint denied HTTP 403.')
source('ts_mts_terms','https://www.sdmts.com/business-center/app-developers/terms-and-conditions','MTS Developer License Agreement','Source text copyright MTS; retain reference, factual license summary only.','mts_terms.html')
source('ts_ivt_terms','https://www.ivtransit.com/policies/gtfs-data','IVT Developer License Agreement','Source text copyright IVT; retain reference, factual license summary only.','ivt_gtfs.html')
source('ts_mts_fares','https://www.sdmts.com/fares/fare-chart','MTS fare chart','Factual fare extraction; source copyright MTS.','mts_fares.html')
source('ts_ivt_fares','https://www.ivtransit.com/rider-information/fares','IVT fare chart','Factual fare extraction; source copyright IVT.','ivt_fares.html')
source('ts_ycat_blue5','https://www.yumaycat.gov/blue-5','YCAT Blue 5 operating notes','Factual extraction; source copyright YCIPTA.',status_detail='Opened via web tool; shell HTTP 403',notes='Andrade variants and 30-minute advance on-request pickup instruction. Saturday must use GTFS service_id; do not apply weekday displayed schedule to Saturday.')
B['operators'] += [dict(id='ts_mts',name='San Diego Metropolitan Transit System',timezone='America/Los_Angeles',url='https://www.sdmts.com/',source_ids=['ts_mts_feed']),dict(id='ts_ivt',name='Imperial Valley Transit',timezone='America/Los_Angeles',url='https://www.ivtransit.com/',source_ids=['ts_ivt_feed']),dict(id='ts_ycat',name='Yuma County Intergovernmental Public Transportation Authority (YCAT)',timezone='America/Phoenix',url='https://www.yumaycat.gov/',source_ids=['ts_ycat_feed'])]
def mins(s):
 h,m,sec=map(int,s.split(':'));return h*60+m+sec/60

def extract(key,filename,routeids,displaynames={}):
 z=zipfile.ZipFile(CACHE/filename)
 def table(n):return list(csv.DictReader(io.StringIO(z.read(n).decode('utf-8-sig')))) if n in z.namelist() else []
 tables={n[:-4]:table(n) for n in z.namelist() if n.endswith('.txt')}
 routes=[r for r in tables['routes'] if r['route_id'] in routeids];trips=[r for r in tables['trips'] if r['route_id'] in routeids]
 tids={t['trip_id'] for t in trips};shapeids={t.get('shape_id') for t in trips};cids={t['service_id'] for t in trips}
 times=[s for s in tables['stop_times'] if s['trip_id'] in tids];sids={s['stop_id'] for s in times};sid_parent={s['parent_station'] for s in tables['stops'] if s['stop_id'] in sids and s.get('parent_station')};sids|=sid_parent
 stops={s['stop_id']:s for s in tables['stops'] if s['stop_id'] in sids};shapes=defaultdict(list);trip_times=defaultdict(list)
 for r in tables['shapes']:
  if r['shape_id'] in shapeids:shapes[r['shape_id']].append(r)
 for t in times:trip_times[t['trip_id']].append(t)
 for ts in trip_times.values():ts.sort(key=lambda x:int(x['stop_sequence']))
 prefix='ts_'+key;sourceid=prefix+'_feed'
 for s in stops.values():
  B['stops'].append(dict(id=prefix+'_stop_'+s['stop_id'],source_id=s['stop_id'],name=s['stop_name'],lon=float(s['stop_lon']),lat=float(s['stop_lat']),timezone=s.get('stop_timezone') or ('America/Phoenix' if key=='ycat' else 'America/Los_Angeles'),location_precision='source_vector',stop_type='station' if s.get('location_type')=='1' else 'formal_stop',wheelchair_boarding={'1':'yes','2':'no'}.get(s.get('wheelchair_boarding'),'unknown'),source_ids=[sourceid],notes='Published GTFS stop point. No cross-border walking path inferred.'))
 for r in routes:
  rt=[t for t in trips if t['route_id']==r['route_id']];f=trip_times[rt[0]['trip_id']];name=r.get('route_long_name') or displaynames.get(r['route_id']) or stops[f[0]['stop_id']]['stop_name']+' – '+stops[f[-1]['stop_id']]['stop_name']
  B['routes'].append(dict(id=prefix+'_route_'+r['route_id'],source_id=r['route_id'],name=(r['route_short_name']+' '+name).strip(),operator_id=prefix,mode='external_rail' if r['route_type'] in ['0','2'] else 'external_bus',municipalities=[],related_municipalities=['Tecate'] if key=='mts' and r['route_id']=='894' else ['Tijuana'] if key=='mts' else ['Mexicali'],origin=stops[f[0]['stop_id']]['stop_name'],destination=stops[f[-1]['stop_id']]['stop_name'],external_jurisdictions=['United States','California','Arizona'] if key=='ycat' else ['United States','California'],source_ids=[sourceid],service_status='published_feed_service',geometry_class='source_vector',color=r.get('route_color'),notes='External feeder: vehicles do not cross into Mexico. All feed stopping patterns retained; actual operating reliability not observed. For exact directions and dates see pattern/trip/calendar tables.',boarding_instructions='Board at named GTFS stop and verify headsign/direction. Border pedestrian access is a separate movement.',fare_notes='YCAT base one-way USD 2; day pass USD 5.' if key=='ycat' else 'MTS adult USD 3, rural 894 USD 10. PRONTO includes two-hour transfers; cash exact change, no transfer.' if key=='mts' else 'IVT local USD 1; regional USD 1.25; trip-specific category/eligibility must be checked.'))
 # Pattern keys include pickup/drop-off restrictions, preserving operational differences.
 groups=defaultdict(list)
 for t in trips:
  seq=trip_times[t['trip_id']];sig=(t['route_id'],t.get('direction_id',''),t.get('shape_id',''),tuple((s['stop_id'],s.get('pickup_type',''),s.get('drop_off_type','')) for s in seq));groups[sig].append(t)
 for sig,tt in groups.items():
  rid,di,sh,seqkey=sig;pid=prefix+'_pattern_'+hashlib.sha256(json.dumps(sig).encode()).hexdigest()[:14];seq=trip_times[tt[0]['trip_id']];pts=sorted(shapes[sh],key=lambda x:int(x['shape_pt_sequence']));coords=[[float(x['shape_pt_lon']),float(x['shape_pt_lat'])] for x in pts];durations=[]
  B['patterns'].append(dict(id=pid,route_id=prefix+'_route_'+rid,source_id=sh,direction=di or 'loop_or_unspecified',headsign=tt[0].get('trip_headsign'),origin=stops[seq[0]['stop_id']]['stop_name'],destination=stops[seq[-1]['stop_id']]['stop_name'],geometry={'type':'LineString','coordinates':coords} if len(coords)>1 else None,geometry_class='source_vector' if len(coords)>1 else 'unknown',stop_ids=[prefix+'_stop_'+s['stop_id'] for s in seq],source_ids=[sourceid],service_status='published_feed_service',notes='Original shape retained in WGS84. GTFS direction_id is an agency code, not a compass bearing. No direction is synthesized by reversal.'))
  for i,s in enumerate(seq):B['pattern_stops'].append(dict(id=pid+'_ps_'+str(i+1),pattern_id=pid,stop_id=prefix+'_stop_'+s['stop_id'],stop_sequence=i+1,source_stop_sequence=s['stop_sequence'],timepoint=s.get('timepoint'),pickup_type=s.get('pickup_type') or '0',drop_off_type=s.get('drop_off_type') or '0',source_ids=[sourceid]))
  for t in tt:
   st=trip_times[t['trip_id']];dep=st[0]['departure_time'];arr=st[-1]['arrival_time'];d=mins(arr)-mins(dep);durations.append(d)
   B['schedules'].append(dict(id=prefix+'_trip_'+t['trip_id'],pattern_id=pid,route_id=prefix+'_route_'+rid,source_id=t['trip_id'],calendar_id=prefix+'_calendar_'+t['service_id'],departure_time=dep,arrival_time=arr,duration_minutes=d,timezone='America/Phoenix' if key=='ycat' else 'America/Los_Angeles',evidence_type='published_timetable',source_ids=[sourceid],wheelchair_accessible={'1':'yes','2':'no'}.get(t.get('wheelchair_accessible'),'unknown'),bikes_allowed={'1':'yes','2':'no'}.get(t.get('bikes_allowed'),'unknown'),notes='GTFS times may exceed 24:00; times are measured from the agency service-day origin. See stop_times.txt in the input-feed extract for every stop time; this row is one published trip, not one operating date.'))
  B['travel_time_estimates'].append(dict(id=pid+'_duration',pattern_id=pid,evidence_type='published_timetable',min_minutes=min(durations),max_minutes=max(durations),scope='one_way_scheduled_endpoint_elapsed',method='Difference of original GTFS extended-hour endpoint times in agency timezone; agency GTFS represents service-day elapsed times. No border processing included.',source_ids=[sourceid]))
 for c in tables.get('calendar',[]):
  if c['service_id'] in cids:B['service_calendars'].append(dict(id=prefix+'_calendar_'+c['service_id'],source_id=c['service_id'],source_ids=[sourceid],**{k:v for k,v in c.items() if k!='service_id'}))
 for i,c in enumerate(tables.get('calendar_dates',[])):
  if c['service_id'] in cids:B['calendar_exceptions'].append(dict(id=prefix+'_exception_'+str(i),calendar_id=prefix+'_calendar_'+c['service_id'],date=c['date'],exception_type=c['exception_type'],source_ids=[sourceid]))
 # Preserve native feed inputs as subset archives with complete schedules.
 sub={'agency':tables['agency'],'routes':routes,'trips':trips,'stops':list(stops.values()),'stop_times':times,'shapes':[r for r in tables['shapes'] if r['shape_id'] in shapeids],'calendar':[c for c in tables.get('calendar',[]) if c['service_id'] in cids],'calendar_dates':[c for c in tables.get('calendar_dates',[]) if c['service_id'] in cids],'feed_info':tables.get('feed_info',[])}
 # Retain only fare and transfer references whose routes/stops survive.
 if 'fare_rules' in tables:
  sub['fare_rules']=[r for r in tables['fare_rules'] if not r.get('route_id') or r['route_id'] in routeids];fids={r['fare_id'] for r in sub['fare_rules']};sub['fare_attributes']=[r for r in tables['fare_attributes'] if r['fare_id'] in fids]
  for r in sub['fare_attributes']:B['fares'].append(dict(id=prefix+'_fare_'+hashlib.sha256(r['fare_id'].encode()).hexdigest()[:8],operator_id=prefix,name=r['fare_id'],amount=float(r['price']),currency=r['currency_type'],payment_method=r['payment_method'],transfers=r.get('transfers'),source_ids=[sourceid],evidence_type='published_timetable',notes='Original GTFS fare; use fare_rules in input extract for exact route applicability. Base/discount website rules separately recorded.'))
 if 'transfers' in tables:sub['transfers']=[r for r in tables['transfers'] if (not r.get('from_stop_id') or r['from_stop_id'] in sids) and (not r.get('to_stop_id') or r['to_stop_id'] in sids) and (not r.get('from_route_id') or r['from_route_id'] in routeids) and (not r.get('to_route_id') or r['to_route_id'] in routeids) and (not r.get('from_trip_id') or r['from_trip_id'] in tids) and (not r.get('to_trip_id') or r['to_trip_id'] in tids)]
 with zipfile.ZipFile(OUT/(key+'_official_input_feed_extract.zip'),'w',zipfile.ZIP_DEFLATED) as out:
  for n,rs in sub.items():
   if not rs:continue
   buf=io.StringIO();w=csv.DictWriter(buf,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs);out.writestr(n+'.txt',buf.getvalue())
 print(key,len(routes),'routes',len(groups),'patterns',len(stops),'stops',len(trips),'trip records')
 return sub
extract('mts','mts_zip.zip',{'510','225','905','906','907','909','910','894'})
extract('ivt','data.zip',{'1','5','7','8','15'},{'1':'Calexico – El Centro','5':'Calexico – Imperial Valley College','7':'Brawley – Calexico Direct','8':'Calexico – Brawley Direct','15':'Border Express: East Port – Calexico – Imperial Valley College'})
extract('ycat','ycat_current.zip',{'21'})
B['gaps'].append(dict(id='ts_gtfs_validator',category='validation',status='unresolved',description='Official input-feed extracts preserve original files and subsets; canonical GTFS validator has not been run by extraction script. Do not market these as validated reconstructed GTFS. MTS modern fare-v2 supplemental tables are not included; canonical fare summary/fare_rules preserve basic fare-v1.'))
B['gaps'].append(dict(id='ts_ycat_rights',category='license',status='unresolved',description='YCAT source redistribution license was not located. Raw entire archive excluded; factual subset extract must retain agency attribution and no blanket open-license assertion.'))
# Source geometry extent audit: IVT reuses route-wide shapes for short workings.
# Preserve input ZIP intact; export only a verified stop-aligned ordered subset.
import math
stopindex={s['id']:s for s in B['stops']}
def metric(a,b):
 return math.hypot(math.radians(a[0]-b[0])*math.cos(math.radians((a[1]+b[1])/2)),math.radians(a[1]-b[1]))*6371000
geometry_audit=[]
for p in B['patterns']:
 if not p['id'].startswith('ts_ivt_') or not p.get('geometry'):continue
 coords=p['geometry']['coordinates'];matches=[]
 for sid in p['stop_ids']:
  q=stopindex[sid];distances=[metric(x,[q['lon'],q['lat']]) for x in coords];i=min(range(len(distances)),key=distances.__getitem__);matches.append((i,distances[i]))
 ordered=all(a[0]<=b[0] for a,b in zip(matches,matches[1:]));close=all(x[1]<300 for x in matches);start,end=matches[0][0],matches[-1][0]
 audit=dict(pattern_id=p['id'],source_shape_id=p['source_id'],original_point_count=len(coords),nearest_stop_shape_indices=[x[0] for x in matches],max_stop_distance_m=round(max(x[1] for x in matches),2),endpoint_stop_order_monotonic=ordered,original_source_archive='feed_extracts/ivt_official_input_feed_extract.zip')
 if p['route_id']=='ts_ivt_route_15' or not ordered or not close or end<=start:
  p['geometry']=None;p['geometry_class']='unknown';p['geometry_confidence']='unresolved_source_trip_extent';p['notes']+=' Directional polyline suppressed: agency shape is broader than this trip and/or its stop order is ambiguous. All source geometry is retained unchanged in official input-feed extract; route identity, located stops and actual published timetable remain available.';audit['disposition']='suppress_unsupported_trip_geometry'
  B['gaps'].append(dict(id=p['id']+'_shape_extent',pattern_id=p['id'],route_id=p['route_id'],status='unresolved',category='source_geometry_conflict',source_ids=['ts_ivt_feed'],description='Original source route-wide shape does not certify this trip stopping extent/direction; acquire trip-specific shape. Polyline suppressed; stop coordinates and timetable retained. No source shape coordinates overwritten.'))
 else:
  p['geometry']['coordinates']=coords[start:end+1];p['geometry_class']='source_vector';p['geometry_confidence']='source_shape_clipped_to_published_endpoint_extent';p['geometry_transform']='Exact contiguous source-vertex subset between nearest published endpoint stop matches; no road routing, resampling, interpolation or line reversal.';p['notes']+=' Source route-wide shape clipped to the ordered published first/last stop extent using only existing source vertices. Original authoritative whole shape retained unchanged in input-feed ZIP.';audit['disposition']='exact_source_vertex_subset';audit['exported_point_count']=end-start+1
 geometry_audit.append(audit)
(ROOT/'validation').mkdir(exist_ok=True)
(ROOT/'validation'/'ivt_geometry_extent_audit.json').write_text(json.dumps(geometry_audit,indent=2))

# Materialize exact agency calendar applicability for the requested 28-day window.
window=[datetime.date(2026,11,1)+datetime.timedelta(days=i) for i in range(28)]
calendar_by_id={c['id']:c for c in B['service_calendars']}
exceptions={(x['calendar_id'],x['date']):x['exception_type'] for x in B['calendar_exceptions']}
daykeys=['monday','tuesday','wednesday','thursday','friday','saturday','sunday']
for trip in B['schedules']:
 c=calendar_by_id.get(trip['calendar_id']);dates=[]
 for d in window:
  ds=d.strftime('%Y%m%d');override=exceptions.get((trip['calendar_id'],ds))
  runs=bool(c and c['start_date']<=ds<=c['end_date'] and c[daykeys[d.weekday()]]=='1')
  if override is not None:runs=override=='1'
  if runs:dates.append(d.isoformat())
 trip['operating_dates_in_research_window']=dates
 trip['in_research_window']=bool(dates)
 trip['calendar_window_start']='2026-11-01';trip['calendar_window_end']='2026-11-28'
B['coverage'].append(dict(id='ts_calendar_window',area='Official feeder calendar subset',date='2026-11-01',window_end='2026-11-28',status='calendar_dates_materialized',published_trip_rows=len(B['schedules']),trip_rows_active_in_window=sum(t['in_research_window'] for t in B['schedules']),dated_departures_in_window=sum(len(t['operating_dates_in_research_window']) for t in B['schedules']),notes='Published trip definitions versus actual service-date departures are distinct counts. No extrapolation past feed calendar end; Thanksgiving and other exceptions retained.'))
(ROOT/'feed_bundle.json').write_text(json.dumps(B,ensure_ascii=False,indent=2))
