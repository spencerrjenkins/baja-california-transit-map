#!/usr/bin/env python3
"""Reconstruct dated BC/northern Sonora corridors with explicit road evidence.
No Ensenada–Mexicali shortcut is inferred. Mainland continuations without their
specific highway evidence are retained in identity/timing but left undrawn.
"""
import collections,hashlib,json,pickle
from pathlib import Path
from pyproj import Transformer
from shapely.geometry import LineString
from shapely.ops import transform
from road_graph import Roads,metres
from source_event_graph import build,sequence
P=Path(__file__).resolve().parents[1];B=json.load(open(P/'bundle.json'));BASE=json.load(open(P.parents[1]/'research/through_services/bundle.json'));gs,byp,S,R=build(B,BASE)
for r in B['updates'].get('stops',[]):S[r['id']].update(r)
for r in B['updates'].get('routes',[]):R[r['id']].update(r)
PS={r['id']:r for r in BASE['patterns']+B['patterns']}
for r in B['updates'].get('patterns',[]):PS.setdefault(r['id'],{}).update(r)
G=pickle.loads((P/'cache/road_graph.pkl').read_bytes());F=Transformer.from_crs(4326,3857,always_xy=True).transform;I=Transformer.from_crs(3857,4326,always_xy=True).transform;cache={};audit=[];raw=[]
REG={'Tijuana','Ensenada','Tecate','Mexicali','San Luis Río Colorado','Sonoyta'}
places={r['id']:r for r in json.load(open(P/'osm_intercity_place_controls.json'))}
# Road control references only, never fabricated boarding points.
controls={'Sonoyta':([places[333132897]['lon'],places[333132897]['lat']],'OSM locality333132897, road control only'),'Tecate':([S['ts_terminal_tecate']['lon'],S['ts_terminal_tecate']['lat']],'OSM named terminal reference; this carrier boarding association unverified')}
def patch(table,row):
 own=next((x for x in B[table] if x['id']==row['id']),None)
 if own is not None:own.update(row);return
 xs=B['updates'].setdefault(table,[]);old=next((x for x in xs if x['id']==row['id']),None)
 if old is None:xs.append(row)
 else:old.update(row)
def subseq(a,b):
 it=iter(b);return all(any(x==y for y in it) for x in a)
def point(g,event,r):
 ids=([r['origin_stop_id']] if event==r['_u'] else [r['destination_stop_id']] if event==r['_v'] else [])+g.nodes[event]['stop_ids'];located=[sid for sid in ids if S[sid].get('lon') is not None]
 if located:
  sid=located[0];return [S[sid]['lon'],S[sid]['lat']],sid,'published_terminal_reference'
 if event[0] in controls:return controls[event[0]][0],None,controls[event[0]][1]
 return None,None,'unlocated_no_road_control'
def allowed(a,b):
 ss={a,b}
 if ss=={'Tijuana','Ensenada'}:return {'1','1D'}
 if ss=={'Tecate','Ensenada'}:return {'3'}
 if 'Ensenada' in ss:return None
 return {'2','2D'}
