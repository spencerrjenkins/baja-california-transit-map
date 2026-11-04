#!/usr/bin/env python3
"""Extract explicit OSM taxi-rank points, without inferring service zones."""
import hashlib,json,time
from pathlib import Path
import osmium
from shapely.geometry import shape,Point
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2] if HERE.parent.name=='checkpoints' else HERE.parents[1]
SOURCE=ROOT/'research/expansion_core/cache/mexico-latest.osm.pbf'
ref=json.loads((ROOT/'output/reference_geography.geojson').read_text())
areas=[(f['properties'],shape(f['geometry'])) for f in ref['features']]
class Handler(osmium.SimpleHandler):
 def __init__(self):super().__init__();self.points=[]
 def node(self,n):
  lon,lat=n.location.lon,n.location.lat
  if not(-117.3<lon<-112.7 and 27.9<lat<32.9):return
  matching=[p for p,g in areas if g.covers(Point(lon,lat))]
  if not matching:return
  self.points.append(dict(osm_type='node',osm_id=n.id,lat=lat,lon=lon,tags=dict(n.tags),municipality=matching[0].get('nomgeo'),geography_code=matching[0].get('cvegeo'),source_timestamp=str(n.timestamp),version=n.version))
start=time.monotonic();h=Handler();h.apply_file(str(SOURCE),filters=[osmium.filter.TagFilter(('amenity','taxi'))])
result=dict(source_url='https://download.geofabrik.de/north-america/mexico-latest.osm.pbf',snapshot='2026-10-31T21:23:06Z',source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),count=len(h.points),seconds=round(time.monotonic()-start,3),method='Explicit amenity=taxi OSM nodes spatially covered by supplied current INEGI statistical municipality polygons. No street-side assignment, service zone, operator, public access or current operation inferred beyond source tags.',rights='© OpenStreetMap contributors, ODbL1.0',points=h.points)
(HERE/'taxi_rank_facts.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in result.items() if k!='points'},indent=2))
