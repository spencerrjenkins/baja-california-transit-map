#!/usr/bin/env python3
"""Reconstruct only exact named-road subsequences of published Ensenada derroteros.

Road topology is a geometric reference, not evidence of bus service. The 2018
municipal resolution establishes the named itinerary; current operation remains
separate. No generic router fills unnamed or unmatched gaps; no stops invented.
"""
import json,re,pathlib,unicodedata,collections,math,hashlib
import networkx as nx
from pyproj import Geod
D=pathlib.Path(__file__).parent;C=D/'cache';GEO=Geod(ellps='WGS84')

def norm(s):
 s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().upper().replace('0','O')
 s=re.sub(r'^(?:CALLE|AVENIDA|AV\.?|BOULEVARD|BULEVAR|BLVD\.?|CALZADA|EJE|CARRETERA)\s+','',s.strip())
 s=re.sub(r'\b(?:DE|DEL|LA|LAS|LOS|EL)\b',' ',s);s=re.sub(r'[^A-Z0-9 ]',' ',s);s=' '.join(s.split())
 aliases={'BENITO JUAREZ':'JUAREZ','JUAN ALDAMA':'ALDAMA','JOSE MARIA MORELOS':'MORELOS','JOSE MA MORELOS':'MORELOS','JOSE MARIA IGLESIAS':'JOSE MA IGLESIAS','JOSE DE JESUS CLARK FLORES':'JOSE CLARK FLORES','JESUS CLARK FLORES':'JOSE CLARK FLORES','DECIMA':'DIEZ','DECIMO':'DIEZ','NOVENA':'NUEVE','SEXTA':'SEIS','SEPTIMA':'SIETE','OCTAVA':'OCHO','QUINTA':'CINCO','CUARTA':'CUATRO','SEGUNDA':'DOS','PRIMERA':'UNO','TERCERA':'TRES','CORTEZ':'CORTEZ','COCHIMIES':'COCHIMI','DAVID SOKOLOW':'SOKOLOW','SAN SOKOLOW':'SOKOLOW','SAN RAFAEL':'SAN RAFAEL'}
 return aliases.get(s,s)

def parse():
 text=(C/'ensenada_gazette2018_2.txt').read_text()
 ms=list(re.finditer(r'(?m)^(\d{1,2})\.\-\s*(.+?)\s+- -',text));rows=[]
 for i,m in enumerate(ms):
  block=text[m.end():ms[i+1].start() if i+1<len(ms) else text.find('CUARTO.- Del análisis',m.end())]
  end=block.find('EQUIPO:');itinerary=block[:end] if end>=0 else block
  equipment=block[end:] if end>=0 else ''
  pages=[int(v) for v in re.findall(r'=== PDF PAGE (\d+) ===',text[:m.start()])];page=pages[-1]
  # Preserve raw PDF text; route extraction excludes repetitive page headings.
  itinerary=re.sub(r'=== PDF PAGE \d+ ===\s*\d+\s*XXII Ayuntamiento Constitucional de Ensenada B.C\s*2016 [–-] 2019',' ',itinerary)
  itinerary=' '.join(itinerary.split());itinerary=re.sub(r'(?:\s-){3,}',' ',itinerary).strip(' -')
  name=m.group(2).replace('L0MITAS','LOMITAS').strip();operator='rojo_blanco' if i<37 else 'amarillo_blanco'
  roads=[]
  # Every extracted element remains available for manual review. Parenthetical
  # annotations and source ambiguity are never interpreted as a road link.
  roadre=r'\b(?:CALLE|AVENIDA|AV\.|BOULEVARD|BULEVAR|BLVD\.?|CALZADA|EJE|LIBRAMIENTO|CARRETERA)\s+(.+?)(?=,|\bPOR EST[AE]\b|\bCONTINUANDO\b|\bHASTA\b|\bRETORNO\b|\bRETORNANDO\b|\bLLEGANDO\b|\bEN LA\b|\bEN EL\b|\bY CALLE\b|\bY AV\.|[.;]|$)'
  for r in re.finditer(roadre,itinerary):
   original=r.group(0).strip();label=r.group(1).strip()
   # Stop at descriptions whose road identity is not stated.
   if any(v in label for v in ['SIN NOMBRE','HACIENDO','MANIOBRA','PROBABLEMENTE']):roads.append({'source_text':original,'normalized':None});continue
   label=re.sub(r'\s+(?:A LA (?:DERECHA|IZQUIERDA)|DONDE|DEL POBLADO|HACIA|INICIANDO|PARA|AL LLEGAR|SECCION|DE LA COLONIA).*','',label)
   label=label.strip(' ()"');n=norm(label)
   if roads and n==roads[-1]['normalized']:continue
   roads.append({'source_text':original,'normalized':n})
  rows.append(dict(source_route_number=m.group(1),name=name,operator=operator,pdf_page=page,itinerary_original=itinerary,equipment_original=' '.join(equipment.split())[:1200],named_road_sequence=roads))
 (D/'concession_itineraries.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');return rows

