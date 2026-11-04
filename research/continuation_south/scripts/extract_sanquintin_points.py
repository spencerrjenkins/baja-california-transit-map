import osmium,json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1];R=P.parents[1];N={};found=[]
class H(osmium.SimpleHandler):
 def node(self,n):
  if n.location.valid() and -116.2<n.location.lon<-115.7 and 30.3<n.location.lat<30.9:
   N[n.id]=(n.location.lon,n.location.lat)
   name=n.tags.get('name','')
   if name and any(a in name.lower() for a in ['justicia','cejum','lázaro','lazaro','pacífico','pacifico','amilpa']):found.append({'type':'node','id':n.id,'lon':n.location.lon,'lat':n.location.lat,'tags':dict(n.tags)})
 def way(self,w):
  name=w.tags.get('name','')
  if name and any(a in name.lower() for a in ['justicia','cejum','lázaro','lazaro','pacífico','pacifico','amilpa']):
   pts=[N[n.ref] for n in w.nodes if n.ref in N]
   if pts:found.append({'type':'way','id':w.id,'coordinates':pts,'tags':dict(w.tags)})
h=H();h.apply_file(str(R/'research/expansion_core/cache/mexico-latest.osm.pbf'));(P/'sanquintin_named_features.json').write_text(json.dumps(found,ensure_ascii=False,indent=2));print(json.dumps(found,ensure_ascii=False)[:6000])
