#!/usr/bin/env python3
"""Retry only failed anonymous initial searches, preserving each failed attempt.
No offer selection/seat map/hold/reservation/purchase is performed.
"""
import concurrent.futures,json
from query_tap_public import go,P,C
history=C/'query_attempt_history';history.mkdir(exist_ok=True);bad=[];previous=[]
for f in sorted(C.glob('tap_query_*_meta.json')):
 r=json.load(open(f))
 if r.get('error') or r.get('results_status')!=200:
  target=history/f.name
  if target.exists():raise ValueError('Prior retry history exists; review before another attempt')
  f.replace(target);bad.append((r['origin_code'],r['destination_code'],r['service_date'],r['origin'],r['destination']));previous.append(r)
if bad:
 rs=list(concurrent.futures.ThreadPoolExecutor(max_workers=3).map(go,bad));out=[]
 for old,new in zip(previous,rs):out.append(dict(query_id=new['id'],failed_attempt=old,retry_attempt=new))
 (P/'tap_query_retries.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print('RETRIED',len(rs),'successful',sum(r.get('results_status')==200 and not r.get('error') for r in rs))
