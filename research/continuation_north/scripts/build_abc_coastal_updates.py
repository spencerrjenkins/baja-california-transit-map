#!/usr/bin/env python3
"""Add only the published MEX1D section of ordinary ABC La Línea service.

Service identity and corridor evidence come from the safety-map review bundle.
The existing licensed OSM graph supplies road geography only. This script never
modifies that bundle, the stable northern bundle, canonical data or other roads.
"""
import hashlib
import json
import math
import pickle
import sys
from pathlib import Path

import networkx as nx
from pyproj import Geod

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[1]
if ROOT.name == 'research':
    ROOT = ROOT.parent
INTERCITY = ROOT / 'research/expansion_intercity'
sys.path.insert(0, str(INTERCITY / 'scripts'))
from road_graph import Roads  # Defines the class used by our existing graph.

SAFETY = ROOT / 'research/safety_map_review/bundle.json'
data = json.loads(SAFETY.read_text())
route_id = 'smr_abc_tijuana_linea_rosarito_ensenada'
route = next(row for row in data['routes'] if row['id'] == route_id)
patterns = {row['id']: row for row in data['patterns']}
graph = pickle.loads((INTERCITY / 'cache/road_graph.pkl').read_bytes())
geod = Geod(ellps='WGS84')


def distance(a, b):
    return abs(geod.inv(a[0], a[1], b[0], b[1])[2])


def allowed_edge(u, v):
    edge = graph.g[u][v]
    refs = str(edge.get('ref', '')).replace(';', ' ').split()
    # Strict corridor membership: no penalized fallback to unknown city roads.
    return ('1D' in refs
            and edge.get('highway') in ['motorway', 'trunk', 'motorway_link', 'trunk_link']
            and all(-117.20 < xy[0] < -116.69 and 31.89 < xy[1] < 32.53
                    for xy in edge['coords']))


strict = nx.subgraph_view(graph.g, filter_edge=allowed_edge)
# Actual source-road nodes, not terminals, stops, locality centroids or invented
# boarding points. Each direction follows a separately solved directed path.
jobs = [
    ('smr_abc_coastal_outbound', 155095216, 1271661943,
     'MEX1D near Playas de Tijuana → San Miguel toll-road approach'),
    ('smr_abc_coastal_inbound', 1271662068, 663409304,
     'MEX1D San Miguel toll-road approach → near Playas de Tijuana'),
]
updates = {'patterns': [], 'routes': []}
audit = []
sources = ['smr_src_wtrf_rosarito_2024', 'smr_src_wtrf_ensenada_2025',
           'ei_osm_road_reference']
missing = [
    'La Línea / Plaza Viva terminal ↔ north MEX1D section: exact urban approach unverified',
    'Rosarito: published intermediate stop, but motorway exit/re-entry and boarding frontage unlocated',
    'San Miguel toll-road approach ↔ Ensenada Calle Sexta: exact urban approach unverified',
    'Exact terminal bays, stop sides, toll-booth lanes and present operating diversions unverified',
]
note = (' APPROXIMATE PARTIAL COASTAL HIGHWAY REFERENCE. The opened2024/2025 '
        'guides separately describe ABC La Línea–Rosarito–Ensenada and its return '
        'on the coastal toll corridor. This geometry draws only the named MEX1D '
        'road section near Playas de Tijuana–San Miguel; it does not reach either '
        'source terminal. Unknown La Línea and Ensenada urban approaches, '
        'Rosarito exit/re-entry/boarding spur and exact toll-booth lanes are not '
        'drawn. Road-control nodes are not passenger stops. Each direction is '
        'solved independently on the directed source road graph, strictly '
        'restricted to MEX1D-tagged edges; the inbound line is not a reversal '
        'of the outbound line. Exact bus turns and current operation remain '
        'unverified. No road-derived bus duration, calendar, price or extra '
        'journey is created. Original road vertices are preserved; only original '
        'straight source edges exceeding2km receive explicitly derived '
        'collinear subdivisions for display spacing.')

