from query_clickbus import go,P,C
import concurrent.futures,json
# Material published corridor/terminal leads, expanded from BC/ABC/GAP/GEB
# rosters and the master rural/peninsula search checklist. Not an all-to-all
# destination product, and no-service is never inferred from an empty result.
TJ='tijuana';EN='ensenada';MX='mexicali-bc-todas-las-terminales';TE='tecate-bc-(todas-las-terminales)';AP='aeropuerto-internacional-tijuana-bc';SQ='terminal-acn-san-quintin-bc';ER='el-rosariobc';GN='guerrero-negro-bcs';SR='santa-rosalia-bc';LP='central-de-autobuses-la-paz-malecon';LS='bajacaliforniasur-la-paz-serdan_bjc';CS='bajacaliforniasur-cabo-san-lucas_bjc';SL='san-luis-rio-colorado-son-todas-las-terminales';SO='sonoyta-son-todas-las-terminales';HM='hermosillo-son(todas-las-terminales)';GD='guadalajara-jal-(todas-las-terminales)';CM='central-del-norte-ciudad-de-mexico-df';RO='rosarito-bc-(todas-las-terminales)'
pairs=set()
for a,ds in [(TJ,[EN,MX,TE,SQ,ER,GN,SR,LP,LS,CS,SL,HM,GD,CM]),(EN,[MX,TE,AP,SQ,ER,GN,SR,LP,LS,CS,SL,HM,GD,CM]),(MX,[TE,SL,SO,HM,GD,CM,LP]),(AP,[MX,TE,RO,TJ])]:
 for d in ds:pairs.add((a,d));pairs.add((d,a))
# Every requested slug must be a real option from the public initial form.
places=json.load(open(C/'clickbus_public_873831b92be3.txt'))['places'];valid={r['slug'] for r in places};assert all(a in valid and b in valid for a,b in pairs)
(P/'clickbus_query_pairs.json').write_text(json.dumps([dict(origin_slug=a,destination_slug=b) for a,b in sorted(pairs)],ensure_ascii=False,indent=2))
dates=['2026-11-03','2026-11-07','2026-11-08','2026-11-09','2026-11-16'];jobs=[(a,b,dt) for dt in dates for a,b in sorted(pairs)]
if __name__=='__main__':
 print('JOBS',len(jobs),'pairs',len(pairs),flush=True);rows=list(concurrent.futures.ThreadPoolExecutor(max_workers=2).map(go,jobs));(P/'clickbus_query_index.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));print('COMPLETE',len(rows),sum(r.get('single_part_offer_count',0) for r in rows),flush=True)
