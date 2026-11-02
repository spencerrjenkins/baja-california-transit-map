#!/usr/bin/env python3
"""Add local passenger-question checks to the frozen boundary/island audit."""
import csv
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def main():
    data=json.loads((ROOT/"data/canonical.json").read_text())
    source=ROOT/"research/through_services/PASSENGER_SCENARIOS.json"
    if not source.exists():source=ROOT/"audits/PASSENGER_SCENARIOS.json"
    report=json.loads(source.read_text())
    routes={r["id"]:r for r in data["routes"]}
    records=[
        ("scenario_urban_peripheral","Ojo de Agua → Clínica1 IMSS, Tijuana",["tj_acgoc1"],"Named source landmarks and reported cream/guinda livery; exact boarding side and most coordinates unresolved.","Catalog direction Ojo de Agua → Clínica1; reverse divergence not established.","No defensible schedule, frequency or running time found.","Fare and payment unknown.","No protected transfer or accessible path established.","General public category; actual vehicle/stop wheelchair boarding unknown."),
        ("scenario_intermunicipal_local","Tecate → Valle de las Palmas",["tec_valle_1","tec_hongo_4"],"Operator-linked source maps provide geographic traces; exact current boarding bay/stop and public stopping practice need confirmation.","Operator source trace includes out-and-return linework; not two independently verified directional patterns.","Current endpoint departures, weekdays, headways and running times unresolved; older planning information is not a current timetable.","Current fare and payment unknown.","Two operator records are alternatives, not an assumed vehicle-to-vehicle connection.","Public operator route advertised; actual boarding eligibility and accessibility must be confirmed."),
        ("scenario_rural_valley","Los Algodones / Ciudad Morelos → Mexicali valley",["mg_route_rutas_suburbanas26_4"],"Official route geometry and named corridor exist; no invented evenly spaced boarding stops.","Source geometry orientation does not establish a boarding direction or reverse stopping pattern.","GIS says 5:00–9:00, with no day/direction/effective date; potentially erroneous, not silently changed to21:00. Departures and running time unknown.","Fare unknown; no zero placeholder.","Connections to Andrade port require separately verified pedestrian access and boarding; no guessed walk drawn.","Source marks operation and public category; independent operation and access not observed."),
        ("scenario_eligibility_school","Eligible student → UABC Mexicali on COMUNDER",["core_comunder_3"],"Published timed points and route geometry are available; exact source boarding landmarks appear in the pattern popup and stop tables.","Read the separate matutino/vespertino source patterns; do not reverse one line to invent a return.","Source clocks are published, but exact school-term dates, weekday operation and holidays remain unverified. Source time conflicts elsewhere are flagged.","MXN0 for selected enrolled beneficiaries, supported by official enrollment publication; credential required.","No guaranteed university transfer or minimum connection time established.","Selected students must register and obtain the program credential. Vehicle and stop accessibility unknown."),
    ]
    for id,name,routeids,boarding,direction,timing,cost,transfers,access in records:
        for rid in routeids:
            if rid not in routes:raise KeyError(rid)
        sources=list(dict.fromkeys(s for rid in routeids for s in routes[rid].get("source_ids",[])))
        report["scenarios"]=[s for s in report["scenarios"] if s["id"]!=id]
        report["scenarios"].append(dict(id=id,name=name,cutoff="2026-11-01",test_service_date="2026-11-02",status="partial",end_to_end_trip_ready=False,route_ids=routeids,stop_ids=[],crossing_ids=[],boarding=boarding,direction=direction,timing=timing,cost=cost,transfers=transfers,eligibility_and_access=access,unknowns=["Current operation and exact service-date applicability","Complete directional boarding and passenger fields","Operational reliability and actual accessibility"],source_ids=sources,examples=[],finding="Published facts are usable as research leads; essential unknowns prevent a complete travel-ready itinerary."))
    # Review-specific replacements supersede stale initial prose by stable ID.
    refreshed=ROOT/"research/expansion_south/expanded_scenarios.json"
    if refreshed.exists():
        revision=json.loads(refreshed.read_text())
        byid={row["id"]:row for row in report["scenarios"]}
        byid.update({row["id"]:row for row in revision["scenarios"]})
        report["scenarios"]=list(byid.values())
        report["metadata"]["expanded_scenario_audit"]=revision["metadata"]
    report["metadata"].update(scenario_count=len(report["scenarios"]),canonical_sha256=hashlib.sha256((ROOT/"data/canonical.json").read_bytes()).hexdigest(),local_scenario_method="Four additional local checks read actual canonical IDs; no itinerary router, field observation or inferred walking path.")
    out=ROOT/"output/audits";out.mkdir(parents=True,exist_ok=True)
    (out/"PASSENGER_SCENARIOS.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    rows=report["scenarios"];keys=list(dict.fromkeys(k for row in rows for k in row))
    with (out/"PASSENGER_SCENARIOS.csv").open("w",encoding="utf-8",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=keys);writer.writeheader()
        for row in rows:writer.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in row.items()})
    text=["# Passenger scenario audit\n\nResearch updated November 2, 2026; original scenarios November 1. These are source-question checks, not promised itineraries. Every end-to-end scenario retains essential gaps. All identifiers refer to the delivered canonical dataset.\n"]
    for row in rows:
        text.append("## "+row["name"]+"\n\n"+"\n\n".join("**"+label+":** "+row[field] for label,field in [("Boarding","boarding"),("Direction","direction"),("Timing","timing"),("Cost","cost"),("Transfers","transfers"),("Eligibility/access","eligibility_and_access")])+"\n\nRoute IDs: `"+"`, `".join(row["route_ids"])+"`. Source IDs: `"+"`, `".join(row["source_ids"])+"`.\n\nStatus: **partial**. "+row["finding"]+"\n")
    (out/"PASSENGER_SCENARIOS.md").write_text("\n".join(text),encoding="utf-8")
    print(json.dumps(report["metadata"],indent=2))


if __name__=="__main__":main()
