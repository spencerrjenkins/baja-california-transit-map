#!/usr/bin/env python3
"""Read-only reconciliation review; never modifies the root EnRuta bundle."""
import json,ast,re
from pathlib import Path
from shapely.geometry import shape,LineString
from shapely.ops import transform
from pyproj import Transformer
H=Path(__file__).resolve().parent;R=H.parents[1];T=Transformer.from_crs(4326,32611,always_xy=True).transform
base=json.loads((R/'data/canonical.json').read_text());exp=json.loads((H/'bundle.json').read_text());routes={r['id']:r for r in base['routes']};routes.update({r['id']:r for r in exp['routes']});pats={p['id']:p for p in base['route_patterns']}
for p in exp['patterns']:pats[p['id']]=p
for p in exp['updates']['patterns']:pats.setdefault(p['id'],{}).update(p)
for r in exp['updates']['routes']:routes.setdefault(r['id'],{}).update(r)
for rid in ['tj_avclp','tj_avcna']:
 if rid not in routes:routes[rid]={'id':rid,'name':rid}
shapes=[]
for p in pats.values():
 if not p['id'].startswith('enruta_') and p.get('geometry') and p['geometry']['type'] in ['LineString','MultiLineString']:
  g=transform(T,shape(p['geometry']));shapes.append((p['route_id'],p['id'],g,g.buffer(75)))
order=json.loads((R/'research/expansion_core/cache/enruta_routes.routes.json').read_text());facts=json.loads((R/'research/expansion_core/cache/enruta_route_facts.json').read_text());a=ast.parse((R/'research/expansion_core/build_enruta.py').read_text());targets=next(ast.literal_eval(n.value) for n in a.body if isinstance(n,ast.Assign) and any(isinstance(x,ast.Name) and x.id=='TARGETS' for x in n.targets));out=[]
for i,(o,target) in enumerate(zip(order,targets)):
 d=facts[o['id']]['facts'];cc=d['route_coordinates'][0]['coordinates'];cc=json.loads(cc) if isinstance(cc,str) else cc;ls=transform(T,LineString(cc));bb=ls.buffer(75);candidates=[]
 for rid,pid,g,buff in shapes:
  if not ls.envelope.intersects(g.envelope):continue
  ov=ls.intersection(buff).length/max(ls.length,1);ov2=g.intersection(bb).length/max(g.length,1);score=2*ov*ov2/max(ov+ov2,1e-9)
  candidates.append({'route_id':rid,'route_name':routes.get(rid,{}).get('name'),'pattern_id':pid,'harmonic_overlap_within75m':round(score,3),'enruta_fraction_near_shape':round(ov,3),'existing_fraction_near_enruta':round(ov2,3)})
 candidates.sort(key=lambda x:x['harmonic_overlap_within75m'],reverse=True)
 out.append({'source_index':i,'source_id':o['id'],'source_name':d['name'].strip(),'source_transport_type':d['transport_type'],'current_target_route_id':target,'current_target_name':routes.get(target,{}).get('name'),'source_coordinate_bounds':list(LineString(cc).bounds),'candidates':candidates[:5]})
(H/'enruta_review_candidates.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
for x in out:print(x['source_index'],x['source_name'],'=>',[(c['route_id'],c['harmonic_overlap_within75m']) for c in x['candidates'][:3]])
