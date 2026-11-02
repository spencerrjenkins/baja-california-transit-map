import requests,json,pathlib,time
q='[out:json][timeout:80];relation["route"~"bus|share_taxi|minibus"](31.55,-116.95,32.25,-116.20);out geom;'
for host in ['https://overpass-api.de/api/interpreter','https://overpass.kumi.systems/api/interpreter']:
 try:
  r=requests.get(host,params={'data':q},headers={'User-Agent':'BajaCaliforniaTransitResearch/1.0 (local noncommercial research; OpenAI Codex)'},timeout=100,verify=False)
  if r.status_code==200:
   d=r.json();pathlib.Path('research/municipal_gis/osm_ensenada.json').write_text(json.dumps(d));print(host,'elements',len(d.get('elements',[])));print([(x['id'],x.get('tags')) for x in d.get('elements',[])]);break
  print(r.status_code,r.text[:100])
 except Exception as e: print(str(e))
