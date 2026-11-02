#!/usr/bin/env python3
"""Prepare idempotent notes-only patches for reviewed stop/path alignment flags.
Never moves coordinates, alters linework, changes operation status, adds quality
flags, or changes visibility. Existing substantive notes remain intact.
"""
import json,pathlib,collections,hashlib
D=pathlib.Path(__file__).parent;ROOT=D.parents[1];DATE='2026-11-02'
canonical=json.loads((ROOT/'data/canonical.json').read_text());review=json.loads((D/'independent_alignment_review.json').read_text());stops={s['id']:s for s in canonical['stops']};patterns={p['id']:p for p in canonical['route_patterns']};by_stop=collections.defaultdict(list);by_pattern=collections.defaultdict(list)
for flag in review['flags']:
 s=stops[flag['stop_id']];p=patterns[flag['pattern_id']]
 o=dict(pattern_id=p['id'],stop_id=s['id'],stop_name=s['name'],source_point_coordinates=[s['lon'],s['lat']],nearest_source_path_distance_m=flag['distance_m'],point_source_ids=s.get('source_ids',[]),path_source_ids=p.get('source_ids',[]),checked_at=DATE,method='Nearest-point distance after WGS84 to EPSG32611 projection; geometric offset only, not walking distance/time.',interpretation='Source point and path retained. Exact boarding entrance/street side or omitted path detail requires confirmation; distance alone does not establish which source is wrong.')
 by_stop[s['id']].append(o);by_pattern[p['id']].append(o)
def notes_patch(row,note,observations,key):
 notes=row.get('notes') or '';previous=row.get('spatial_alignment_review_note')
 if previous and previous in notes:notes=notes.replace(previous,'',1).rstrip()
 elif note in notes:notes=notes.replace(note,'',1).rstrip()
 return dict(id=row['id'],notes=(notes+' '+note).strip(),spatial_alignment_review_note=note,**{key:observations})
updates={'stops':[],'patterns':[]}
for sid,observations in sorted(by_stop.items()):
 observations.sort(key=lambda o:o['pattern_id'])
 facts=[]
 for o in observations:
  facts.append(f"{o['nearest_source_path_distance_m']:.2f} m from {o['pattern_id']} (point source IDs: {', '.join(o['point_source_ids']) or 'unknown'}; path source IDs: {', '.join(o['path_source_ids']) or 'unknown'})")
 note='Spatial alignment review, November 2, 2026: this published point is '+ '; '.join(facts)+'. Coordinates and linework remain exactly as sourced. The offset is a geometric distance, not a verified walking connection. Exact boarding entrance, street side and any omitted route detail require confirmation; the offset does not by itself identify which source is wrong.'
 updates['stops'].append(notes_patch(stops[sid],note,observations,'source_path_alignment_observations'))
for pid,observations in sorted(by_pattern.items()):
 observations.sort(key=lambda o:o['stop_id'])
 facts=[]
 for o in observations:
  facts.append(f"{o['stop_name']} [{o['stop_id']}]: {o['nearest_source_path_distance_m']:.2f} m (point source IDs: {', '.join(o['point_source_ids']) or 'unknown'})")
 note='Spatial alignment review, November 2, 2026: linked source points with an offset above 100 m from this path are '+ '; '.join(facts)+'. Path source IDs: '+', '.join(patterns[pid].get('source_ids',[]))+'. Published point coordinates and this source line are retained. These offsets do not represent verified walking paths or transfer times. Check exact boarding locations and any omitted path detail; no automatic snapping or connecting line has been applied.'
 updates['patterns'].append(notes_patch(patterns[pid],note,observations,'source_stop_alignment_observations'))
B=dict(updates=updates,metadata=dict(checked_at=DATE,scope='19 reviewed source point/path associations; notes-only amendments',observation_count=len(review['flags']),stop_patch_count=len(updates['stops']),pattern_patch_count=len(updates['patterns']),review_source='independent_alignment_review.json',canonical_input_sha256=hashlib.sha256((ROOT/'data/canonical.json').read_bytes()).hexdigest(),idempotence='Same observations replace this review note via spatial_alignment_review_note; substantive preexisting notes preserved.',no_geometry_or_status_changes=True))
# Applying the same notes patch twice yields the same note, not duplicated text.
for table,patches in updates.items():
 originals=stops if table=='stops' else patterns
 key='source_path_alignment_observations' if table=='stops' else 'source_stop_alignment_observations'
 for patch in patches:
  before=originals[patch['id']];once={**before,**patch};twice=notes_patch(once,patch['spatial_alignment_review_note'],patch[key],key)
  assert twice==patch
  assert all(k in ['id','notes','spatial_alignment_review_note',key] for k in patch)
(D/'alignment_updates.json').write_text(json.dumps(B,ensure_ascii=False,indent=2)+'\n');print(json.dumps(B['metadata'],indent=2))
