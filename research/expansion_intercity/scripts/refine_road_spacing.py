#!/usr/bin/env python3
"""Keep road geometry within its documented simplification tolerance while
limiting drawn edges to 2km. Original vertices are retained wherever possible;
source edges longer than 2km are subdivided collinearly in source lon/lat, not
presented as additional observations. No service facts or schedules are changed.
"""
import hashlib,json,math
from pathlib import Path
import numpy as np
from pyproj import Geod,Transformer
from shapely.geometry import LineString
P=Path(__file__).resolve().parents[1];F=Transformer.from_crs(4326,3857,always_xy=True);GEOD=Geod(ellps='WGS84');B=json.load(open(P/'bundle.json'));original={};file_for={};preserve_all=set()
peninsula={(r['origin'],r['destination']):r for r in json.load(open(P/'peninsula_corridors.json'))}
for rid,a,b in [('ts_aguila_reported_tijuana_la_paz','Tijuana','La Paz'),('ts_abc_reported_ensenada_la_paz','Ensenada','La Paz'),('ts_abc_reported_ensenada_guerrero_negro','Ensenada','Guerrero Negro'),('ts_abc_reported_ensenada_santa_rosal_a','Ensenada','Santa Rosalía'),('ts_abc_reported_ensenada_san_quint_n','Ensenada','San Quintín'),('ts_abc_reported_ensenada_cabo_san_lucas','Ensenada','La Paz'),('ts_abc_reported_mexicali_san_felipe','Mexicali','San Felipe'),('ts_abc_reported_ensenada_tecate','Ensenada','Tecate'),('ts_abc_reported_mexicali_tecate','Mexicali','Tecate'),('ts_abc_reported_mexicali_tijuana','Mexicali','Tijuana')]:
 for direction,key in [('outbound',(a,b)),('inbound',(b,a))]:
  pid=rid+'_'+direction;original[pid]=peninsula[key]['geometry']['coordinates'];file_for[pid]='peninsula_corridors.json';preserve_all.add(pid)
for file in ['odm_unsimplified_reconstructions.geojson','dated_regional_unsimplified.geojson']:
 for feature in json.load(open(P/file))['features']:original[feature['id']]=feature['geometry']['coordinates'];file_for[feature['id']]=file;preserve_all.discard(feature['id'])

def distance(a,b):return abs(GEOD.inv(a[0],a[1],b[0],b[1])[2])
def refine(raw,tolerance=15.0,limit=2000.0):
 xy=np.asarray(raw,dtype=float);x,y=F.transform(xy[:,0],xy[:,1]);proj=np.column_stack([x,y]);keep={0,len(raw)-1};stack=[(0,len(raw)-1)] if tolerance else []
 if not tolerance:keep=set(range(len(raw)))
 while stack:
  lo,hi=stack.pop()
  if hi<=lo+1:continue
  a,z=proj[lo],proj[hi];delta=z-a;d2=float(np.dot(delta,delta));points=proj[lo+1:hi]
  if d2:
   t=np.clip((points-a).dot(delta)/d2,0,1);dsq=((points-(a+t[:,None]*delta))**2).sum(axis=1)
  else:dsq=((points-a)**2).sum(axis=1)
  offset=int(np.argmax(dsq));maxd=float(math.sqrt(dsq[offset]))
  if maxd>tolerance:cut=lo+1+offset
  elif distance(raw[lo],raw[hi])>limit:cut=(lo+hi)//2
  else:continue
  keep.add(cut);stack.extend([(lo,cut),(cut,hi)])
 indices=sorted(keep);out=[];derived=0;subdivided=[]
 for a,b in zip(indices,indices[1:]):
  if not out:out.append(raw[a])
  length=distance(raw[a],raw[b]);n=max(1,math.ceil(length/limit))
  # RDP only emits a long edge here when the original input itself contains
  # a long straight edge: bounded chunks with internal points were split above.
  if n>1:
   if b!=a+1:raise AssertionError('Long simplified chord still has original vertices')
   subdivided.append(dict(from_original_index=a,to_original_index=b,source_edge_metres=round(length,3),derived_subdivision_vertices=n-1))
   for j in range(1,n):
    q=j/n;out.append([raw[a][0]+q*(raw[b][0]-raw[a][0]),raw[a][1]+q*(raw[b][1]-raw[a][1])]);derived+=1
  out.append(raw[b])
 return out,indices,derived,subdivided

