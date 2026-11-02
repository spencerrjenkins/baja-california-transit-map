#!/usr/bin/env python3
"""Reconstruct approximate regional roads only after source-run-linked ordered
major points exist. No shortest road path is evidence that a bus service exists.
Full advertised identity is retained where final road/terminal extent is missing.
"""
import json,pickle,sys,hashlib,math
from pathlib import Path
from pyproj import Transformer
from shapely.geometry import LineString
from shapely.ops import transform
from road_graph import Roads,metres
P=Path(__file__).resolve().parents[1];B=json.load(open(P/'bundle.json'));G=pickle.loads((P/'cache/road_graph.pkl').read_bytes());S={r['id']:r for r in B['stops']};R={r['id']:r for r in B['routes']};office={r['id']:r for r in json.load(open(P/'cache/odm_coverage_1d63c5089a51.txt'))['info']};places={r['id']:r for r in json.load(open(P/'osm_intercity_place_controls.json'))}
# These are *road controls only*. They never become invented located terminals:
# exact LMM boarding choice and ANM terminal remain unlocated in canonical stops.
road_controls={'LMM':[float(office['195']['longitud']),float(office['195']['latitud'])],'ANM':[places[3562309369]['lon'],places[3562309369]['lat']]}
F=Transformer.from_crs(4326,3857,always_xy=True).transform;I=Transformer.from_crs(3857,4326,always_xy=True).transform;cache={};audit=[];raw=[]
for p in B['patterns']:
 if not p['id'].startswith('ei_odm_'):continue
 ids=p.get('ordered_major_stop_ids',p['stop_ids']);codes=[S[x]['source_id'] for x in ids];partial='ciudad_de_mexico' in p['route_id'];excluded=[]
 # Source provides exact citysequence, but the Guadalajara–CDMX highway choice
 # and actual MexicoCity terminal remain unverified: do not invent either.
 if partial:
  idx=[i for i,c in enumerate(codes) if c in ['GDL','GD1']]
  if not idx:continue
  if p['direction']=='outbound':excluded=codes[max(idx)+1:];codes=codes[:max(idx)+1]
  else:excluded=codes[:min(idx)];codes=codes[min(idx):]
 points=[];point_codes=[];unlocated=[]
 for c in codes:
  stop=S['ei_odm_stop_'+c]
  xy=[stop['lon'],stop['lat']] if stop.get('lon') is not None else road_controls.get(c)
  if xy is None:unlocated.append(c);continue
  points.append(xy);point_codes.append(c)
 if len(points)<2:continue
 allowed={'2','2D','15','15D','14','14D','37','37D','43','43D'};out=[];ways=[];length=0;offsets=[];failed=[]
 for i,(a,b) in enumerate(zip(points,points[1:])):
  key=tuple(a+b)+tuple(sorted(allowed));z=cache.get(key)
  if z is None:
   try:z=G.route(a,b,allowed);cache[key]=z
   except Exception as e:failed.append(dict(from_code=point_codes[i],to_code=point_codes[i+1],error=type(e).__name__+': '+str(e)));continue
  if out and metres(out[-1],z['geometry']['coordinates'][0])>1:failed.append(dict(from_code=point_codes[i],to_code=point_codes[i+1],error='Disconnected reconstructed road segments; no gap bridge fabricated'));break
  out.extend(z['geometry']['coordinates'] if not out else z['geometry']['coordinates'][1:]);ways+=z['osm_way_ids'];length+=z['road_length_km'];offsets.append(dict(from_code=point_codes[i],to_code=point_codes[i+1],offsets_m=z['endpoint_reference_offsets_m']))
 if failed or len(out)<2:
  audit.append(dict(pattern_id=p['id'],status='incomplete_no_line_emitted',failures=failed));continue
 raw.append(dict(type='Feature',id=p['id'],geometry=dict(type='LineString',coordinates=out),properties=dict(route_id=p['route_id'],class_='approximate_corridor',original_road_vertices=True)))
 # Reconstruction, not authoritative source route. Unsimplified derivation and
 # immutable OSM input remain separate; tolerance preserves endpoints/major turns.
 simplified=list(transform(I,transform(F,LineString(out)).simplify(15,preserve_topology=True)).coords)
 note=' APPROXIMATE ROAD RECONSTRUCTION from actual source-run-linked ordered major city/terminal points. Main corridors follow federal2/2D and15/15D; published inland points constrain Michoacán branches. Exact toll/free choices, one-way urban approaches and platform access are unverified. This is not an observed/GPS bus trace. Original OSM road connectivity respects one-way tags; each direction calculated separately, not reversed. Output simplified at15metres inEPSG3857; immutable roadreference and unsimplified reconstruction retained. No road-derived bus duration calculated.'
 if partial:note+=' PARTIAL GEOMETRY: Tijuana–Guadalajara corridor only. Advertised CiudaddeMéxico endpoint remains in the route identity and datedtiming; Guadalajara–CDMX traveled highway and MexicoCity terminal are unresolved and not drawn.'
 if unlocated:note+=' Unlocated terminal codes excluded from road endpoints: '+','.join(unlocated)+'.'
 if any(c in road_controls for c in point_codes):note+=' LMM/ANM controls constrain regional road approach only; they do not locate an actual boarding terminal.'
 p.update(geometry=dict(type='LineString',coordinates=simplified),geometry_class='approximate_corridor',geometry_confidence='reconstructed_regional_corridor_exact_operator_turns_unknown',geometry_source='Explicit ordered major point sequence from event-reconciled operator booking results plus licensed OSM roads',geometry_extent=' – '.join([point_codes[0],point_codes[-1]])+('; missing Guadalajara–CiudaddeMéxico continuation' if partial else '; exact terminal approach unverified'),road_length_km=round(length,3),simplification_tolerance_metres_epsg3857=15,unsimplified_vertex_count=len(out),rendered_vertex_count=len(simplified),osm_way_ids=list(dict.fromkeys(ways)),source_ids=list(dict.fromkeys(p['source_ids']+['ei_osm_road_reference'])),notes=p['notes']+note)
 r=R[p['route_id']];r['geometry_class']='approximate_corridor';r['geometry_confidence']='regional_reconstruction_not_verified_exact_bus_path';r['source_ids']=list(dict.fromkeys(r['source_ids']+['ei_osm_road_reference']));r['geometry_notes']=note;r['traversed_municipalities']=['Tijuana','Tecate','Mexicali'];r['notes']+=note if note not in r['notes'] else ''
 audit.append(dict(pattern_id=p['id'],route_id=p['route_id'],status='approximate_regional_road_corridor',partial_extent=partial,controls=point_codes,unknown_terminal_codes=unlocated,unmapped_final_codes=excluded,road_length_km=round(length,3),unsimplified_vertices=len(out),rendered_vertices=len(simplified),road_control_to_connected_graph_offsets=offsets))
 print(p['id'],round(length,1),'km',len(out),'→',len(simplified),'vertices',flush=True)
(P/'bundle.pending.json').write_text(json.dumps(B,ensure_ascii=False,indent=2));(P/'bundle.pending.json').replace(P/'bundle.json');(P/'odm_geometry_audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2));(P/'odm_unsimplified_reconstructions.geojson').write_text(json.dumps(dict(type='FeatureCollection',features=raw),ensure_ascii=False));print('COMPLETE',len(raw),'mappedpatterns',flush=True)
