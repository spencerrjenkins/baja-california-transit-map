#!/usr/bin/env python3
"""Build additive/revision research bundle; preserve source-authoritative inputs."""
import json, pathlib, copy, hashlib
D=pathlib.Path(__file__).parent

def main():
    e=json.loads((D/'ensenada_vectors.json').read_text())
    b={k:[] for k in ['sources','operators','routes','patterns','stops','pattern_stops','service_calendars','schedules','fares','travel_times','gaps','coverage','field_evidence','reconciliation','inventory_leads','exclusions','discovery_log']}
    b['updates']={k:copy.deepcopy(e[k]) for k in ['sources','routes','patterns','stops','gaps']}
    for k in ['field_evidence','reconciliation']:
        b[k]=copy.deepcopy(e[k])
    # Previous withholding gaps are revised, rather than retained as open work.
    for r in b['updates']['gaps']:
        r['status']='resolved_geometry_restored_source_rights_retained'
        r['required_action']='No geometry acquisition remains for this catalog pattern. Keep copyright and attribution; currentness/calendar/boarding validation remain separate unresolved questions.'
    b['coverage'].append(dict(id='sx_coverage_ensenada_catalog_vectors',municipality='Ensenada',mode='urban_bus_and_eligibility_bus',inventory_source_ids=[s['id'] for s in e['sources']],checked_at='2026-11-02',known_records=12,mapped_route_shapes=12,with_catalog_stops=12,denominator_known=False,status='found',notes=f"All 12 discovered Rutea MX paths restored with exact source coordinates; {len(e['stops'])} existing source-mapped boarding/endpoint points retained. 772 ordered stop-pattern associations audited:770 within30m,2 within78m. This observation supersedes prior geometry-withheld catalog counts; current operation, street side and calendar remain unverified. Not a complete Ensenada roster."))
    for filename in ['additional_services.json','rural_corridor_bundle.json']:
        extra=D/filename
        if not extra.exists():continue
        x=json.loads(extra.read_text())
        for k,rows in x.items():
            if k in b and isinstance(rows,list):b[k].extend(rows)
            elif k=='updates':
                for table,patches in rows.items():b['updates'].setdefault(table,[]).extend(patches)
    b['metadata']=dict(cutoff='2026-11-02',scope='Southern/local expansion and restored Ensenada factual source vectors',geometry_alignment_audit='ensenada_stop_alignment.json',raw_cache_redistribution=False,source_rights='Retained source-specific copyright; no blanket open-data license asserted.')
    (D/'bundle.json').write_text(json.dumps(b,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'new':{k:len(v) for k,v in b.items() if isinstance(v,list)},'updates':{k:len(v) for k,v in b['updates'].items()}},indent=2))
if __name__=='__main__':main()
