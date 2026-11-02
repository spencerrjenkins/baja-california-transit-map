#!/usr/bin/env python3
"""Read-only independent consistency review of assembled canonical/export files."""
import json,pathlib,collections,datetime
from shapely.geometry import shape,Point
from lxml import etree as ET
D=pathlib.Path(__file__).parent;ROOT=D.parents[1];data=json.loads((ROOT/'data/canonical.json').read_text());ref=json.loads((ROOT/'data/reference_geography.geojson').read_text());R={r['id']:r for r in data['routes']};P={p['id']:p for p in data['route_patterns']};S={s['id']:s for s in data['stops']};muns={f['properties']['nomgeo']:shape(f['geometry']) for f in ref['features']};report={}
report['counts']={k:len(v) for k,v in data.items() if isinstance(v,list)}
report['canonical_metadata']=data['metadata'];report['reference_properties']=[f['properties'] for f in ref['features']]
report['duplicate_ids']={k:[i for i,n in collections.Counter(r.get('id') for r in v if isinstance(r,dict)).items() if n>1] for k,v in data.items() if isinstance(v,list)};report['duplicate_ids']={k:v for k,v in report['duplicate_ids'].items() if v}
report['missing_route_pattern_stop_fk']=[ps['id'] for ps in data['pattern_stops'] if ps.get('pattern_id') not in P or ps.get('stop_id') not in S]
report['missing_pattern_route_fk']=[p['id'] for p in P.values() if p.get('route_id') not in R]
report['unlocated_associated_stops']=[s['id'] for s in S.values() if s.get('lon') is None and any(ps.get('stop_id')==s['id'] for ps in data['pattern_stops'])]
report['stop_municipality_mismatches']=[]
for s in S.values():
 if s.get('lon') is None or s.get('lat') is None:continue
 declared=[m for m in s.get('municipalities',[]) if m in muns]
 if not declared:continue
 point=Point(s['lon'],s['lat']);located=[m for m,g in muns.items() if g.covers(point)]
 # A2e-4degreebuffer prevents calling boundary/coordinate rounding a mismatch.
 if located and not any(muns[m].buffer(.0002).covers(point) for m in declared):report['stop_municipality_mismatches'].append(dict(id=s['id'],name=s['name'],declared=declared,located_statistical=located,coordinates=[s['lon'],s['lat']],source_ids=s.get('source_ids')))
report['historical_patterns_with_current_family']=[dict(pattern_id=p['id'],route_id=p['route_id'],pattern_status=p.get('service_status'),family_status=R[p['route_id']].get('service_status')) for p in P.values() if 'histor' in str(p.get('service_status','')) and 'histor' not in str(R[p['route_id']].get('service_status',''))]
output=ROOT/'output/Baja_California_Transporte_Publico.kml';report['actual_kml']={'present':output.exists()}
if output.exists():
 k=ET.parse(str(output));n={'k':'http://www.opengis.net/kml/2.2'};patterns={pm.get('id','')[8:]:pm for pm in k.findall('.//k:Placemark',n) if pm.get('id','').startswith('pattern_')};report['actual_kml']['pattern_count']=len(patterns);report['actual_kml']['document_name']=k.findtext('.//k:Document/k:name',namespaces=n);report['actual_kml']['missing_canonical_patterns']=[pid for pid in P if pid not in patterns]
 report['actual_kml']['historical_current_family_visibility']=[dict(pattern_id=p['pattern_id'],visibility=patterns[p['pattern_id']].findtext('k:visibility',namespaces=n)) for p in report['historical_patterns_with_current_family'] if p['pattern_id'] in patterns]
 report['actual_kml']['historical_visible_on']=[]
 for pid,pm in patterns.items():
  if pid not in P:continue
  status=str(P[pid].get('service_status','')).lower()
  if 'histor' in status and pm.findtext('k:visibility',namespaces=n)!='0':report['actual_kml']['historical_visible_on'].append(pid)
 report['actual_kml']['ordinary_stop_style_label_scale']=k.findtext('.//k:Style[@id="style_stop"]/k:LabelStyle/k:scale',namespaces=n)
 report['actual_kml']['ordinary_stop_style_icon_scale']=k.findtext('.//k:Style[@id="style_stop"]/k:IconStyle/k:scale',namespaces=n)
 report['actual_kml']['stop_stylemap_present']=k.find('.//k:StyleMap[@id="stop_interactive"]',namespaces=n)is not None
report['checked_at']='2026-11-02';(D/'independent_review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k in ['counts','duplicate_ids','missing_route_pattern_stop_fk','missing_pattern_route_fk','stop_municipality_mismatches','actual_kml']},ensure_ascii=False,indent=2))
