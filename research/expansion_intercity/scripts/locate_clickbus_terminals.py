#!/usr/bin/env python3
"""Resolve named facilities or uniquely matching provider events. Never copy
erroneous seller place coordinates or turn a road control into a boarding stop.
"""
import collections,json
from pathlib import Path
P=Path(__file__).resolve().parents[1];B=json.load(open(P/'bundle.json'));BASE=json.load(open(P.parents[1]/'research/through_services/bundle.json'));S={r['id']:r for r in BASE['stops']+B['stops']};sch={r['id']:r for r in B['schedules']};ways={r['osm_id']:r for r in json.load(open(P/'osm_terminal_ways.json'))};nodes={r['osm_id']:r for r in json.load(open(P/'osm_terminal_nodes.json'))};facts=json.load(open(P/'clickbus_normalized_offers.json'));audit=[]
# Exact provider trip number, departure AND arrival date/clock matched earlier.
# A unique existing endpoint then disambiguates the marketed terminal name.
matching=collections.defaultdict(collections.Counter)
for r in facts:
 if not r['journey_id'].startswith('ei_journey_'):continue
 old=sch[r['journey_id']]
 for k in ['origin_stop_id','destination_stop_id']:
  if r[k].startswith('ei_cb_'):matching[r[k]][old[k]]+=1
for sid,counts in matching.items():
 if len(counts)!=1:continue
 target=next(iter(counts));t=S[target];s=S[sid]
 if t.get('lon') is None:continue
 s.update(lon=t['lon'],lat=t['lat'],location_precision='provider_terminal_point_reconciled_by_exact_dated_trip_events',related_terminal_id=target,source_ids=list(dict.fromkeys(s['source_ids']+t['source_ids'])))
 s['notes']+=' Exact same TUFESA provider trip number and departure/arrival calendar dates/clocks identify the used terminal in the other public seller source. This locates the published provider terminal reference, not a verified entrance or platform. It does not establish the legal operator or an independent second bus.'
 audit.append(dict(stop_id=sid,status='unique_provider_event_terminal_match',related_terminal_id=target,matched_offers=sum(counts.values()),lon=s['lon'],lat=s['lat']))
# Independently named formal facilities. Generic GEB HMO and SLRC names are
# expanded only because the carrier's own public origin catalog names Central.
for s in B['stops']:
 if not s['id'].startswith('ei_cb_') or s.get('lon') is not None:continue
 n=s['name'];feature=None;basis=None
 if 'Central del Norte Ciudad' in n:feature=ways[32455081];basis='Exact marketed Central del Norte facility name, independently mapped formal terminal.'
 elif n=='Hermosillo, SON':feature=ways[288991063];basis='GEB public origin catalog code0540 explicitly names Hermosillo Central de Autobuses; mapped formal terminal.'
 elif 'San Luis Rio Colorado' in n and 'geb' in s['id']:feature=nodes[2420832336];basis='GEB public origin catalog code1069 explicitly names San Luis Rio Colorado Central de Autobuses; mapped terminal on Juárez. TUFESA branch is kept separate.'
 elif 'Central de autobuses, Guadalajara' in n and 'geb' in s['id']:feature=ways[149698980];basis='GEB public origin catalog code0048 names Guadalajara Central de Autobuses. The formal Nueva Central is used as a facility reference; precise module/bay remains unknown.'
 if feature:
  url='https://www.openstreetmap.org/'+feature['osm_type']+'/'+str(feature['osm_id']);s.update(lon=feature['lon'],lat=feature['lat'],source_feature=url,stop_type='coach_terminal',location_precision='independently_named_formal_terminal_reference_not_entrance',source_ids=list(dict.fromkeys(s['source_ids']+['ei_osm_road_reference']+(['ts_abc_origins'] if 'GEB' in basis else []))))
  s['notes']+=' '+basis+' No boarding entrance, actual carrier platform, wheelchair access or current observed operation is established.';audit.append(dict(stop_id=s['id'],status='named_formal_terminal_match',source_feature=url,basis=basis,lon=s['lon'],lat=s['lat']))
(P/'bundle.pending.json').write_text(json.dumps(B,ensure_ascii=False,indent=2));(P/'bundle.pending.json').replace(P/'bundle.json');(P/'clickbus_terminal_audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2));print('Resolved',len(audit),'independent terminal references; remaining unlocated:',sum(s['id'].startswith('ei_cb_') and s.get('lon') is None for s in B['stops']))
