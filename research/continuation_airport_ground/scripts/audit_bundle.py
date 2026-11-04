#!/usr/bin/env python3
"""Evidence/relationship checks for the bounded airport-provider expansion."""
import hashlib
import json
from collections import Counter
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]
ROOT=BASE.parents[1]
b=json.loads((BASE/'bundle.json').read_text())
c=json.loads((ROOT/'data/canonical.json').read_text())
d=json.loads((BASE/'directory_reconciliation.json').read_text())
t=json.loads((BASE/'taxigap_tariff_facts.json').read_text())
checks=[]
def check(name, valid, details=None):
    checks.append(dict(check=name,status='pass' if valid else 'FAIL',details=details))

for table,rows in b.items():
    check('unique_ids_'+table,len({x['id'] for x in rows})==len(rows))
sources={x['id'] for x in b['sources']}|{x['id'] for x in c['sources']}
check('source_references_resolve',all(s in sources for rows in b.values() for r in rows for s in r.get('source_ids',[])))
operators={x['id'] for x in b['operators']}|{x['id'] for x in c['operators']}
routes={x['id'] for x in b['routes']}
patterns={x['id'] for x in b['patterns']}
stops={x['id']:x for x in c['stops']}
check('operator_foreign_keys',all(x['operator_id'] in operators for x in b['routes']+b['inventory_leads'] if x.get('operator_id')))
check('route_pattern_foreign_keys',all(x['route_id'] in routes for x in b['patterns']+b['fares']))
check('airport_reference_associations_resolve',all(x['pattern_id'] in patterns and x['stop_id'] in stops for x in b['pattern_stops']))
check('one_shared_reference_per_airport_no_new_points',not b['stops'] and {x['stop_id'] for x in b['pattern_stops']}=={'core_airport_TIJ','core_airport_MXL'})
check('reference_points_not_booths',all('NOT a taxi rank' in r['reference_point_precision'] for r in b['routes']) and all(x['association_role']=='airport_reference_not_verified_boarding_point' and x['stop_sequence'] is None for x in b['pattern_stops']))
check('no_fixed_geometry_or_polygons',all(x['geometry'] is None and x['geometry_class']=='unknown' for x in b['patterns']) and all(not r.get('service_polygon') for r in b['routes']))
check('no_business_hours_as_timetables',not b['schedules'] and not b['service_calendars'] and all('not a departure timetable' in r['business_hours_scope'] for r in b['routes']))
check('all_directory_pages_and_entries_accounted_for',len(d['rows'])==16 and Counter(x['airport'] for x in d['rows'])=={'TIJ':13,'MXL':3} and len(b['source_route_records'])==16 and all(x.get('disposition') for x in d['rows']))
check('seven_directory_provider_names_no_extra_fixed_route',len(b['routes'])==7 and Counter(x['origin'] for x in b['routes'])=={'Aeropuerto Internacional de Tijuana (Mexico side)':5,'Aeropuerto Internacional de Mexicali':2} and all(x['mode']=='on_demand' for x in b['routes']))
check('shared_tta_saasa_phone_unmerged_warning',any(x['id']=='ag_reconcile_tta_saasa' and 'unresolved' in x['notes'] for x in b['reconciliation']))
check('mas_taxis_not_eighth_provider',not any('mastaxis' in x['id'] for x in b['routes']) and any(x['id']=='ag_mastaxis_inbound_mxl_public_transfer' and x['fare_amount'] is None for x in b['inventory_leads']))
check('all_ten_fare_images_transcribed',t['image_count']==10 and len({x['source_id'] for x in t['rows']})==10)
check('184_destination_rows_706_price_cells',len(t['rows'])==184 and sum(len(x['prices']) for x in t['rows'])==706)
# Independently expand grouped fares and compare every source-row/column/amount.
expected=Counter((r['id'],p['vehicle_original'],p['capacity_original'],p['amount']) for r in t['rows'] for p in r['prices'])
actual=Counter((rid,f['vehicle_class_original'],f['capacity_original'],f['amount']) for f in b['fares'] for rid in f['source_tariff_row_ids'])
check('all706_cells_losslessly_represented_in73_fares',actual==expected and len(b['fares'])==73)
check('currency_and_effective_date_not_invented',all(f['currency'] is None and f['effective_date'] is None and f['evidence_type']=='published_undated_tariff' for f in b['fares']))
def cell(group,dest,col):
    return next(x['prices'][col]['amount'] for x in t['rows'] if x['group']==group and x['destination_original']==dest)
check('visual_exception_prices_preserved',cell('Zona 1','Col. Aeropuerto',0)==300 and cell('Zona 4','Sanchez Taboada',0)==570 and cell('Hoteles','Hotel Avid',3)==1500 and cell('Hoteles','Hotel Holiday Inn',3)==1600 and cell('Foraneos','Valle De Guadalupe',1)==3800)
check('no_tariff_destination_generated_as_stop_or_route',not b['stops'] and len(b['routes'])==7)
check('historic2018_award_date_not_current_contract',next(x for x in b['sources'] if x['id']=='ag_src_mxl_taxi_award2018')['publication_date']=='2018-01-03' and all(r['status_as_of'] is None for r in b['routes']))
check('accessibility_and_payment_unknown',all(r['wheelchair_accessibility']=='unknown' for r in b['routes']) and all(f['payment_methods']=='unknown' for f in b['fares']))
check('no_invalid_normalized_free_fare',all(f['amount']>0 for f in b['fares']))
check('source_record_canonical_references',all(x.get('canonical_route_id') is None or x['canonical_route_id'] in routes for x in b['source_route_records']))
check('non_booth_airport_coordinates_retained',all(stops[s].get('stop_type')=='airport' or 'reference' in str(stops[s]).lower() for s in ['core_airport_TIJ','core_airport_MXL']))
check('all_new_retrieval_dates_november3',all(s['retrieved_at']=='2026-11-03' for s in b['sources']))
result=dict(bundle_sha256=hashlib.sha256((BASE/'bundle.json').read_bytes()).hexdigest(),checks=len(checks),errors=sum(x['status']!='pass' for x in checks),results=checks)
(BASE/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(checks=result['checks'],errors=result['errors'],bundle_sha256=result['bundle_sha256'])))
if result['errors']:raise SystemExit(1)
