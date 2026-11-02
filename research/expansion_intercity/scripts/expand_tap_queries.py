from query_tap_public import go,C,P
import json,requests,concurrent.futures,re
names={x['code']:x['name'] for x in json.loads((C/'tap_current_origin_options.json').read_text()) if re.fullmatch('[A-Z0-9]{2,4}',x['code'])}
# Only currently public listed destinations and explicitly listed return pairs.
bc={'TIJ','MXL','SPC'};pairs=set();retrievals=[]
for o in sorted(names):
 f=C/('tap_current_dest_'+o+'.json')
 if not f.exists():
  r=requests.get('https://tap.com.mx/appTap5/destinos3aa/'+o+'.json',timeout=30);f.write_bytes(r.content);retrievals.append(dict(origin_code=o,url=r.url,status=r.status_code,file=f.name))
 try:q=json.loads(f.read_text())
 except:continue
 if isinstance(q,dict):print('DICT',o,list(q));continue
 for x in q:
  # Inspect public JSON field conventions, not arbitrary guessed pair products.
  d=x.get('id');n=x.get('value')
  if d is None:
   print('FIELDS',o,x);break
  names.setdefault(d,n or d)
  if (o in bc or d in bc) and o!=d:pairs.add((o,d))
(P/'tap_catalog_retrievals.json').write_text(json.dumps(retrievals,ensure_ascii=False,indent=2))
(P/'tap_current_pairs.json').write_text(json.dumps([dict(origin_code=o,destination_code=d,origin=names[o],destination=names[d]) for o,d in sorted(pairs)],ensure_ascii=False,indent=2))
if __name__=='__main__':
 dates=['2026-11-03','2026-11-07','2026-11-08','2026-11-09','2026-11-16']
 jobs=[(o,d,dt,names[o],names[d]) for dt in dates for o,d in sorted(pairs)]
 print('JOBS',len(jobs),'pairs',len(pairs),flush=True)
 rows=list(concurrent.futures.ThreadPoolExecutor(max_workers=2).map(go,jobs));(P/'tap_query_index.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));print('COMPLETE',len(rows),sum(x.get('trip_count',0) for x in rows),flush=True)
