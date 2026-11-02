import json,pathlib,collections,statistics,csv
from shapely.geometry import shape,Point
from shapely.ops import transform
from pyproj import Transformer
D=pathlib.Path(__file__).parent; b=json.load(open(D/'ensenada_vectors.json')); base=json.load(open(D.parent/'municipal_gis/bundle.json'));tr=Transformer.from_crs(4326,32611,always_xy=True).transform
stops={s['id']:s for s in base['stops']};shapes={p['id']:transform(tr,shape(p['geometry'])) for p in b['patterns']};rows=[]
for ps in base['pattern_stops']:
 if ps['pattern_id'] not in shapes:continue
 s=stops[ps['stop_id']];pt=transform(tr,Point(s['lon'],s['lat']));dist=pt.distance(shapes[ps['pattern_id']]);rows.append({'pattern_id':ps['pattern_id'],'stop_id':s['id'],'name':s['name'],'sequence':ps.get('sequence'),'lon':s['lon'],'lat':s['lat'],'nearest_path_distance_m':round(dist,2),'stop_type':s.get('stop_type'),'source_ids':';'.join(ps.get('source_ids',[]))})
summary=[]
for pid,shape_ in shapes.items():
 rr=[x for x in rows if x['pattern_id']==pid];dd=[x['nearest_path_distance_m'] for x in rr]
 summary.append({'pattern_id':pid,'points':len(dd),'median_m':round(statistics.median(dd),2),'max_m':max(dd),'more_than_30m':sum(x>30 for x in dd),'more_than_100m':sum(x>100 for x in dd),'more_than_250m':sum(x>250 for x in dd)})
report={'checked_at':'2026-11-01','method':'All existing Ensenada catalog pattern-stop relations projected EPSG:32611; minimum Euclidean distance to corresponding complete source path. No point snapping or stop creation. Distance is a positional/association check, not operating validation.','summary':summary,'rows':rows,'more_than_100m':[r for r in rows if r['nearest_path_distance_m']>100]}
(D/'ensenada_stop_alignment.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
with open(D/'ensenada_stop_alignment.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(json.dumps(summary,ensure_ascii=False,indent=2));print('OUTLIERS',report['more_than_100m'])
