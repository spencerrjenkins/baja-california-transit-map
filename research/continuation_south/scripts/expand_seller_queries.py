"""Continue the source-led Costa de Oro / southern seller sample; caches resume.
Uses only the fresh anonymous credentials established by normal public frontend.
No offer/seat selection, traveler information, holds or purchase.
"""
import requests,json,hashlib,time,datetime
from pathlib import Path
P=Path(__file__).resolve().parents[1];C=P/'cache';m=json.load(open(C/'reservamos_form_manifest.json'));a=next(x for x in m if x['method']=='POST');H={k:v for k,v in a['request_headers'].items() if k.lower() in ['authorization','accept','origin','referer','content-type','user-agent']};S=requests.Session();S.headers.update(H)
closed_index=P/'seller_query_index.json'
if closed_index.exists() and any(r.get('outcome')=='publisher_access_or_rate_limit_stop' for r in json.loads(closed_index.read_text())):
 raise SystemExit('This audit collection stopped at publisher429; no requests or ledger replacement performed. A later permitted ordinary session needs a separate audit ledger.')
PAIRS=[('tijuana','oaxaca-de-juarez'),('san-quintin','oaxaca-de-juarez'),('tijuana','puebla'),('san-quintin','puebla'),('san-quintin','tijuana'),('tijuana','miahuatlan'),('tijuana','nochixtlan'),('tijuana','chalcatongo-de-hidalgo'),('mexicali','oaxaca-de-juarez'),('mexicali','puebla'),('tecate','oaxaca-de-juarez')]
DATES=['2026-11-03','2026-11-07','2026-11-08','2026-11-09','2026-11-16','2026-11-29'];rows=[];stop=False
for o,d in PAIRS:
 for origin,destination in [(o,d),(d,o)]:
  for date in DATES:
   key=hashlib.sha256(f'{origin}|{destination}|{date}'.encode()).hexdigest()[:16];stem='rs_'+key;cache=C/(stem+'_meta.json')
   if cache.exists():
    cached=json.load(open(cache));rows.append(cached)
    if cached.get('outcome')=='publisher_access_or_rate_limit_stop':
     stop=True;break
    continue
   payload={'origin':origin,'destination':destination,'date':datetime.date.fromisoformat(date).strftime('%d-%m-%Y'),'passengers':['adult'],'way':'departure','round':False}
   meta=dict(id='cs_seller_query_'+key,origin=origin,destination=destination,date=date,evidence_type='dated_booking_query',retrieved_at='2026-11-03',request_start_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),payload=payload)
   try:
    r=S.post('https://one-api.reservamos.mx/api/v2/search',json=payload,timeout=30);meta['search_status']=r.status_code;(C/(stem+'_search.json')).write_bytes(r.content)
    if r.status_code in [401,403,429] or 'retry later' in r.text.lower():stop=True;meta['outcome']='publisher_access_or_rate_limit_stop'
    if not stop and r.ok and r.json().get('search',{}).get('id'):
     searchid=r.json()['search']['id']
     for attempt in range(3):
      z=S.get(f'https://one-api.reservamos.mx/api/v2/search/{searchid}?type=bus',timeout=30);fn=stem+f'_result_{attempt}.json';(C/fn).write_bytes(z.content);meta['result_file']=fn;meta['result_status']=z.status_code
      if z.status_code in [401,403,429] or 'retry later' in z.text.lower():stop=True;meta['outcome']='publisher_access_or_rate_limit_stop';break
      if z.ok:
       q=z.json();meta['trip_count']=len(q.get('trips',[]));meta['line_ids']=sorted({t.get('line_id','') for t in q.get('trips',[])});meta['source_completion_status']=q.get('state',q.get('status'));meta['returned_service_date']=q.get('departs')
       if meta['trip_count'] or meta['source_completion_status'] in ['complete','completed','finished'] or q.get('completed') is True:break
      time.sleep(1)
    meta.setdefault('outcome','returned_available_journeys' if meta.get('trip_count') else 'no_online_offer_not_service_absence' if r.ok else 'query_http_error_not_operating_status')
   except Exception as e:meta['error_type']=type(e).__name__;meta['outcome']='request_error_not_operating_status'
   meta['request_end_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();cache.write_text(json.dumps(meta,indent=2));rows.append(meta);(P/'seller_query_index.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));print(origin,destination,date,meta.get('trip_count'),meta.get('line_ids'),meta['outcome'],flush=True)
   if stop:break
   time.sleep(1.5)
  if stop:break
 if stop:break
(P/'seller_query_index.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));print('DONE',len(rows),sum(x.get('trip_count',0) for x in rows),flush=True)
