import osmium,json
from pathlib import Path
P=Path(__file__).resolve().parents[1];ROOT=P.parents[1]
class H(osmium.SimpleHandler):
 def __init__(self):super().__init__();self.rows=[]
 def node(self,n):
  t=dict(n.tags)
  if t.get('name') and t.get('place') in ['city','town','village'] and -118<n.location.lon<-98 and 19<n.location.lat<33.1:self.rows.append(dict(id=n.id,lon=n.location.lon,lat=n.location.lat,tags=t,role='Road reconstruction control locality only; never a terminal or boarding point.'))
h=H();h.apply_file(str(ROOT/'research/expansion_core/cache/mexico-latest.osm.pbf'),filters=[osmium.filter.KeyFilter('place')]);(P/'osm_intercity_place_controls.json').write_text(json.dumps(h.rows,ensure_ascii=False,indent=2));print(len(h.rows))
