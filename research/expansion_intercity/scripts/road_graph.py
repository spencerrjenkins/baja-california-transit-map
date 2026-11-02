"""OSM road reference helper. It is NOT bus-service evidence or a bus router.
Only use after source road itinerary is established; record missing urban portions.
Exact original vertices are retained, connected only by shared OSM node IDs.
"""
import collections,json,math,pickle
from pathlib import Path
import networkx as nx
from shapely import STRtree,Point
ROOT=Path(__file__).resolve().parents[3];P=Path(__file__).resolve().parents[1]
def metres(a,b):
 x=(a[0]-b[0])*math.cos(math.radians((a[1]+b[1])/2));y=a[1]-b[1];return math.hypot(x,y)*111195
class Roads:
 def __init__(self):
  print('Loading exact OSM reference ways',flush=True);fs=json.load(open(ROOT/'research/expansion_core/roads_mexico.geojson'))['features'];extra=P/'intercity_city_roads.geojson';fs+=json.load(open(extra))['features'] if extra.exists() else [];self.ways={}
  for f in fs:
   p=f['properties'];pts=f['geometry']['coordinates'];x,y=pts[0][:2];h=p.get('highway','')
   if p.get('in_intercity_city_detail') or (-117.6<x<-98 and 19<y<33.1 and (h in ['motorway','trunk','primary','motorway_link','trunk_link','primary_link'] or (x<-112 and h in ['secondary','tertiary','secondary_link','tertiary_link']))):self.ways[p['osm_way_id']]=f
  del fs;freq=collections.Counter(n for f in self.ways.values() for n in f['properties']['node_ids']);self.g=nx.DiGraph();self.coords={};self.edges={}
  for wid,f in self.ways.items():
   p=f['properties'];ns=p['node_ids'];ps=f['geometry']['coordinates'];cuts=[0]+[i for i in range(1,len(ns)-1) if freq[ns[i]]>1]+[len(ns)-1]
   for ia,ib in zip(cuts,cuts[1:]):
    if ia==ib:continue
    u,v=ns[ia],ns[ib];cs=ps[ia:ib+1];length=sum(metres(a,b) for a,b in zip(cs,cs[1:]));self.coords[u]=ps[ia];self.coords[v]=ps[ib];one=p.get('oneway','');forward=one!='-1';backward=one not in ['yes','1','true'] and p.get('junction')!='roundabout' and not(p.get('highway')=='motorway' and one!='no')
    for a,b,pts2 in ([(u,v,cs)] if forward else [])+([(v,u,list(reversed(cs)))] if backward else []):
     if self.g.has_edge(a,b) and self.g[a][b]['length']<=length:continue
     self.g.add_edge(a,b,length=length,ref=p.get('ref',''),highway=p.get('highway'),way_id=wid,coords=pts2)
  self.nodes=list(max(nx.strongly_connected_components(self.g),key=len));self.tree=STRtree([Point(self.coords[n]) for n in self.nodes]);print('Graph',len(self.ways),len(self.g),self.g.number_of_edges(),flush=True)
 def nearest(self,xy,allowed=None):
  if allowed:
   candidates=[n for n in self.nodes if any(self._refok(d.get('ref',''),allowed) for _,_,d in self.g.out_edges(n,data=True))]
   return min(candidates,key=lambda n:metres(xy,self.coords[n]))
  return self.nodes[int(self.tree.nearest(Point(xy)))]
 def _refok(self,ref,allowed):return bool(set(str(ref).replace(';',' ').split())&allowed)
 def route(self,xy0,xy1,allowed,via=None):
  controls=[xy0]+(via or [])+[xy1];nodes=[self.nearest(x) for x in controls];out=[];wayids=[];dist=0
  def weight(u,v,d):
   ref=d.get('ref','');cost=1 if self._refok(ref,allowed) else 100 if ref else 8
   if d['highway'].endswith('_link'):cost=min(cost,2)
   return d['length']*cost
  for u,v in zip(nodes,nodes[1:]):
   path=nx.shortest_path(self.g,u,v,weight=weight)
   for a,b in zip(path,path[1:]):
    e=self.g[a][b];out.extend(e['coords'] if not out else e['coords'][1:]);wayids.append(e['way_id']);dist+=e['length']
  max_spacing=max(metres(a,b) for a,b in zip(out,out[1:]))
  return dict(geometry={'type':'LineString','coordinates':out},road_length_km=round(dist/1000,3),maximum_original_vertex_spacing_metres=round(max_spacing,1),osm_way_ids=list(dict.fromkeys(wayids)),endpoint_reference_offsets_m=[round(metres(xy0,out[0]),1),round(metres(xy1,out[-1]),1)],controls=controls,graph_nodes=nodes,allowed_highway_references=sorted(allowed))
if __name__=='__main__':
 r=Roads();(P/'cache/road_graph.pkl').write_bytes(pickle.dumps(r));print('Saved')