def load_roads():
 features=json.loads((C/'ensenada_road_reference.geojson').read_text())['features'];names=collections.defaultdict(list);coords={};dist={};graphs={}
 for f in features:
  p=f['properties'];ids=p['node_ids'];xy=f['geometry']['coordinates'];coords.update(zip(ids,xy))
  for field in ['name','alt_name','official_name','short_name']:
   for name in p.get(field,'').split(';'):
    if name:names[norm(name)].append(f)
 for name,fs in names.items():
  g=nx.DiGraph()
  for f in fs:
   p=f['properties'];ns=p['node_ids'];xy=f['geometry']['coordinates'];one=p.get('oneway')
   for a,b,ca,cb in zip(ns,ns[1:],xy,xy[1:]):
    d=abs(GEO.inv(*ca,*cb)[2]);g.add_node(a);g.add_node(b)
    if one!='-1':g.add_edge(a,b,weight=d,way_id=p['osm_way_id'])
    if one not in ['yes','1','true']:g.add_edge(b,a,weight=d,way_id=p['osm_way_id'])
  graphs[name]=g
 return graphs,coords

def reconstruct(row,graphs,coords):
 roads=row['named_road_sequence'];sets=[set(graphs[x['normalized']]) if x['normalized'] in graphs else set() for x in roads]
 intersections=[sets[i]&sets[i+1] for i in range(len(sets)-1)]
 segments=[];quality=[]
 # A segment is restricted to the explicitly named middle road between actual
 # shared-node intersections with the previous/next named roads. Where there are
 # several candidates, require one local shortest road-only solution. Large
 # ambiguous alternatives are retained as gaps rather than guessed.
 for i in range(1,len(roads)-1):
  name=roads[i]['normalized'];prev=intersections[i-1];nxt=intersections[i]
  if not prev or not nxt or not name:continue
  g=graphs[name];solutions=[]
  for a in prev:
   for b in nxt:
    if a==b:continue
    try:
     nodes=nx.shortest_path(g,a,b,weight='weight');length=sum(g[a][b]['weight'] for a,b in zip(nodes,nodes[1:]))
     # No route can imply a whole disconnected same-name locality far away.
     if length>=30 and length<=20000:solutions.append((length,nodes))
    except (nx.NetworkXNoPath,nx.NodeNotFound):pass
  if not solutions:continue
  solutions.sort(key=lambda v:v[0]);length,nodes=solutions[0]
  # Multiple nearly equal geographically separate solutions are ambiguous.
  if any(abs(s[0]-length)<max(100,length*.2) and abs(GEO.inv(*coords[s[1][0]],*coords[nodes[0]])[2])>1500 for s in solutions[1:]):continue
  segments.append({'road_sequence_index':i,'road':name,'nodes':nodes,'coordinates':[coords[n] for n in nodes],'length_m':length,'osm_way_ids':list(dict.fromkeys(g[a][b]['way_id'] for a,b in zip(nodes,nodes[1:])))})
 # Connect only adjacent source sequence pieces whose actual node is identical.
 chains=[]
 for seg in segments:
  if chains and seg['road_sequence_index']==chains[-1]['last_index']+1 and seg['nodes'][0]==chains[-1]['nodes'][-1]:
   c=chains[-1];c['nodes']+=seg['nodes'][1:];c['coordinates']+=seg['coordinates'][1:];c['length_m']+=seg['length_m'];c['last_index']=seg['road_sequence_index'];c['osm_way_ids']+=seg['osm_way_ids']
  else:chains.append(dict(seg,last_index=seg['road_sequence_index']))
 # Tiny isolated pieces are not useful route extents.
 chains=[c for c in chains if c['length_m']>=200 and len(c['coordinates'])>=3]
 row.update(matched_road_names=sum(bool(s) for s in sets),mapped_segments=segments,geometry_chains=chains,geometry_length_m=sum(c['length_m'] for c in chains),named_road_count=len(roads))
 return row

def main():
 rows=parse();graphs,coords=load_roads();rows=[reconstruct(r,graphs,coords) for r in rows]
 (D/'concession_reconstruction.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps([{'operator':r['operator'],'number':r['source_route_number'],'name':r['name'],'roads':r['named_road_count'],'matched':r['matched_road_names'],'chains':len(r['geometry_chains']),'mapped_km':round(r['geometry_length_m']/1000,2)} for r in rows],ensure_ascii=False,indent=2))
if __name__=='__main__':main()
