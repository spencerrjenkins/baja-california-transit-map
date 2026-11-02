#!/usr/bin/env python3
"""Map the explicitly published Hwy1/1D peninsula corridor, not precise coach turns.
This construction does not create stops from locality/control coordinates.
Each direction is solved independently on directed OSM roads. No line reversing.
"""
import json,pickle,sys
from pathlib import Path
from road_graph import Roads
P=Path(__file__).resolve().parents[1];ROOT=P.parents[1];G=pickle.loads((P/'cache/road_graph.pkl').read_bytes());BASE=json.load(open(ROOT/'research/through_services/bundle.json'))
# Independently published real terminal features from baseline source inventory.
ST={r['id']:r for r in BASE['stops']};print({k:(v.get('lon'),v.get('lat')) for k,v in ST.items() if k.startswith('ts_terminal_')},flush=True)
# Road junction/reference locations, not claimed boarding points. Controls only
# constrain the explicitly published highway; exact terminal last-mile unknown.
C={'Tijuana':[-116.9600201,32.5176323],'Ensenada':[-116.61963247637283,31.87232145], 'San Quintín':[-115.93816,30.56137],'El Rosario':[-115.72492,30.05877],'Cataviña':[-114.72085,29.73215],'Punta Prieta':[-114.15516,28.92871],'Guerrero Negro':[-114.010,27.995],'Santa Rosalía':[-112.26392,27.33645],'Loreto':[-111.35274,26.00635],'Ciudad Insurgentes':[-111.77616,25.26228],'Ciudad Constitución':[-111.65804,25.03211],'La Paz':[-110.31550485208334,24.16339495],'Cabo San Lucas':[-109.92636,22.89859],'Mexicali':[-115.4693379,32.6369139],'San Felipe':[-114.84442896145579,31.01694375],'Tecate':[-116.624803,32.5735702]}
JOBS=[('Tijuana','La Paz',['Ensenada','San Quintín','El Rosario','Cataviña','Punta Prieta','Guerrero Negro','Santa Rosalía','Loreto','Ciudad Insurgentes','Ciudad Constitución']),('Ensenada','La Paz',['San Quintín','El Rosario','Cataviña','Punta Prieta','Guerrero Negro','Santa Rosalía','Loreto','Ciudad Insurgentes','Ciudad Constitución']),('Ensenada','Guerrero Negro',['San Quintín','El Rosario','Cataviña','Punta Prieta']),('Ensenada','Santa Rosalía',['San Quintín','El Rosario','Cataviña','Punta Prieta','Guerrero Negro']),('Ensenada','San Quintín',[]),('Mexicali','San Felipe',[]),('Ensenada','Tecate',[]),('Mexicali','Tecate',[]),('Mexicali','Tijuana',['Tecate'])]
rows=[]
for a,b,via in JOBS:
 for direction in ['outbound','inbound']:
  controls=[C[a]]+[C[x] for x in via]+[C[b]]
  if direction=='inbound':controls=controls[::-1] # controls reversed, geometry recalculated on directed roads
  try:
   allowed={'5'} if b=='San Felipe' else {'3'} if b=='Tecate' and a=='Ensenada' else {'2','2D'} if a=='Mexicali' else {'1','1D'}; x=G.route(controls[0],controls[-1],allowed,via=controls[1:-1]);x.update(id='ei_hwy1_'+a.lower().replace(' ','_')+'_'+b.lower().replace(' ','_')+'_'+direction,origin=a if direction=='outbound' else b,destination=b if direction=='outbound' else a,direction=direction,geometry_class='approximate_corridor',confidence='low_for_exact_service_path_mapped_highway_reference_only',source_ids=['ei_wikivoyage_peninsula_hwy','ei_osm_road_reference'],notes='Source explicitly places ABC/Águila along Hwy1/1D, with terminals in these towns. This line reconstructs that regional highway corridor, not verified service-specific turns, terminal approaches, branch operation, or intermediate boarding. No city controls are exported as stops. Exact terminal-to-highway last mile is unresolved. Each direction independently uses OSM one-way roads; neither direction is assumed by reversing the other geometry.');rows.append(x);print(x['id'],x['road_length_km'],x['endpoint_reference_offsets_m'],len(x['geometry']['coordinates']),flush=True)
  except Exception as e:print('ERROR',a,b,direction,type(e).__name__,str(e),flush=True)
(P/'peninsula_corridors.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));print('COMPLETE',len(rows))