def service_hash():
 tables={k:v for k,v in B.items() if k not in ['patterns','updates']};tables['updates']={k:v for k,v in B['updates'].items() if k!='patterns'}
 return hashlib.sha256(json.dumps(tables,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
before=service_hash();audit=[];seen=set()
# Patches are authoritative; modify both copies if an owned pattern is patched.
patterns={r['id']:r for r in B['patterns']+B['updates']['patterns'] if r.get('geometry')}
for pid,p in patterns.items():
 raw=original.get(pid,p['geometry']['coordinates']);tol=15.0;out,indices,derived,subdivided=refine(raw,0.0 if pid in preserve_all else tol);beforecoords=p['geometry']['coordinates'];xp,yp=F.transform(*zip(*raw));xr,yr=F.transform(*zip(*out));rawline=LineString(zip(xp,yp));render=LineString(zip(xr,yr));hausdorff=rawline.hausdorff_distance(render)
 if hausdorff>tol+0.01:raise AssertionError((pid,hausdorff,tol))
 largest=max(distance(a,b) for a,b in zip(out,out[1:]));oldlargest=max(distance(a,b) for a,b in zip(beforecoords,beforecoords[1:]));rawlargest=max(distance(a,b) for a,b in zip(raw,raw[1:]))
 if largest>2000.01:raise AssertionError((pid,'edge spacing',largest))
 for row in B['patterns']+B['updates']['patterns']:
  if row['id']!=pid:continue
  row.update(geometry=dict(type='LineString',coordinates=out),rendered_vertex_count=len(out),retained_original_vertex_count=len(indices),derived_source_edge_subdivision_vertex_count=derived,maximum_rendered_segment_metres=round(largest,3),simplification_max_hausdorff_metres_epsg3857=round(hausdorff,6),geometry_spacing_method='Original road vertices retained with bounded simplification. Source-straight edges above2km subdivided collinearly in source lon/lat; subdivision points are derived, not surveyed/observed bus positions.')
  note=' Road rendering spacing capped at2km while independently checked against the unsimplified OSM road. Extra original vertices are retained. Only original edges themselves longer than2km receive collinear derived subdivision vertices; these are not new surveyed road or bus observations.'
  if note not in row.get('notes',''):row['notes']=row.get('notes','')+note
 audit.append(dict(pattern_id=pid,source_geometry_file=file_for.get(pid,'peninsula_corridors.json via unsimplified existing pattern'),simplification_tolerance_metres_epsg3857=tol,measured_hausdorff_metres_epsg3857=round(hausdorff,6),maximum_previous_drawn_segment_metres=round(oldlargest,3),maximum_raw_source_edge_metres=round(rawlargest,3),maximum_current_drawn_segment_metres=round(largest,3),raw_vertices=len(raw),previous_rendered_vertices=len(beforecoords),current_rendered_vertices=len(out),retained_original_vertices=len(indices),derived_subdivision_vertices=derived,source_edges_subdivided=subdivided))
after=service_hash()
if before!=after:raise AssertionError('Published service facts changed')
result=dict(status='pass',patterns=len(audit),maximum_measured_hausdorff_metres_epsg3857=max(a['measured_hausdorff_metres_epsg3857'] for a in audit),maximum_previous_drawn_segment_metres=max(a['maximum_previous_drawn_segment_metres'] for a in audit),maximum_current_drawn_segment_metres=max(a['maximum_current_drawn_segment_metres'] for a in audit),maximum_raw_source_edge_metres=max(a['maximum_raw_source_edge_metres'] for a in audit),unchanged_service_facts_sha256=before,method='Bounded RDP retains original OSM vertices and independently checks planar Hausdorff deviation. Geodesic drawn-edge length at most2km. Only an original straight source edge exceeding2km is subdivided collinearly in source lon/lat, with derived vertices counted. No roads, boarding points, schedules, fares or route facts invented.',audit=audit)
# Reproducible geographic detail for the two longest segments raised during
# Earth review: compare the former unconstrained 15m chord with its exact
# source-road slice, in addition to the full resulting-line audit above.
details=[]
for pid in ['ei_odm_route_tijuana_uruapan_outbound','ts_geb_route_112_outbound_elite_select_primera']:
 if pid not in original:continue
 raw=original[pid];x,y=F.transform(*zip(*raw));points=list(zip(x,y));simplified=list(LineString(points).simplify(15,preserve_topology=True).coords);inverse=Transformer.from_crs(3857,4326,always_xy=True);coords=[inverse.transform(*v) for v in simplified];lengths=[distance(a,b) for a,b in zip(coords,coords[1:])];j=max(range(len(lengths)),key=lengths.__getitem__);a,z=simplified[j:j+2];lo=points.index(a);hi=points.index(z,lo+1);deviation=LineString(points[lo:hi+1]).hausdorff_distance(LineString([a,z]));details.append(dict(pattern_id=pid,source_file=file_for[pid],former_segment_start_lonlat=coords[j],former_segment_end_lonlat=coords[j+1],former_segment_geodesic_metres=round(lengths[j],3),raw_source_vertices_within_segment=hi-lo+1,local_hausdorff_deviation_metres_epsg3857=round(deviation,6),disposition='Source road geometry within published 15m tolerance; extra original vertices now retained and drawn spacing capped at2km.'))
result['longest_former_segments_geographic_details']=details
(P/'bundle.pending.json').write_text(json.dumps(B,ensure_ascii=False,indent=2));(P/'bundle.pending.json').replace(P/'bundle.json');(P/'road_spacing_audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in result.items() if k!='audit'},indent=2))
