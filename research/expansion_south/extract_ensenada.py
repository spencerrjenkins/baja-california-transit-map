"""Recover source-backed Ensenada map paths; preserve catalog identities and rights.
Raw website/application materials remain local research caches, outside deliverables.
"""
import json,re,pathlib,hashlib,concurrent.futures,requests,copy
from bs4 import BeautifulSoup
D=pathlib.Path(__file__).parent; C=D/'cache';C.mkdir(exist_ok=True);DATE='2026-11-01'
BASE=json.load(open(D.parent/'municipal_gis/bundle.json'))
B={k:[] for k in ['sources','operators','routes','patterns','stops','pattern_stops','schedules','fares','gaps','coverage','field_evidence','reconciliation','inventory_leads']}
manifest=[]
def fetch(slug):
 url='https://ruteamx.app/rutas/'+slug
 r=requests.get(url,timeout=60);r.raise_for_status();p=C/('rutea_'+slug+'.html');p.write_text(r.text)
 return slug,p,r.url
slugs=['ruta-violeta','amp-indeco','popular-juarez','6to-ayuntamiento','chapultepec','aguilas-89','villas-4','ensenada-sauzal','buena-vista-ensenada','flores-paraiso','ensenada-san-miguel','ensenada-buena-vista']
for slug,p,url in concurrent.futures.ThreadPoolExecutor(max_workers=4).map(fetch,slugs):
 text=p.read_text();props={}
 for arr in re.findall(r'self\.__next_f\.push\((.*?)\)</script>',text):
  try:a=json.loads(arr)
  except (ValueError,TypeError):continue
  if len(a)<2 or not isinstance(a[1],str):continue
  t=a[1]
  for match in re.finditer(r'\{"routeId"|\{"path"',t):
   try:o,_=json.JSONDecoder().raw_decode(t[match.start():]);props.update(o)
   except (ValueError,TypeError):pass
 if not props.get('path'):raise RuntimeError('No source path '+slug)
 rid='mg_route_ens_'+slug.replace('-','_');pid=rid+'_catalog';sid='mg_src_rutea_'+slug.replace('-','_')
 route=copy.deepcopy(next(x for x in BASE['routes'] if x['id']==rid));pattern=copy.deepcopy(next(x for x in BASE['patterns'] if x['id']==pid));src=copy.deepcopy(next(x for x in BASE['sources'] if x['id']==sid))
 coords=[[v['lng'],v['lat']] for v in props['path']]
 assert all(-117<x<-115 and 30<y<33 for x,y in coords)
 route.update(geometry_class='source_vector',geometry_restriction='Source-specific copyright retained. Attributed factual route coordinates extracted from public map; no open-data license or general reuse permission asserted.',geometry_completeness='complete_source_catalog_path; current operating correspondence unverified',verification_date=DATE)
 route['notes'] += ' Public page checked again for this expansion. Published geographic route path is retained with attribution; source copyright, calendar, direction and currentness remain separate. No app software, basemap or route image is redistributed.'
 pattern.update(geometry={'type':'LineString','coordinates':coords},geometry_class='source_vector',source_pattern_id=props['routeId'],geometry_confidence='Independent catalog vector; street/turn detail preserved exactly; source orientation is not interpreted as a guaranteed operating direction.',notes='Complete public catalog path retained exactly without reversal, road routing, or point interpolation. May represent one direction, a loop or combined directions; no opposite-direction pattern invented. Ordered source stops remain in original pattern_stops table. Calendar/currentness unverified.',geometry_method='Public page Next.js serialized path array; lat/lng converted to GeoJSON lng/lat.',geometry_coordinate_count=len(coords))
 src.update(url=url,retrieved_at=DATE,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),rights='© Rutea MX, all rights reserved. No explicit open-data license located. Source rights retained; attributed factual route/path and stop coordinates in this research compilation are not offered under an open license. Application code, basemap imagery, website layout and source screenshots are not redistributed.',notes='Full public page reopened and map path extracted. Footer Términos de uso links Apple standard application EULA; privacy page concerns personal data. Neither is presented as a general data redistribution grant. No claim of independent operation observation. The footer year is not a route effective date.')
 B['routes'].append(route);B['patterns'].append(pattern);B['sources'].append(src)
 B['gaps'].append({'id':rid+'_license','kind':'rights','entity_id':rid,'description':'Previous blanket geometry omission superseded: public factual map coordinates are now retained with attribution and source-specific copyright. No open-data reuse license has been established.','required_action':'Retain attribution/source rights; obtain explicit license for broader republication or commercial reuse of source-derived database.','source_ids':[sid],'status':'geometry_withholding_superseded_rights_retained'})
 B['field_evidence'].append({'id':'sx_ev_'+pid+'_geometry','entity_type':'pattern','entity_id':pid,'field_group':'geometry; source pattern ID; coordinate sequence','source_ids':[sid],'evidence_type':'source_vector','retrieved_at':DATE,'locator':'Next.js routeId/path/stops public page payload','interpretation':'Exact source vector; no inferred opposite direction or current operating calendar.'})
 B['reconciliation'].append({'id':'sx_reconcile_'+pid,'canonical_route_id':rid,'pattern_id':pid,'source_id':sid,'disposition':'Existing source identity preserved; previously withheld path now mapped with attribution and retained source rights.'})
 manifest.append({'url':url,'path':str(p),'sha256':src['sha256'],'retrieved_at':DATE,'route_id':rid,'pattern_id':pid,'coordinate_count':len(coords),'stop_count':len(props.get('stops',[]))})
print('Recovered',len(B['patterns']),'source vectors;',sum(x['coordinate_count'] for x in manifest),'coordinates')
(D/'ensenada_vectors.json').write_text(json.dumps(B,ensure_ascii=False,indent=2)+'\n')
(D/'retrieval_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
