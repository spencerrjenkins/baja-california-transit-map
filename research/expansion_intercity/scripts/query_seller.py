"""Replay anonymous read-only search requests made by the ordinary public frontend.
Never purchases, reserves seats, uses a personal profile, or records traveler details.
Request authorization originates in a fresh anonymous frontend page and remains in
non-redistributed cache; do not package the working browser manifest.
"""
import requests,json,hashlib,time,datetime,concurrent.futures
from pathlib import Path
from zoneinfo import ZoneInfo
P=Path(__file__).resolve().parents[1]/'cache';M=P/'seller_browser_manifest.json'
m=json.loads(M.read_text());a=next(x for x in m if x['method']=='POST')
HEAD={k:v for k,v in a['request_headers'].items() if k.lower() in ['authorization','accept','origin','referer','content-type','user-agent']}
# Each pair was explicitly found in a carrier/reseller route publication, not an all-to-all product.
PAIRS=[('tijuana','ensenada'),('tijuana','mexicali'),('mexicali','san-luis-rio-colorado'),('tijuana','san-luis-rio-colorado'),('ensenada','san-luis-rio-colorado'),('tijuana','guadalajara'),('mexicali','guadalajara'),('ensenada','mazatlan'),('ensenada','culiacan'),('tijuana','los-mochis'),('tijuana','culiacan'),('mexicali','los-mochis'),('mexicali','guasave'),('mexicali','culiacan'),('mexicali','hermosillo')]
DATES=['2026-11-02','2026-11-07','2026-11-08','2026-11-09']
JOBS=[(o,d,dt) for o,d in PAIRS for o,d in [(o,d),(d,o)] for dt in DATES]
def go(j):
 o,d,dt=j;key=hashlib.sha256(('|'.join(j)).encode()).hexdigest()[:16];stem=f'query_{key}';done=P/(stem+'_meta.json')
 if done.exists():return json.loads(done.read_text())
 payload={'origin':o,'destination':d,'date':datetime.date.fromisoformat(dt).strftime('%d-%m-%Y'),'passengers':['adult'],'way':'departure','round':False}
 meta={'id':'ei_query_'+key,'origin':o,'destination':d,'date':dt,'payload':payload,'public_frontend':f'https://viaje.reservamos.mx/search/{o}/{d}/{dt[8:]}-nov-26/p/A1/departures','retrieved_at':datetime.datetime.now(ZoneInfo('America/Los_Angeles')).date().isoformat(),'evidence_type':'dated_booking_query','request_start_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  r=requests.post('https://one-api.reservamos.mx/api/v2/search',headers=HEAD,json=payload,timeout=40);meta['search_status']=r.status_code;meta['search_file']=stem+'_search.json';(P/meta['search_file']).write_bytes(r.content)
  if r.ok and r.json().get('search',{}).get('id'):
   sid=r.json()['search']['id'];meta['seller_search_id']=sid
   for attempt in range(3):
    z=requests.get(f'https://one-api.reservamos.mx/api/v2/search/{sid}?type=bus',headers=HEAD,timeout=40)
    f=stem+f'_results_{attempt}.json';(P/f).write_bytes(z.content);meta['result_file']=f;meta['results_status']=z.status_code
    if z.ok:
     q=z.json();meta['result_keys']=list(q);meta['trip_count']=len(q.get('trips',[]));meta['status']=q.get('status');meta['line_ids']=sorted(set(t.get('line_id','') for t in q.get('trips',[])))
     if meta['trip_count'] or q.get('status') in ['complete','completed','finished'] or q.get('completed') is True:break
    time.sleep(1)
  meta['outcome']='returned_available_journeys' if meta.get('trip_count') else 'no_available_online_result_not_absence_of_service'
 except Exception as e:meta['error']=str(e);meta['outcome']='request_error_not_operating_status'
 meta['request_end_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();done.write_text(json.dumps(meta,ensure_ascii=False,indent=2));print(o,d,dt,meta.get('trip_count'),meta.get('line_ids'),flush=True);return meta
if __name__=='__main__':
 res=list(concurrent.futures.ThreadPoolExecutor(max_workers=3).map(go,JOBS));(P/'dated_query_manifest.json').write_text(json.dumps(res,ensure_ascii=False,indent=2));print('COMPLETE',len(res),sum(x.get('trip_count',0) for x in res),flush=True)
