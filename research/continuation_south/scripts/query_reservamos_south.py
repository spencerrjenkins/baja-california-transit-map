"""Anonymous initial seller searches from the observed normal public UI.
No seat, offer selection, hold, purchase, account, or traveler record is used.
"""
import requests,json,hashlib,time,datetime
from pathlib import Path
from zoneinfo import ZoneInfo
P=Path(__file__).resolve().parents[1];C=P/'cache';m=json.load(open(C/'reservamos_form_manifest.json'));a=next(x for x in m if x['method']=='POST')
H={k:v for k,v in a['request_headers'].items() if k.lower() in ['authorization','accept','origin','referer','content-type','user-agent']}
S=requests.Session();S.headers.update(H)
closed_index=P/'seller_query_index.json'
if closed_index.exists() and any(r.get('outcome')=='publisher_access_or_rate_limit_stop' for r in json.loads(closed_index.read_text())):
 raise SystemExit('This audit collection stopped at publisher429; no requests or ledger replacement performed. A later permitted ordinary session needs a separate audit ledger.')
indexes=[]
for destination in ['puebla','oaxaca-de-juarez']:
 u='https://one-api.reservamos.mx/api/v2/places';r=S.get(u,params={'to':destination},timeout=30);fn='places_to_'+destination+'.json';(C/fn).write_bytes(r.content);print('places',destination,r.status_code)
 indexes.append({'destination':destination,'status':r.status_code,'file':fn})
 if r.status_code in [403,429]:raise SystemExit('Stop on publisher access/rate limit')
 if r.ok:
  for p in r.json():
   if any(k in str(p).lower() for k in ['quint','felipe']):print('SOUTH PLACE',p['display'],p['slug'],p.get('state'))
 time.sleep(1)
(P/'seller_place_query_index.json').write_text(json.dumps(indexes,indent=2))
PAIRS=[('tijuana','oaxaca-de-juarez'),('san-quintin','oaxaca-de-juarez'),('tijuana','puebla'),('san-quintin','puebla'),('san-quintin','tijuana')]
rows=[]
for o,d in PAIRS:
 for origin,destination in [(o,d),(d,o)]:
  date='2026-11-03';key=hashlib.sha256(f'{origin}|{destination}|{date}'.encode()).hexdigest()[:16];stem='rs_'+key
  meta=dict(id='cs_seller_query_'+key,origin=origin,destination=destination,date=date,evidence_type='dated_booking_query',retrieved_at='2026-11-02',request_start_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
  payload={'origin':origin,'destination':destination,'date':'03-11-2026','passengers':['adult'],'way':'departure','round':False};meta['payload']=payload
  try:
   r=S.post('https://one-api.reservamos.mx/api/v2/search',json=payload,timeout=30);meta['search_status']=r.status_code;(C/(stem+'_search.json')).write_bytes(r.content)
   if r.status_code in [403,429]:
    meta['outcome']='publisher_access_or_rate_limit_stop';rows.append(meta);break
   if r.ok and r.json().get('search',{}).get('id'):
    searchid=r.json()['search']['id']
    for attempt in range(3):
     z=S.get(f'https://one-api.reservamos.mx/api/v2/search/{searchid}?type=bus',timeout=30);fn=stem+f'_result_{attempt}.json';(C/fn).write_bytes(z.content);meta['result_file']=fn;meta['result_status']=z.status_code
     if z.status_code in [403,429]:meta['outcome']='publisher_access_or_rate_limit_stop';break
     if z.ok:
      q=z.json();meta['trip_count']=len(q.get('trips',[]));meta['line_ids']=sorted({t.get('line_id','') for t in q.get('trips',[])});meta['source_completion_status']=q.get('status')
      if meta['trip_count'] or q.get('status') in ['complete','completed','finished'] or q.get('completed') is True:break
     time.sleep(1)
   meta.setdefault('outcome','returned_available_journeys' if meta.get('trip_count') else 'no_online_offer_not_service_absence' if r.ok else 'query_http_error_not_operating_status')
  except Exception as e:meta['error_type']=type(e).__name__;meta['outcome']='request_error_not_operating_status'
  meta['request_end_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();(C/(stem+'_meta.json')).write_text(json.dumps(meta,indent=2));rows.append(meta);print(origin,destination,meta.get('trip_count'),meta.get('line_ids'),meta['outcome'],flush=True)
  if meta.get('outcome')=='publisher_access_or_rate_limit_stop':break
  time.sleep(1.5)
 if rows and rows[-1].get('outcome')=='publisher_access_or_rate_limit_stop':break
(P/'seller_query_index.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));print('DONE',len(rows))
