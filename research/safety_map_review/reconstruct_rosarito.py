#!/usr/bin/env python3
"""Map only source-named road subsequences from official Rosarito itineraries.

The source is2020. Geometry does not imply current operation. Never fill an
unmatched road or endpoint with a generic shortest-path route.
"""
import importlib.util,json,collections,re,unicodedata,hashlib
from pathlib import Path
import networkx as nx
from pyproj import Geod
D=Path(__file__).resolve().parent;ROOT=D.parents[1];GEO=Geod(ellps='WGS84')
spec=importlib.util.spec_from_file_location('ens_reconstruction',ROOT/'research/expansion_south/reconstruct_concessions.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
def norm(s):
 s=module.norm(s)
 aliases={'BENITO JUAREZ NORTE':'JUAREZ','JUAREZ NORTE':'JUAREZ','5 MAYO':'CINCO MAYO','5 MAYO':'CINCO MAYO','7 LEYES':'SIETE LEYES','CARRETERA LIBRE TIJUANA ENSENADA':'LIBRE TIJUANA ENSENADA','LIBRE ENSENADA TIJUANA':'LIBRE TIJUANA ENSENADA','LIBRE ROSARITO ENSENADA':'LIBRE TIJUANA ENSENADA','BOULEVARD SHARP':'SHARP','ALTA TENSION':'GABRIEL LEYVA','MANUEL LEYVA':'GABRIEL LEYVA','BLVD POPOTLA':'POPOTLA','RAMPA QUETZALCOATL':'QUETZALCOATL','LOMA SUR':'LOMAS SUR','DON MANUEL BARCE':'DON MANUEL BARCENA','DON MANUEL BARCENAS':'DON MANUEL BARCENA','VILLA LOBOS':'VILLALOBOS'}
 return aliases.get(s,s)
def main():
 features=json.loads((ROOT/'research/expansion_core/roads_mexico.geojson').read_text())['features'];fs=[]
 for f in features:
  xy=f['geometry']['coordinates']
  if any(-117.2<q[0]<-116.78 and 32.08<q[1]<32.50 for q in xy):fs.append(f)
 graphs={};names=collections.defaultdict(list);coords={}
 for f in fs:
  p=f['properties'];ns=p['node_ids'];xy=f['geometry']['coordinates'];coords.update(zip(ns,xy))
  labels=[]
  for field in ['name','alt_name','official_name','short_name']:
   labels.extend(v for v in p.get(field,'').split(';') if v)
  if re.search(r'(^|[; ])(?:MEX[ -]?)?1($|[; ])',str(p.get('ref',''))) and '1D' not in str(p.get('ref','')):labels.append('Carretera Libre Tijuana Ensenada')
  for label in set(labels):names[norm(label)].append(f)
 for name,ways in names.items():
  graph=nx.DiGraph()
  for f in ways:
   p=f['properties'];ns=p['node_ids'];xy=f['geometry']['coordinates'];one=p.get('oneway')
   for a,b,ca,cb in zip(ns,ns[1:],xy,xy[1:]):
    length=abs(GEO.inv(*ca,*cb)[2]);graph.add_node(a);graph.add_node(b)
    if one!='-1':graph.add_edge(a,b,weight=length,way_id=p['osm_way_id'])
    if one not in ['yes','1','true'] and p.get('junction')!='roundabout':graph.add_edge(b,a,weight=length,way_id=p['osm_way_id'])
  graphs[name]=graph
 rows=json.loads((D/'rosarito_itineraries.json').read_text());out=[]
 for row in rows:
  for direction,key in [('outbound','outbound_roads'),('inbound','inbound_roads')]:
   if not row[key]:continue
   roads=[dict(source_text=n,normalized=None if any(x in n.lower() for x in ['sin nombre','principal fraccionamiento','puente de acceso']) else norm(n)) for n in row[key]]
   r=module.reconstruct(dict(route_id=row['route_id'],direction=direction,named_road_sequence=roads,pdf_pages=row['pdf_pages'],return_same_streets_explicit=row['return_same_streets_explicit']),graphs,coords)
   # A current divided-road topology can require a long U-turn loop that the
   # old text never establishes. Retain that mismatch as a gap, not a bus path.
   rejected=[];segments=[]
   for segment in r['mapped_segments']:
    direct=abs(GEO.inv(*segment['coordinates'][0],*segment['coordinates'][-1])[2])
    if segment['length_m']>3000 and segment['length_m']>3*direct+300:rejected.append(dict(road=segment['road'],length_m=segment['length_m'],endpoint_distance_m=direct,reason='Long current-road detour not established by historical text'))
    else:segments.append(segment)
   chains=[]
   for segment in segments:
    if chains and segment['road_sequence_index']==chains[-1]['last_index']+1 and segment['nodes'][0]==chains[-1]['nodes'][-1]:
     c=chains[-1];c['nodes']+=segment['nodes'][1:];c['coordinates']+=segment['coordinates'][1:];c['length_m']+=segment['length_m'];c['last_index']=segment['road_sequence_index'];c['osm_way_ids']+=segment['osm_way_ids']
    else:chains.append(dict(segment,last_index=segment['road_sequence_index']))
   r['mapped_segments']=segments;r['geometry_chains']=[c for c in chains if c['length_m']>=200 and len(c['coordinates'])>=3];r['geometry_length_m']=sum(c['length_m'] for c in r['geometry_chains']);r['rejected_current_road_detours']=rejected
   # Preserve source-matched disconnected segments as disconnected parts.
   r['geometry']={'type':'MultiLineString','coordinates':[c['coordinates'] for c in r['geometry_chains']]} if r['geometry_chains'] else None
   out.append(r)
 (D/'rosarito_reconstruction.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
 stats=[dict(route_id=r['route_id'],direction=r['direction'],named_roads=r['named_road_count'],matched_roads=r['matched_road_names'],mapped_km=round(r['geometry_length_m']/1000,3),disconnected_chains=len(r['geometry_chains'])) for r in out]
 (D/'rosarito_reconstruction_summary.json').write_text(json.dumps(dict(reference_way_count=len(fs),source='Official2020named-itineraries; current OSMreference, no gap routing',patterns=stats),ensure_ascii=False,indent=2));print(json.dumps(stats,indent=2),flush=True)
if __name__=='__main__':main()
