"""Exact dated provider events connect published markets, not invented stops.
Shared city events are used for *regional road inference only*, never terminal
aliasing or a unique physical vehicle census. Returned source arcs retain proof.
"""
import collections,datetime,json,re,unicodedata
import networkx as nx
from pathlib import Path
P=Path(__file__).resolve().parents[1]
def norm(x):return re.sub('[^a-z0-9]+','_',unicodedata.normalize('NFKD',str(x)).encode('ascii','ignore').decode().lower()).strip('_')
def build(B,BASE):
 S={r['id']:r for r in BASE['stops']+B['stops']};R={r['id']:r for r in BASE['routes']+B['routes']};facts=[]
 for r in json.load(open(P/'clickbus_normalized_offers.json')):
  facts.append(dict(r,operator_id=R[r['canonical_route_id']]['operator_id'],template_id=r['source_trip_template_id'],event_source_id=r['id']))
 for r in B['schedules']:
  if not r['id'].startswith('ei_journey_'):continue
  a,b=S[r['origin_stop_id']],S[r['destination_stop_id']];trip=r.get('source_id','').split('_')[-2:-1]
  if not trip:continue
  facts.append(dict(canonical_route_id=r['route_id'],journey_id=r['id'],pattern_id=r['pattern_id'],origin_stop_id=a['id'],destination_stop_id=b['id'],origin_city=a['city'],destination_city=b['city'],departure=r['provider_departure_timestamp'],arrival=r['provider_arrival_timestamp'],template_id=trip[0],operator_id=R[r['route_id']]['operator_id'],event_source_id=r['id'],source_ids=r['source_ids']))
 graphs={};by_pattern=collections.defaultdict(list)
 for r in facts:
  key=(r['operator_id'],r['template_id']);g=graphs.setdefault(key,nx.DiGraph());a=(r['origin_city'],r['departure']);z=(r['destination_city'],r['arrival']);r['_key']=key;r['_u']=a;r['_v']=z
  for n,sid in [(a,r['origin_stop_id']),(z,r['destination_stop_id'])]:
   if n not in g:g.add_node(n,stop_ids=[])
   if sid not in g.nodes[n]['stop_ids']:g.nodes[n]['stop_ids'].append(sid)
  if not g.has_edge(a,z):g.add_edge(a,z,source_rows=[])
  g[a][z]['source_rows'].append(r['event_source_id']);by_pattern[r['pattern_id']].append(r)
 return graphs,by_pattern,S,R

def sequence(g,r):
 """Longest directly connected published event path within this exact O-D arc.
 No union of disjoint daily runs, and no ordering invented from city proximity.
 """
 u,v=r['_u'],r['_v'];nodes=(nx.descendants(g,u)|{u})&(nx.ancestors(g,v)|{v});sub=g.subgraph(nodes)
 if not nx.is_directed_acyclic_graph(sub):return None
 best={u:[u]}
 for n in nx.topological_sort(sub):
  if n not in best:continue
  for z in sub.successors(n):
   cand=best[n]+[z]
   if z not in best or len(cand)>len(best[z]):best[z]=cand
 return best.get(v)
if __name__=='__main__':
 B=json.load(open(P/'bundle.json'));BASE=json.load(open(P.parents[1]/'research/through_services/bundle.json'));gs,byp,S,R=build(B,BASE);results=[]
 for pid,rs in byp.items():
  seqs=[(sequence(gs[r['_key']],r),r) for r in rs];seqs=[(q,r) for q,r in seqs if q];q,r=max(seqs,key=lambda x:len(x[0]));cities=[x[0] for x in q];results.append(dict(pattern_id=pid,operator=r['operator_id'],origin=r['origin_city'],destination=r['destination_city'],cities=cities,event_path=q,source_row=r['event_source_id']))
 (P/'source_event_sequence_candidates.json').write_text(json.dumps(results,ensure_ascii=False,indent=2));print('patterns',len(results));print(json.dumps([r for r in results if len(set(r['cities']))>2],ensure_ascii=False,indent=2)[:18000])
