import json,pathlib,copy,collections
D=pathlib.Path(__file__).parent;B=json.load(open(D/'ensenada_vectors.json'));base=json.load(open(D.parent/'municipal_gis/bundle.json'));pids={p['id'] for p in B['patterns']};ids={ps['stop_id'] for ps in base['pattern_stops'] if ps['pattern_id'] in pids};pnames={p['id']:next(r['name'] for r in B['routes'] if r['id']==p['route_id']) for p in B['patterns']};refs=collections.defaultdict(list)
for ps in base['pattern_stops']:
 if ps['pattern_id'] in pids:refs[ps['stop_id']].append({'pattern_id':ps['pattern_id'],'route_name':pnames[ps['pattern_id']],'sequence':ps.get('sequence'),'source_stop_label':ps.get('source_stop_label')})
B['stops']=[]
for original in base['stops']:
 if original['id'] not in ids:continue
 s=copy.deepcopy(original);s['source_ids']=sorted(set(s['source_ids']));s['source_pattern_labels']=refs[s['id']];s['original_catalog_name']=s['name'];s['location_type']='catalog_mapped_boarding_location';s['boarding_side']='unknown';s['entrance_precision']='unknown';s['physical_station_verified']=False
 if s['stop_type']=='terminal':
  s.update(stop_type='route_endpoint',location_type='catalog_route_start_or_end',name=s['name'].replace(' — punto Inicio/Fin',' — inicio/fin de recorrido (catálogo)'))
  s['notes']='Catalog marks this coordinate Inicio/Fin/isTerminal. This establishes a mapped route endpoint, not a separately verified terminal building, station, staffed ticket office, platform or boarding side. Coordinate retained exactly; no snap applied.'
 else:s['notes']='Numbered location in public route catalog; a source mapped boarding location, not an independently verified physical station. Source sequence/labels are retained for every associated pattern. Exact name, street side, entrance, signage and accessibility unknown. Coordinates retained exactly with no snapping; only exactly coincident source points merged.'
 B['stops'].append(s)
B['metadata']={'cutoff':'2026-11-01','scope':'12 Ensenada public catalog paths plus613 existing mapped stop/endpoint records; no new service identities invented.','alignment_audit':'ensenada_stop_alignment.json','rights':'Copyright remains source-specific; no blanket compilation license or public-domain claim. Raw caches excluded from redistribution.'}
(D/'ensenada_vectors.json').write_text(json.dumps(B,ensure_ascii=False,indent=2)+'\n')
print(len(B['stops']),'stop records refined;14 source endpoint markers no longer presented as independently verified bus terminals')
