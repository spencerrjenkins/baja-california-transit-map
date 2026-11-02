#!/usr/bin/env python3
"""One ordinary low-rate retry of previously throttled anonymous searches,
after the long research pause. Stop immediately if the publisher still says
Retry later. No proxy/identity rotation, offer selection or booking actions.
"""
import json,time
from query_seller import go,P
H=P/'query_attempt_history';H.mkdir(exist_ok=True);bad=[];out=[]
for f in sorted(P.glob('query_*_meta.json')):
 r=json.load(open(f))
 if r.get('search_status')==429:bad.append((f,r))
for f,old in bad:
 if (H/f.name).exists():raise ValueError('Prior retry already recorded; review instead of automatic re-retry')
 for name in [f.name,old.get('search_file')]:
  if name and (P/name).exists():(P/name).replace(H/name)
 new=go((old['origin'],old['destination'],old['date']));sanitize=lambda x:{k:v for k,v in x.items() if k not in ['seller_search_id','payload']};out.append(dict(query_id=new['id'],failed_attempt=sanitize(old),retry_attempt=sanitize(new)));(P.parent/'seller_query_retries.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
 if new.get('search_status')==429:
  print('Publisher still requests Retry later; stopped.',flush=True);break
 time.sleep(2)
print('RETRIED',len(out),'successful',sum(r['retry_attempt'].get('search_status')==200 and r['retry_attempt'].get('results_status')==200 for r in out),flush=True)
