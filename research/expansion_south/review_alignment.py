#!/usr/bin/env python3
import json,pathlib,collections
from shapely.geometry import shape,Point
from shapely.ops import transform
from pyproj import Transformer
D=pathlib.Path(__file__).parent;ROOT=D.parents[1];d=json.loads((ROOT/'data/canonical.json').read_text());p={x['id']:x for x in d['route_patterns']};s={x['id']:x for x in d['stops']};r={x['id']:x for x in d['routes']};proj=Transformer.from_crs(4326,32611,always_xy=True).transform;geoms={};flags=[];allrows=[]
for ps in d['pattern_stops']:
 pat=p[ps['pattern_id']];stop=s[ps['stop_id']];route=r[pat['route_id']]
 if pat.get('geometry_class')!='source_vector' or not pat.get('geometry') or stop.get('lon') is None:continue
 if not -118<stop['lon']<-113 or not 27.8<stop['lat']<33:continue
 if route.get('mode') in ['scheduled_air','regional_air','charter_air','external_rail','external_bus']:continue
 if pat['id'] not in geoms:geoms[pat['id']]=transform(proj,shape(pat['geometry']))
 distance=geoms[pat['id']].distance(transform(proj,Point(stop['lon'],stop['lat'])))
 row=dict(pattern_id=pat['id'],route_id=route['id'],route_name=route['name'],stop_id=stop['id'],stop_name=stop['name'],municipalities=route.get('municipalities'),distance_m=round(distance,2),source_ids=ps.get('source_ids',pat.get('source_ids')),quality_flag=pat.get('quality_flag'))
 allrows.append(row)
 if distance>100:flags.append(row)
report=dict(checked_at='2026-11-02',method='WGS84points/linesprojectedEPSG32611; exactsourcevectorpatternsandlinkedlocatedstopswithinBajaBbox; >100mflagsforreview,notautomaticdataerror',association_count=len(allrows),within30m=sum(x['distance_m']<=30 for x in allrows),within100m=sum(x['distance_m']<=100 for x in allrows),flags=sorted(flags,key=lambda x:x['distance_m'],reverse=True));(D/'independent_alignment_review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False,indent=2))
