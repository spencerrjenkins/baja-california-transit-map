"""Replay the public anonymous ClickBus initial trip-search response only.
No trip selection, seat-map, reservation or purchase endpoint is called.
"""
import concurrent.futures,datetime,hashlib,json,time,requests
from pathlib import Path
from zoneinfo import ZoneInfo
P=Path(__file__).resolve().parents[1];C=P/'cache';M=json.load(open(C/'clickbus_dated_display_manifest.json'));REQ=next(x for x in M if '/api/trips/search?' in x['url']);HEAD={k:v for k,v in REQ['request_headers'].items() if k.lower() in ['accept','origin','referer','user-agent','authorization','x-api-key']}
def go(job):
 a,b,dt=job;key=hashlib.sha256('|'.join(job).encode()).hexdigest()[:16];stem='clickbus_query_'+key;mf=C/(stem+'_meta.json')
 if mf.exists():return json.load(open(mf))
 start=datetime.datetime.now(datetime.timezone.utc);m=dict(id='ei_'+stem,origin_slug=a,destination_slug=b,service_date=dt,request_start_utc=start.isoformat(),retrieved_at=start.astimezone(ZoneInfo('America/Los_Angeles')).date().isoformat(),public_frontend='https://www.clickbus.com.mx/trips',evidence_type='dated_booking_query')
 try:
  r=requests.get('https://adapter.clickbus.com.mx/api/trips/search',params={'from':a,'to':b,'departure':dt,'return':'','currency':'MXN'},headers=HEAD,timeout=45);m['status_code']=r.status_code;m['result_file']=stem+'_results.json';(C/m['result_file']).write_bytes(r.content);m['response_sha256']=hashlib.sha256(r.content).hexdigest()
  if r.ok:
   q=r.json();tr=q.get('trips',{}).get('going',[]);m['offer_count']=len(tr);m['single_part_offer_count']=sum(len(t.get('parts',[]))==1 for t in tr);m['companies']=sorted(set(p['busCompany']['name'] for t in tr for p in t.get('parts',[])));m['outcome']='dated_offers_returned' if tr else 'no_online_offer_not_no_service'
  else:m['outcome']='request_failed_not_operating_status'
 except Exception as e:m.update(outcome='request_error_not_operating_status',error=str(e))
 m['request_end_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();mf.write_text(json.dumps(m,ensure_ascii=False,indent=2));print(a,b,dt,m.get('single_part_offer_count'),m.get('companies'),flush=True);time.sleep(.5);return m
if __name__=='__main__':print(go(('tijuana','ensenada-bc-(todas-las-terminales)','2026-11-03')))
