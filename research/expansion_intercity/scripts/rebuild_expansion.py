#!/usr/bin/env python3
"""Offline rebuild from durable retrievals. Research cache is required for this
normalization step; the final canonical-data map remains independently offline.
"""
import subprocess,sys,time
from pathlib import Path
P=Path(__file__).resolve().parents[1];log=P/'cache/rebuild_latest.log';start=time.monotonic()
steps=['compile_bundle.py','enrich_bundle.py','compile_odm.py','reconstruct_odm.py','compile_clickbus.py','locate_clickbus_terminals.py','reconstruct_dated_regional.py','refine_road_spacing.py','collection_metrics.py','audit_expansion.py']
with log.open('w') as f:
 for step in steps:
  print('Rebuilding',step,flush=True);r=subprocess.run([sys.executable,str(P/'scripts'/step)],stdout=f,stderr=subprocess.STDOUT)
  if r.returncode:raise SystemExit('Rebuild failed in '+step+'; inspect '+str(log))
print('All normalization, geometry and audit steps passed in',round(time.monotonic()-start,1),'seconds.',flush=True)