for pattern_id, start, finish, extent in jobs:
    nodes = nx.shortest_path(strict, start, finish, weight='length')
    edges = [graph.g[a][z] for a, z in zip(nodes, nodes[1:])]
    raw = []
    way_ids = []
    for edge in edges:
        assert '1D' in str(edge.get('ref', '')).replace(';', ' ').split()
        coords = [list(xy[:2]) for xy in edge['coords']]
        if raw:
            assert raw[-1] == coords[0], 'Disconnected source roads'
            raw.extend(coords[1:])
        else:
            raw.extend(coords)
        way_ids.append(edge['way_id'])
    rendered = [raw[0]]
    derived = 0
    subdivisions = []
    for i, (a, z) in enumerate(zip(raw, raw[1:])):
        length = distance(a, z)
        n = max(1, math.ceil(length / 1995.0))
        if n > 1:
            subdivisions.append(dict(source_edge_index=i,
                                     source_edge_metres=round(length, 3),
                                     derived_vertices=n-1))
        for step in range(1, n):
            q = step / n
            rendered.append([a[0] + q * (z[0] - a[0]),
                             a[1] + q * (z[1] - a[1])])
            derived += 1
        rendered.append(z)
    maximum = max(distance(a, z) for a, z in zip(rendered, rendered[1:]))
    assert maximum <= 2000.0
    original = patterns[pattern_id]
    patch = dict(
        id=pattern_id,
        geometry=dict(type='LineString', coordinates=rendered),
        geometry_class='approximate_corridor',
        geometry_confidence='Published coastal MEX1D corridor; exact bus turns, terminal approaches and Rosarito boarding spur unknown',
        geometry_extent=extent + '; partial marketed route only',
        geometry_is_partial=True,
        unmapped_sections=missing,
        geometry_source='Opened source guides establish service/corridor; directed OSM roads provide geography only',
        road_control_nodes=[dict(osm_node_id=start, lonlat=graph.coords[start], role='highway_reference_not_boarding'),
                            dict(osm_node_id=finish, lonlat=graph.coords[finish], role='highway_reference_not_boarding')],
        road_length_km=round(sum(distance(a, z) for a, z in zip(raw, raw[1:])) / 1000, 3),
        osm_way_ids=list(dict.fromkeys(way_ids)),
        original_road_vertex_count=len(raw),
        rendered_vertex_count=len(rendered),
        derived_source_edge_subdivision_vertex_count=derived,
        maximum_rendered_segment_metres=round(maximum, 3),
        simplification_tolerance_metres=0,
        source_ids=list(dict.fromkeys(original.get('source_ids', []) + sources)),
        notes=original.get('notes', '') + note,
    )
    updates['patterns'].append(patch)
    audit.append(dict(
        pattern_id=pattern_id,
        directed_graph_nodes=nodes,
        source_refs=sorted(set(edge.get('ref', '') for edge in edges)),
        source_highways=sorted(set(edge.get('highway') for edge in edges)),
        source_road_coordinates_sha256=hashlib.sha256(json.dumps(raw, separators=(',', ':')).encode()).hexdigest(),
        start_road_control=dict(osm_node_id=start, lonlat=graph.coords[start]),
        end_road_control=dict(osm_node_id=finish, lonlat=graph.coords[finish]),
        length_metres=round(sum(distance(a, z) for a, z in zip(raw, raw[1:])), 3),
        original_vertices=len(raw), rendered_vertices=len(rendered),
        derived_subdivision_vertices=derived,
        maximum_original_edge_metres=round(max(distance(a, z) for a, z in zip(raw, raw[1:])), 3),
        maximum_rendered_edge_metres=round(maximum, 3),
        source_edges_subdivided=subdivisions,
        partial_extent=True,
        unmapped_sections=missing,
        contiguous_source_nodes=True,
        strict_mapped_edges_all_MEX1D=True,
        original_vertices_all_retained=True,
    ))
assert updates['patterns'][0]['geometry']['coordinates'] != list(reversed(updates['patterns'][1]['geometry']['coordinates']))
updates['routes'].append(dict(
    id=route_id,
    geometry_class='approximate_corridor',
    geometry_confidence='Only published MEX1D coastal road section mapped; full terminal-specific itinerary remains incomplete',
    source_ids=list(dict.fromkeys(route.get('source_ids', []) + sources)),
    geometry_notes='Approximate partial MEX1D reference near Playas de Tijuana–San Miguel. La Línea/Calle Sexta urban approaches and Rosarito boarding spur remain undrawn. Road reference does not establish current operation or exact service turns.',
))
result = dict(
    id='cn_abc_coastal_reference_updates',
    prepared_at='2026-11-03',
    source_guide_retrieval_dates='Retained in safety-map source ledger; no additional live query in this geometry task',
    method='Independent directed strict-MEX1D paths between actual OSM road nodes; preserve original vertices, subdividing source-straight edges only where necessary for2km geodesic display spacing.',
    road_attribution='© OpenStreetMap contributors, ODbL1.0; Geofabrik Mexico snapshot2026-10-31T21:23:06Z; source ledger ei_osm_road_reference. https://www.openstreetmap.org/copyright',
    updates=updates,
    audit=dict(status='pass', patterns=audit,
               no_service_facts_created=True,
               no_boarding_points_created=True,
               no_source_geometry_reversed_for_return=True,
               no_unknown_urban_approach_drawn=True,
               no_fallback_to_other_highway_references=True),
)
target = HERE / 'abc_corridor_updates.json'
target.write_text(json.dumps(result, ensure_ascii=False, indent=2))
print(json.dumps(dict(file=str(target), pattern_count=len(audit),
                      patterns=[{k:row[k] for k in ['pattern_id','length_metres','original_vertices','rendered_vertices','maximum_rendered_edge_metres']} for row in audit]), indent=2))
