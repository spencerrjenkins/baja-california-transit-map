"""Road reference only around published operator points and evidenced inland
itinerary. This does not create passenger routes or boarding locations."""
import osmium,json,math
from pathlib import Path
P=Path(__file__).resolve().parents[1];ROOT=P.parents[1]
OFF=json.load(open(P/'cache/odm_coverage_1d63c5089a51.txt'))['info'];ids={'209','208','213','207','206','205','203','202','201','204','199','198','200','314','195','196','197','194','193','192','191','161','185','186','187','150','181','81','146','85','183','182'};centers=[(float(r['longitud']),float(r['latitud'])) for r in OFF if r['id'] in ids]
ROAD={'motorway','trunk','primary','secondary','tertiary','residential','unclassified','living_street','service','motorway_link','trunk_link','primary_link','secondary_link','tertiary_link'}
class H(osmium.SimpleHandler):
 def __init__(self):super().__init__();self.rows=[]
 def way(self,w):
  t=dict(w.tags)
  if t.get('highway') not in ROAD or (t.get('access') in ['private','no'] and t.get('bus') not in ['yes','designated']):return
  try:
   x,y=w.nodes[0].lon,w.nodes[0].lat
   near=any(abs(y-b)<.015 and abs(x-a)*math.cos(math.radians(y))<.015 for a,b in centers)
   inland=-103.6<x<-100.7 and 19.3<y<20.6 and t.get('highway') not in ['residential','unclassified','living_street','service']
   if not(near or inland):return
   cs=[[n.lon,n.lat] for n in w.nodes]
   if len(cs)>1:self.rows.append(dict(type='Feature',id=w.id,geometry=dict(type='LineString',coordinates=cs),properties=dict(osm_way_id=w.id,node_ids=[n.ref for n in w.nodes],in_intercity_city_detail=True,**t)))
  except (osmium.InvalidLocationError,IndexError):pass
h=H();idx=P/'cache/city_road_node_index.bin';idx.unlink(missing_ok=True);h.apply_file(str(ROOT/'research/expansion_core/cache/mexico-latest.osm.pbf'),locations=True,idx='sparse_file_array,'+str(idx),filters=[osmium.filter.KeyFilter('highway')]);(P/'intercity_city_roads.geojson').write_text(json.dumps(dict(type='FeatureCollection',features=h.rows),ensure_ascii=False));idx.unlink(missing_ok=True);print(len(h.rows))
