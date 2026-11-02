from query_seller import go,P
import concurrent.futures,json
# These city-pairs are published carrier/reseller services or specific prior
# inventory leads, not inferred by combining the city menu.
pairs=[('tijuana','ensenada'),('tijuana','mexicali'),('mexicali','san-luis-rio-colorado'),('tijuana','san-luis-rio-colorado'),('ensenada','san-luis-rio-colorado'),('tijuana','guadalajara'),('mexicali','guadalajara'),('ensenada','mazatlan'),('ensenada','culiacan'),('tijuana','los-mochis'),('tijuana','culiacan'),('mexicali','los-mochis'),('mexicali','guasave'),('mexicali','culiacan'),('mexicali','hermosillo'),('tijuana','la-paz'),('ensenada','la-paz'),('tijuana','guerrero-negro'),('ensenada','guerrero-negro'),('mexicali','san-felipe')]
dates=['2026-11-03','2026-11-07','2026-11-08','2026-11-09','2026-11-16']
jobs=[(a,b,dt) for o,d in pairs for a,b in [(o,d),(d,o)] for dt in dates]
if __name__=='__main__':
 rows=list(concurrent.futures.ThreadPoolExecutor(max_workers=3).map(go,jobs));(P/'expanded_query_manifest.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));print('COMPLETE',len(rows),sum(x.get('trip_count',0) for x in rows),flush=True)
