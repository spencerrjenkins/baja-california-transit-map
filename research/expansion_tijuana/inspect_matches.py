from pathlib import Path
from lxml import etree as E
import json,re,html
from shapely.geometry import LineString
from shapely.ops import transform
from pyproj import Transformer
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1];NS={'k':'http://www.opengis.net/kml/2.2'}
base=json.loads((ROOT/'research/local_networks/bundle.json').read_text());routes={r['id']:r for r in base['routes']}
tr=Transformer.from_crs(4326,32611,always_xy=True).transform
pas=[]
for f in sorted((ROOT/'research/local_networks/cache').glob('*.html')):
 m=re.search(r'data-geojson="([^"]+)"',f.read_text())
 if not m:continue
 g=json.loads(html.unescape(m[1]));rid='tj_'+f.stem.lower()
 for i,feat in enumerate(g.get('features',[])):
  if feat.get('geometry',{}).get('type')=='LineString':
   c=feat['geometry']['coordinates'];pas.append((rid,routes.get(rid,{}).get('name'),i,transform(tr,LineString(c))))
k=E.parse(str(HERE/'cache/ruta664.kml'));out=[]
for fi,fo in enumerate(k.findall('.//k:Folder',NS)):
 for pi,p in enumerate(fo.findall('k:Placemark',NS)):
  line=p.find('.//k:LineString',NS)
  if line is None:continue
  c=[[float(x) for x in w.split(',')[:2]] for w in line.findtext('k:coordinates',namespaces=NS).split()]
  ls=transform(tr,LineString(c));scores=[]
  for rid,name,i,other in pas:
   h=ls.hausdorff_distance(other);over=ls.intersection(other.buffer(90)).length/max(ls.length,1);ov2=other.intersection(ls.buffer(90)).length/max(other.length,1)
   scores.append((round(2*over*ov2/max(over+ov2,1e-9),3),round(h),rid,name,i,round(over,2),round(ov2,2)))
  scores.sort(reverse=True)
  out.append({'key':f'{fi}:{pi}','folder':fo.findtext('k:name',namespaces=NS),'name':p.findtext('k:name',namespaces=NS),'candidates':scores[:4]})
(HERE/'ruta664_match_candidates.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
for r in out:print(r['key'],r['name'],'=>',r['candidates'][:2])