for pid,rs in sorted(byp.items()):
 if pid not in PS:continue
 opts=[]
 for r in rs:
  q=sequence(gs[r['_key']],r)
  if q:opts.append((q,r))
 if not opts:continue
 # All retained source-city sequences must fit the same maximal sequence;
 # otherwise the geometry would hide a real itinerary variant and is withheld.
 unique={tuple(x[0] for x in q) for q,r in opts};maximals=[x for x in unique if not any(x!=y and subseq(x,y) for y in unique)]
 if len(maximals)!=1:
  audit.append(dict(pattern_id=pid,status='conflicting_city_sequences_geometry_withheld',sequences=sorted(unique)));continue
 q,r=max(opts,key=lambda qr:len(qr[0]));g=gs[r['_key']];fullcities=[x[0] for x in q]
 # A source-linked contiguous regional portion is drawn. This is not a claim
 # that an undrawn mainland portion is absent, or that the line is the full run.
 runs=[];run=[]
 for ev in q:
  if ev[0] in REG:run.append(ev)
  else:
   if run:runs.append(run);run=[]
 if run:runs.append(run)
 qreg=max(runs,key=len) if runs else []
 if len(qreg)<2:
  audit.append(dict(pattern_id=pid,status='specific_mainland_highway_or_regional_sequence_unresolved',source_cities=fullcities));continue
 segs=[];bad=[];roadpoints=[]
 for ev in qreg:
  xy,sid,basis=point(g,ev,r)
  if xy is None:bad.append(dict(event=ev,reason=basis))
  roadpoints.append((xy,sid,basis))
 for a,b in zip(qreg,qreg[1:]):
  refs=allowed(a[0],b[0])
  if refs is None:bad.append(dict(from_city=a[0],to_city=b[0],reason='Ensenada onward highway branch unknown without a matched Tecate/Tijuana intermediate'))
  segs.append(refs)
 if bad:
  audit.append(dict(pattern_id=pid,status='geometry_withheld',source_cities=fullcities,reasons=bad));continue
 out=[];ways=[];length=0;offsets=[];fail=[]
 for i,(a,b,refs) in enumerate(zip(roadpoints,roadpoints[1:],segs)):
  aa,zz=a[0],b[0];key=tuple(aa+zz)+tuple(sorted(refs));z=cache.get(key)
  if z is None:
   try:z=G.route(aa,zz,refs);cache[key]=z
   except Exception as e:fail.append(dict(segment=i,reason=type(e).__name__+': '+str(e)));break
  if out and metres(out[-1],z['geometry']['coordinates'][0])>1:fail.append(dict(segment=i,reason='Disconnected roads; no artificial gap bridge'));break
  out.extend(z['geometry']['coordinates'] if not out else z['geometry']['coordinates'][1:]);ways+=z['osm_way_ids'];length+=z['road_length_km'];offsets.append(dict(from_city=qreg[i][0],to_city=qreg[i+1][0],offsets_m=z['endpoint_reference_offsets_m']))
 if fail or len(out)<2:
  audit.append(dict(pattern_id=pid,status='road_reconstruction_failed',failures=fail));continue
 p=PS[pid];partial=qreg!=q;cities=[x[0] for x in qreg];sources=list(dict.fromkeys(p.get('source_ids',[])+r['source_ids']+['ei_osm_road_reference','ei_bc_tourism_road_corridors']));proof=[]
 for a,z in zip(q,q[1:]):proof.append(dict(from_event=a,to_event=z,source_row_ids=g[a][z]['source_rows']))
 simplified=list(transform(I,transform(F,LineString(out)).simplify(15,preserve_topology=True)).coords);note=' APPROXIMATE REGIONAL ROAD RECONSTRUCTION. Published operator/template and exact shared city/date/clock events connect the evidenced markets. This is a road reconstruction for one maximal evidenced dated sequence, not proof that every departure shares all intermediate stops. Named BC highway corridors constrain federal1/1D,2/2D or3; exact toll/free choices, city turns, boarding frontage and current vehicle path are unverified. Original OSM connectivity respects one-way tags; each direction calculated separately, never reversed. Source road/terminal points and dated bus-service evidence are distinct. No road-derived bus duration is calculated.'
 if partial:note+=' PARTIAL GEOMETRY: only '+ ' – '.join(cities)+'. Full marketed '+r['origin_city']+' – '+r['destination_city']+' identity and dated clocks remain; unresolved mainland highway sections are not drawn.'
 if any(x[1] is None for x in roadpoints):note+=' Unlocated source terminals remain unlocated; locality/terminal road controls constrain the highway only and do not identify a carrier boarding point.'
 # Replace this script's earlier note when run repeatedly.
 oldnote=p.get('notes','').split(' APPROXIMATE REGIONAL ROAD RECONSTRUCTION.')[0]
 patch('patterns',dict(p,geometry=dict(type='LineString',coordinates=simplified),geometry_class='approximate_corridor',geometry_confidence='source_event_linked_regional_highway_reconstruction_exact_bus_turns_unknown',geometry_source='Dated public market events plus named published highways and licensed OSM roads',geometry_extent=' – '.join(cities)+('; partial marketed extent, mainland continuation undrawn' if partial else '; exact terminal frontage unverified'),geometry_control_city_sequence=cities,geometry_control_stop_ids=[x[1] for x in roadpoints if x[1]],geometry_source_event_path=q,geometry_evidence_source_rows=proof,road_length_km=round(length,3),osm_way_ids=list(dict.fromkeys(ways)),unsimplified_vertex_count=len(out),rendered_vertex_count=len(simplified),simplification_tolerance_metres_epsg3857=15,source_ids=sources,notes=oldnote+note))
 rr=R[p['route_id']];patch('routes',dict(id=rr['id'],geometry_class='approximate_corridor',geometry_confidence='dated_source_connected_regional_road_reconstruction',source_ids=list(dict.fromkeys(rr.get('source_ids',[])+sources)),geometry_notes='Approximate dated-source-linked regional road reference. Exact bus turns and terminal access unverified. See each pattern for extent; any unresolved mainland continuation remains undrawn.'))
 raw.append(dict(type='Feature',id=pid,geometry=dict(type='LineString',coordinates=out),properties=dict(route_id=p['route_id'],geometry_class='approximate_corridor',original_road_vertices=True,partial_extent=partial,control_cities=cities)))
 audit.append(dict(pattern_id=pid,route_id=p['route_id'],status='approximate_regional_road_corridor',partial_extent=partial,full_source_cities=fullcities,mapped_cities=cities,source_provider_template=r['_key'],source_event_path=q,source_edge_proof=proof,road_control_points=[dict(city=ev[0],lonlat=rp[0],stop_id=rp[1],basis=rp[2]) for ev,rp in zip(qreg,roadpoints)],road_length_km=round(length,3),unsimplified_vertices=len(out),rendered_vertices=len(simplified),endpoint_reference_offsets=offsets));print(pid,round(length,1),'km',cities,flush=True)
(P/'bundle.pending.json').write_text(json.dumps(B,ensure_ascii=False,indent=2));(P/'bundle.pending.json').replace(P/'bundle.json');(P/'dated_regional_geometry_audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2));(P/'dated_regional_unsimplified.geojson').write_text(json.dumps(dict(type='FeatureCollection',features=raw),ensure_ascii=False));print('COMPLETE',len(raw),'regional/partial direction patterns;',len(audit)-len(raw),'patterns held unresolved',flush=True)
