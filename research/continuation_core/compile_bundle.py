#!/usr/bin/env python3
"""Merge the independently retained core continuation fact bundles."""
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
b={'updates':{}}
for name in ['comunder_bundle.json','colef_bundle.json','facilities_bundle.json']:
 x=json.loads((HERE/name).read_text())
 for table,rows in x.items():
  if table=='updates':
   for t,patches in rows.items():b['updates'].setdefault(t,[]).extend(patches)
  else:b.setdefault(table,[]).extend(rows)
for table,rows in b.items():
 if isinstance(rows,list):
  ids=[r['id'] for r in rows]
  if len(ids)!=len(set(ids)):raise ValueError('Duplicate '+table+' IDs')
(HERE/'bundle.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));print(json.dumps({k:len(v) for k,v in b.items() if isinstance(v,list)},indent=2))
