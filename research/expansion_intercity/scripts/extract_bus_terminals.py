import osmium,json,time
from pathlib import Path
from shapely.geometry import Polygon,LineString
P=Path(__file__).resolve().parents[1];ROOT=P.parents[1]
class H(osmium.SimpleHandler):
 def __init__(self):super().__init__();self.out=[];self.nodes=[]
 def node(self,n):
  t=dict(n.tags)
  if t.get('amenity')=='bus_station' and -118<n.location.lon<-98 and 19<n.location.lat<33.1:self.nodes.append(dict(osm_type='node',osm_id=n.id,lon=n.location.lon,lat=n.location.lat,tags=t))
 def way(self,w):
  tags=dict(w.tags)
  if tags.get('amenity')!='bus_station' and not(tags.get('public_transport')=='station' and tags.get('bus')=='yes'):return
  try:
   cs=[(n.lon,n.lat) for n in w.nodes]
   if not cs or not(-118<cs[0][0]<-98 and 19<cs[0][1]<33.1):return
   poly=Polygon(cs) if cs[0]==cs[-1] and len(cs)>=4 else LineString(cs);p=poly.representative_point();self.out.append(dict(osm_type='way',osm_id=w.id,lon=p.x,lat=p.y,location_precision='mapped_terminal_feature_representative_point_not_entrance',tags=tags,geometry=dict(type='Polygon' if cs[0]==cs[-1] else 'LineString',coordinates=[cs] if cs[0]==cs[-1] else cs)))
  except (osmium.InvalidLocationError,ValueError):pass
if __name__=='__main__':
 h=H();idx=P/'cache/terminal_node_index.bin';idx.unlink(missing_ok=True);start=time.monotonic();h.apply_file(str(ROOT/'research/expansion_core/cache/mexico-latest.osm.pbf'),locations=True,idx='sparse_file_array,'+str(idx),filters=[osmium.filter.KeyFilter('amenity','public_transport')]);(P/'osm_terminal_ways.json').write_text(json.dumps(h.out,ensure_ascii=False,indent=2));(P/'osm_terminal_nodes.json').write_text(json.dumps(h.nodes,ensure_ascii=False,indent=2));idx.unlink(missing_ok=True);print('COMPLETE',len(h.out),time.monotonic()-start)
