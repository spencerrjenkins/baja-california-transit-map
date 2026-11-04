#!/usr/bin/env python3
"""Navigate actual Google Earth Pro and capture only its window for review.

This records camera/capture evidence, not automatic visual approval. Open the
current delivered KMZ in Earth before running. Screenshots must be inspected.
No accessibility-tree recursion, desktop capture, settings reset or My Places edit.
"""
import argparse,hashlib,json,subprocess,sys,time,tempfile
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
ROOT=Path(__file__).resolve().parents[1]
VIEWS=[('tijuana_city',32.49,-116.95,33000),('tijuana_east',32.47,-116.83,12000),('san_ysidro',32.541,-117.029,2200),('tijuana_airport_cbx',32.546,-116.976,3800),('ensenada_city',31.86,-116.60,18000),('ensenada_maneadero',31.75,-116.58,18000),('rosarito',32.345,-117.045,14000),('tecate',32.568,-116.63,10000),('hongo_rumorosa',32.50,-116.24,52000),('mexicali',32.60,-115.45,30000),('mexicali_valley',32.35,-115.15,65000),('algodones_andrade',32.719,-114.732,2500),('slrc_sonora',32.47,-114.78,21000),('san_felipe',31.02,-114.85,22000),('san_quintin',30.55,-115.94,55000),('el_rosario',30.05,-115.50,70000),('cedros',28.13,-115.23,65000),('transpeninsular',27.00,-113.00,800000),('mainland_continuations',27.0,-108.0,1700000)]
def command(lines):
 r=subprocess.run(['osascript',*sum((['-e',x] for x in lines),[])],text=True,capture_output=True,timeout=20)
 if r.returncode:raise RuntimeError(r.stderr.strip())
 return r.stdout.strip()
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--start',type=int,default=0);p.add_argument('--end',type=int,default=len(VIEWS));p.add_argument('--output',type=Path,default=ROOT/'research/expansion_core/viewer_audit');p.add_argument('--loaded-kmz-sha256',help='Hash of the container actually loaded, if a rebuild only changed ZIP timestamps');p.add_argument('--camera-method',choices=['native','kml'],default='native',help='Camera-only KML documents are a fallback when native Apple Events fail');a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
 logpath=a.output/'camera_log.json';log=json.loads(logpath.read_text()) if logpath.exists() else []
 artifact=ROOT/'output/Baja_California_Transporte_Publico.kmz';sha=a.loaded_kmz_sha256 or hashlib.sha256(artifact.read_bytes()).hexdigest()
 kml_sha=hashlib.sha256((ROOT/'output/Baja_California_Transporte_Publico.kml').read_bytes()).hexdigest()
 cameras=Path(tempfile.mkdtemp(prefix='bc_earth_qa_camera_')) if a.camera_method=='kml' else None
 for i,(name,lat,lon,dist) in enumerate(VIEWS[a.start:a.end],a.start):
  now=datetime.now(ZoneInfo('America/Los_Angeles')).isoformat()
  if a.camera_method=='native':
   command(['tell application "/Applications/Google Earth Pro.app"',f'SetViewInfo {{latitude:{lat}, longitude:{lon}, distance:{dist}, tilt:0, azimuth:0}} speed 6','end tell'])
  else:
   control=cameras/f'{i:02}_{name}.kml'
   control.write_text(f'<?xml version="1.0" encoding="UTF-8"?><kml xmlns="http://www.opengis.net/kml/2.2"><Document><name>QA camera only · {i:02} {name}</name><LookAt><longitude>{lon}</longitude><latitude>{lat}</latitude><altitude>0</altitude><heading>0</heading><tilt>0</tilt><range>{dist}</range><altitudeMode>relativeToGround</altitudeMode></LookAt></Document></kml>',encoding='utf-8')
   subprocess.run(['open','-a','Google Earth Pro',str(control)],check=True)
  time.sleep(5)
  camera=command(['tell application "/Applications/Google Earth Pro.app"','GetViewInfo','end tell']) if a.camera_method=='native' else None
  progress=command(['tell application "/Applications/Google Earth Pro.app"','GetStreamingProgress','end tell']) if a.camera_method=='native' else None
  shot=a.output/(f'view_{i:02}_{name}.png')
  subprocess.run([sys.executable,str(ROOT/'scripts/capture_google_earth.py'),'--output',str(shot)],check=True,capture_output=True)
  row=dict(view=name,ordinal=i,captured_at=now,artifact_sha256=sha,artifact_kml_sha256=kml_sha,navigation_method=a.camera_method,requested_camera=dict(latitude=lat,longitude=lon,distance=dist,tilt=0,azimuth=0),actual_camera=camera,streaming_progress=progress,screenshot=shot.name,visual_review='pending human/model inspection; capture alone is not approval')
  log.append(row);logpath.write_text(json.dumps(log,ensure_ascii=False,indent=2));print(json.dumps(dict(view=name,actual_camera=camera,streaming_progress=progress,screenshot=shot.name)),flush=True)
if __name__=='__main__':main()
