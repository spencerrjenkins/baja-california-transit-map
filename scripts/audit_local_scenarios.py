#!/usr/bin/env python3
"""Add local passenger-question checks to the frozen boundary/island audit."""
import csv
from datetime import date,timedelta
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def checkpoint(relative):
    """Resolve the development input or the same packaged factual checkpoint."""
    path=ROOT/"research"/relative
    return path if path.exists() else ROOT/"research/checkpoints"/relative


def merge_scenarios(report,rows):
    byid={row["id"]:row for row in report["scenarios"]}
    byid.update({row["id"]:row for row in rows})
    report["scenarios"]=list(byid.values())


def continuation_scenarios(data,baseline):
    """Normalize source-question records; dates are never an operation promise."""
    routes={r["id"]:r for r in data["routes"]}
    patterns={r["id"]:r for r in data["route_patterns"]}
    schedules={r["id"]:r for r in data["departures_or_frequency_bands"]}
    calendars={r["id"]:r for r in data["service_calendars"]}
    cutoff=data["metadata"]["cutoff"]
    result=[]

    def enrich(row):
        row=dict(row)
        row.setdefault("cutoff",cutoff)
        row.setdefault("test_service_date",None)
        row.setdefault("status","partially_documented_not_trip_ready")
        row["end_to_end_trip_ready"]=False
        selected=[routes[rid] for rid in row["route_ids"]]
        row.setdefault("pattern_ids",[p["id"] for p in patterns.values() if p["route_id"] in row["route_ids"]])
        associated_patterns=[patterns[pid] for pid in row["pattern_ids"]]
        row.setdefault("stop_ids",list(dict.fromkeys(sid for r in selected+associated_patterns for sid in r.get("stop_ids",[]))))
        row.setdefault("schedule_ids",[s["id"] for s in schedules.values() if s.get("pattern_id") in row["pattern_ids"]])
        row.setdefault("calendar_ids",list(dict.fromkeys(schedules[sid]["calendar_id"] for sid in row["schedule_ids"] if schedules[sid].get("calendar_id"))))
        row.setdefault("fare_ids",[f["id"] for f in data["fares"] if f.get("route_id") in row["route_ids"]])
        row["source_ids"]=list(dict.fromkeys(row.get("source_ids",[])+[sid for r in selected+associated_patterns for sid in r.get("source_ids",[])]))
        row.setdefault("crossing_ids",[])
        row.setdefault("examples",[])
        row.setdefault("unknowns",["Current operation and exact service-date applicability","Precise boarding and accessibility"])
        row.setdefault("finding","Source facts answer part of the passenger question; unresolved access, boarding, calendar or timing prevents a complete itinerary.")
        return row

    for original in baseline["scenarios"]:
        row=dict(original)
        row["name"]=row.pop("scenario")
        row["eligibility_and_access"]=row.pop("eligibility")+" Wheelchair boarding remains unknown."
        row["unknowns"]=row.pop("blocking_gaps")
        row["cutoff"]=baseline.get("checked_at",cutoff)
        if row["id"]=="cs_scenario_comunder601":
            row["pattern_ids"]=["core_comunder_27_matutino","core_comunder_27_vespertino"]
            row["schedule_ids"]=[pid+"_schedule" for pid in row["pattern_ids"]]
            row["stop_time_ids"]=[pid+"_t1" for pid in row["pattern_ids"]]
            row["calendar_checks"]=[]
            today=date.fromisoformat(cutoff)
            for period,weekday,weekday_number,other in [("matutino","friday",4,"sunday"),("vespertino","sunday",6,"friday")]:
                sch=schedules["core_comunder_27_"+period+"_schedule"]
                cal=calendars[sch["calendar_id"]]
                check_date=today+timedelta(days=(weekday_number-today.weekday())%7)
                row["calendar_checks"].append(dict(calendar_id=cal["id"],schedule_id=sch["id"],check_date=check_date.isoformat(),source_weekday=weekday,weekday_flag=cal.get(weekday),opposite_weekday=other,opposite_weekday_flag=cal.get(other),term_start=cal.get("start_date"),term_end=cal.get("end_date"),service_on_check_date_confirmed=False,interpretation="Weekday flags only; this test does not establish operation on the check date or any school-term/holiday dates."))
            row["timing"]="Operator source clocks remain Friday 17:15 UABC Central Mexicali → San Felipe and Sunday 17:15 reverse. Tender specifies 17:00 for the same flows. The separate weekday calendars exclude the other flow's weekday, but have unknown school-term boundaries/holidays and do not confirm a trip on a particular Friday or Sunday."
        result.append(enrich(row))

    # The safety-map reconciliation separates the source-published bus from a
    # differently described taxi; a third catalog identity remains unresolved.
    bus=routes["smr_azulyblanco_playas_centro_bus2"]
    taxi=routes["tj_tboacp1"]
    uncertain_taxi=routes["tj_tbacpl"]
    busfare=next(f for f in data["fares"] if f.get("route_id")==bus["id"] and f.get("amount") is not None)
    result.append(enrich(dict(id="scenario_playas_ruta2_bus_vs_taxi",name="Playas–Centro: identify Azul y Blanco Ruta 2 bus versus Playas taxis",route_ids=[bus["id"],taxi["id"],uncertain_taxi["id"]],
        boarding="The bus source gives Constitución between 2nd/3rd as a boarding lead; yellow/white Playas taxis are separately reported at Calle 3/Miguel F. Martínez. Exact current bay/frontage is unverified. Source livery/mode labels do not certify a particular vehicle.",
        direction="The bus community trace covers Playas–Centro. Its longer historical Álamos corridor remains a separate unlocated extent, not a current through-trip promise. The Blanco y Azul Pasajero taxi identity may duplicate/misclassify this bus; it is not proof of an extra vehicle.",
        timing="The bus has no defensible current calendar/headway. The yellow/white taxi catalog reports night/24-hour operation and a headway ceiling, without verified dates, direction or minimum interval. These claims are not transferred to the bus.",
        cost=f"Bus community quote {busfare['amount']:g} {busfare['currency']}; effective date, payment and segment applicability unverified. Current yellow/white taxi fare unknown; no common fare assumed.",
        transfers="These are separate or unresolved source identities, not an assumed transfer. No shared boarding bay, walking link or protected connection established.",
        eligibility_and_access=bus.get("eligibility","Current boarding restrictions unknown")+" Wheelchair boarding remains unknown for the bus and taxis.",
        stop_ids=["smr_boarding_a"],fare_ids=[busfare["id"]],source_ids=["smr_src_user_svg","smr_src_unilocal_playas_rank"],unknowns=["Current bus/taxi identities and exact boarding","Bus current dates/headway and full historical extent","Current taxi fare and applicability of night-service claim","Accessibility"],finding="The corrected bus is available as its own record; similar names/livery do not resolve every taxi identity or establish one combined service.")))

    abc=routes["smr_abc_tijuana_linea_rosarito_ensenada"]
    result.append(enrich(dict(id="scenario_abc_ordinary_la_linea",name="Ordinary ABC from Tijuana La Línea toward Rosarito/Ensenada",route_ids=[abc["id"]],
        boarding="La Línea/Plaza Viva is the border-area ABC terminal, distinct from Tijuana Central and the airport. Ensenada Calle Sexta and Rosarito frontage require exact current boarding confirmation; historical guide wording does not establish a platform.",
        direction="Sources separately describe outbound/return with Rosarito intermediate. Only the coastal MEX1D road section is mapped. Both urban terminal approaches and the Rosarito motorway/boarding spur remain undrawn.",
        timing="The 2025 guide's hourly windows are historical reports, not a current timetable. No dated departure, operating calendar, current route variant or service-specific running time established.",
        cost="The 2025 guide reports 215 MXN Tijuana–Ensenada; the 2024 Rosarito guide reports 65 MXN outbound with a different return price. These are historical guide quotes, not current 2026 ticket prices or final fees/payment conditions.",
        transfers="No automatic identity with the airport coach or every seller Tijuana market. No guaranteed cross-border connection or invented terminal walk.",
        eligibility_and_access="Reported public individual-ticket coach; present availability, boarding restrictions and wheelchair access unverified.",stop_ids=["smr_terminal_abc_linea"],unknowns=["Current ordinary La Línea departures/calendar","Exact Ensenada/Rosarito boarding frontage","Service-specific full road extent/variants","Current fare/payment and accessibility"],finding="The ordinary La Línea corridor is retained separately from airport service; partial road geometry and old guide clocks do not make a complete current itinerary.")))

    amarillos=[routes["cn_amarillos_tecate_"+n] for n in ["1","2","8","9"]]
    mapped=[p for p in patterns.values() if p.get("route_id") in [r["id"] for r in amarillos] and p.get("geometry")]
    result.append(enrich(dict(id="scenario_amarillos_source_circuits",name="Tecate Los Amarillos: read whole source circuits without inventing directional runs",route_ids=[r["id"] for r in amarillos],
        boarding="Operator names areas/landmarks, not verified formal stops, platforms or boarding sides. Circunvalación's neighborhood list and Express label do not supply exact boarding points.",
        direction="Mapped source circuits are retained whole: "+", ".join(routes[p["route_id"]]["name"] for p in mapped)+". Outward/return branches are not split into invented independent directional services. Ruta 8 Circunvalación and Ruta 9 Express retain their own named/unknown extents.",
        timing="No current route-specific departures, weekday/weekend calendar, headways or running times established. Circuit geometry does not supply recurrence or vehicle timing.",
        cost="No fare amount or current payment method established. An undated prepaid-card announcement does not verify present card acceptance or an eligible discount.",
        transfers="Route families are source alternatives, not a timed connection or proof of a shared interchange. No generic speed or walking-time assumption used.",
        eligibility_and_access="Operator-advertised public bus identities; current boarding restrictions and vehicle/stop accessibility unknown.",unknowns=["Current operation by route","Direction-specific boarding and complete extents","Calendar/headways/travel time","Fare/payment/card acceptance","Accessibility"],finding="Whole published circuits preserve useful geography, while named route lists and Express labels remain incomplete passenger instructions.")))

    colef=routes["cc_colef_playas"]
    sch=schedules["cc_colef_journey_4"]
    stops={s["id"]:s for s in data["stops"]}
    result.append(enrich(dict(id="scenario_colef_institutional_playas",name="Institutional COLEF Playas → San Antonio del Mar: eligibility and weekday template",route_ids=[colef["id"]],pattern_ids=[sch["pattern_id"]],schedule_ids=[sch["id"]],calendar_ids=[sch["calendar_id"]],
        boarding="Published origin: "+stops[sch["origin_stop_id"]]["name"]+". The first two named Playas pickups remain unlocated; the linked map covers only Corales–campus. Campus markers are source references, not independently confirmed entrances/platforms.",
        direction=patterns[sch["pattern_id"]]["direction"]+". This example reads the published endpoint schedule; it does not reinterpret all stop clocks as departure events or invent a reverse run.",
        timing="Published Monday–Friday template "+sch["departure_time"]+" → "+sch["arrival_time"]+" in "+sch["timezone"]+"; "+str(sch["duration_minutes"])+" minutes is a same-zone published clock difference, not observed running time. Current term dates, holidays and actual operation on a test date remain unconfirmed.",
        cost="Fare and payment unknown. Institutional transport is not assumed free or available as a public walk-up ticket.",
        transfers="No guaranteed connection to a public bus, campus activity or other COLEF departure; no missing pickup path or generic walk drawn.",
        eligibility_and_access=colef["eligibility"]+" Wheelchair boarding and assistance conditions unknown.",fare_ids=[],unknowns=["Current institution authorization/admission procedure","Actual school/working-term dates and exceptions","Unlocated early Playas pickups and exact campus entrance","Fare/payment","Accessibility"],examples=[dict(schedule_id=sch["id"],route_id=sch["route_id"],pattern_id=sch["pattern_id"],calendar_id=sch["calendar_id"],service_date=None,example_type="published_weekday_template_not_confirmed_operating_date",departure_time=sch["departure_time"],arrival_time=sch["arrival_time"],duration_minutes=sch["duration_minutes"])],finding="The endpoint timetable is useful only alongside institutional admission and unresolved dates; it does not establish unrestricted public service.")))
    return result


def main():
    data=json.loads((ROOT/"data/canonical.json").read_text())
    source=ROOT/"research/through_services/PASSENGER_SCENARIOS.json"
    if not source.exists():source=ROOT/"research/checkpoints/through_services/PASSENGER_SCENARIOS.json"
    if not source.exists():source=ROOT/"audits/PASSENGER_SCENARIOS.json"
    report=json.loads(source.read_text())
    routes={r["id"]:r for r in data["routes"]}
    records=[
        ("scenario_urban_peripheral","Ojo de Agua → Clínica1 IMSS, Tijuana",["tj_acgoc1"],"Named source landmarks and reported cream/guinda livery; exact boarding side and most coordinates unresolved.","Catalog direction Ojo de Agua → Clínica1; reverse divergence not established.","No defensible schedule, frequency or running time found.","Fare and payment unknown.","No protected transfer or accessible path established.","General public category; actual vehicle/stop wheelchair boarding unknown."),
        ("scenario_intermunicipal_local","Tecate → Valle de las Palmas",["tec_valle_1","tec_hongo_4"],"Operator-linked source maps provide geographic traces; exact current boarding bay/stop and public stopping practice need confirmation.","Operator source trace includes out-and-return linework; not two independently verified directional patterns.","Current endpoint departures, weekdays, headways and running times unresolved; older planning information is not a current timetable.","Current fare and payment unknown.","Two operator records are alternatives, not an assumed vehicle-to-vehicle connection.","Public operator route advertised; actual boarding eligibility and accessibility must be confirmed."),
        ("scenario_rural_valley","Los Algodones / Ciudad Morelos → Mexicali valley",["mg_route_rutas_suburbanas26_4"],"Official route geometry and named corridor exist; no invented evenly spaced boarding stops.","Source geometry orientation does not establish a boarding direction or reverse stopping pattern.","GIS says 5:00–9:00, with no day/direction/effective date; potentially erroneous, not silently changed to21:00. Departures and running time unknown.","Fare unknown; no zero placeholder.","Connections to Andrade port require separately verified pedestrian access and boarding; no guessed walk drawn.","Source marks operation and public category; independent operation and access not observed."),
        ("scenario_eligibility_school","Eligible student → UABC Mexicali on COMUNDER",["core_comunder_3"],"Published timed points and route geometry are available; exact source boarding landmarks appear in the pattern popup and stop tables.","Read the separate matutino/vespertino source patterns; do not reverse one line to invent a return.","Source clocks are published, but exact school-term dates, weekday operation and holidays remain unverified. Source time conflicts elsewhere are flagged.","MXN0 for selected enrolled beneficiaries, supported by official enrollment publication; credential required.","No guaranteed university transfer or minimum connection time established.",routes["core_comunder_3"]["eligibility"]+" Vehicle and stop accessibility unknown."),
    ]
    for id,name,routeids,boarding,direction,timing,cost,transfers,access in records:
        for rid in routeids:
            if rid not in routes:raise KeyError(rid)
        sources=list(dict.fromkeys(s for rid in routeids for s in routes[rid].get("source_ids",[])))
        report["scenarios"]=[s for s in report["scenarios"] if s["id"]!=id]
        report["scenarios"].append(dict(id=id,name=name,cutoff=data["metadata"]["cutoff"],test_service_date="2026-11-03",status="partial",end_to_end_trip_ready=False,route_ids=routeids,stop_ids=[],crossing_ids=[],boarding=boarding,direction=direction,timing=timing,cost=cost,transfers=transfers,eligibility_and_access=access,unknowns=["Current operation and exact service-date applicability","Complete directional boarding and passenger fields","Operational reliability and actual accessibility"],source_ids=sources,examples=[],finding="Published facts are usable as research leads; essential unknowns prevent a complete travel-ready itinerary."))
    # Review-specific replacements supersede stale initial prose by stable ID.
    refreshed=checkpoint("expansion_south/expanded_scenarios.json")
    if refreshed.exists():
        revision=json.loads(refreshed.read_text())
        merge_scenarios(report,revision["scenarios"])
        report["metadata"]["expanded_scenario_audit"]=revision["metadata"]
    prior_ids={row["id"] for row in report["scenarios"]}
    southern=checkpoint("continuation_south/PASSENGER_SCENARIOS.json")
    if not southern.exists():raise FileNotFoundError("Missing southern scenario checkpoint: "+str(southern))
    baseline=json.loads(southern.read_text())
    continuation=continuation_scenarios(data,baseline)
    merge_scenarios(report,continuation)
    if not prior_ids.issubset({row["id"] for row in report["scenarios"]}):raise ValueError("Continuation removed an existing scenario ID")
    report["metadata"]["continuation_scenario_audit"]=dict(cutoff=data["metadata"]["cutoff"],southern_baseline_checked_at=baseline.get("checked_at"),southern_baseline_count=len(baseline["scenarios"]),additional_source_question_cases=len(continuation)-len(baseline["scenarios"]),preserved_prior_scenario_count=len(prior_ids),method="Five southern source-question rows plus bus/taxi identity, ordinary ABC La Línea, whole Los Amarillos circuits and one institutional COLEF endpoint template. No inferred walks, speeds, current admission or actual school-term dates.")
    # Check the merged report as well as each expansion: old border examples
    # must still point to a real trip and an operating date after reassembly.
    tables={key:{row["id"]:row for row in data[table]} for key,table in [
        ("route_ids","routes"),("pattern_ids","route_patterns"),
        ("stop_ids","stops"),("source_ids","sources"),
        ("crossing_ids","crossings"),("schedule_ids","departures_or_frequency_bands"),
        ("fare_ids","fares"),("calendar_ids","service_calendars"),
        ("stop_time_ids","stop_times")]}
    errors=[]
    schedules=tables["schedule_ids"]
    if len(report["scenarios"])!=len({row["id"] for row in report["scenarios"]}):errors.append("Duplicate scenario IDs")
    source_calendar_checks=[]
    for row in report["scenarios"]:
        for key,table in tables.items():
            for identifier in row.get(key,[]):
                if identifier not in table:errors.append(row["id"]+": unknown "+key+" "+identifier)
        if row.get("end_to_end_trip_ready"):errors.append(row["id"]+": unsupported complete-itinerary claim")
        for example in row.get("examples",[]):
            sid=example.get("schedule_id")
            if sid not in schedules:
                errors.append(row["id"]+": unknown example schedule "+str(sid));continue
            schedule=schedules[sid]
            for key in ["route_id","pattern_id","calendar_id"]:
                if example.get(key) and example[key]!=schedule.get(key):errors.append(row["id"]+": example "+key+" disagrees with schedule")
            example_date=example.get("service_date",example.get("date"))
            if schedule.get("service_date") and example_date!=schedule["service_date"]:errors.append(row["id"]+": example dated offer disagrees with source date")
            if schedule.get("operating_dates_in_research_window") and example_date not in schedule["operating_dates_in_research_window"]:errors.append(row["id"]+": example date outside published trip calendar")
            if example.get("example_type")=="published_weekday_template_not_confirmed_operating_date":
                if example_date is not None:errors.append(row["id"]+": unverified template assigned an operating date")
                for key in ["departure_time","arrival_time","duration_minutes"]:
                    if example.get(key)!=schedule.get(key):errors.append(row["id"]+": template "+key+" differs from endpoint schedule")
        for check in row.get("calendar_checks",[]):
            cal=tables["calendar_ids"].get(check["calendar_id"])
            schedule=schedules.get(check["schedule_id"])
            if not cal or not schedule:
                errors.append(row["id"]+": unknown calendar-check reference");continue
            weekday=check["source_weekday"];other=check["opposite_weekday"]
            if schedule.get("calendar_id")!=cal["id"]:errors.append(row["id"]+": calendar check does not match schedule")
            if cal.get(weekday) is not True or cal.get(other) is not False:errors.append(row["id"]+": Friday/Sunday source calendars are not distinct")
            if date.fromisoformat(check["check_date"]).strftime("%A").lower()!=weekday:errors.append(row["id"]+": calendar check date has wrong weekday")
            if check["term_start"]!=cal.get("start_date") or check["term_end"]!=cal.get("end_date"):errors.append(row["id"]+": calendar bounds differ from source")
            if check.get("service_on_check_date_confirmed") is not False:errors.append(row["id"]+": weekday check became an unsupported operating-date claim")
            source_calendar_checks.append(dict(scenario_id=row["id"],calendar_id=cal["id"],weekday=weekday,opposite_weekday_excluded=True,term_start=cal.get("start_date"),term_end=cal.get("end_date"),service_on_check_date_confirmed=False,status="source_weekday_distinction_only"))
    report["metadata"]["reference_validation_errors"]=errors
    if errors:raise ValueError("Passenger scenario audit failed: "+"; ".join(errors))
    report["metadata"].setdefault("initial_cutoff",report["metadata"].get("cutoff"))
    report["metadata"].update(cutoff=data["metadata"]["cutoff"],scenario_count=len(report["scenarios"]),canonical_sha256=hashlib.sha256((ROOT/"data/canonical.json").read_bytes()).hexdigest(),source_calendar_checks=source_calendar_checks,local_scenario_method="Four initial local checks, expanded source-specific replacements and nine continuation checks read actual canonical IDs. Older scenario IDs remain; source-fact corrections supersede stale eligibility prose. No itinerary router, field observation, generic speed assumption or inferred walking path.")
    out=ROOT/"output/audits";out.mkdir(parents=True,exist_ok=True)
    (out/"PASSENGER_SCENARIOS.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    rows=report["scenarios"];keys=list(dict.fromkeys(k for row in rows for k in row))
    with (out/"PASSENGER_SCENARIOS.csv").open("w",encoding="utf-8",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=keys);writer.writeheader()
        for row in rows:writer.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in row.items()})
    cutoff=date.fromisoformat(data["metadata"]["cutoff"])
    label=f"{cutoff:%B} {cutoff.day}, {cutoff.year}"
    text=["# Passenger scenario audit\n\nResearch updated "+label+"; original scenario baseline "+str(report["metadata"]["initial_cutoff"])+". These are source-question checks, not promised itineraries. Every end-to-end scenario retains essential gaps. All identifiers refer to the delivered canonical dataset.\n"]
    for row in rows:
        text.append("## "+row["name"]+"\n\n"+"\n\n".join("**"+label+":** "+row[field] for label,field in [("Boarding","boarding"),("Direction","direction"),("Timing","timing"),("Cost","cost"),("Transfers","transfers"),("Eligibility/access","eligibility_and_access")])+"\n\nRoute IDs: `"+"`, `".join(row["route_ids"])+"`. Source IDs: `"+"`, `".join(row["source_ids"])+"`.\n\nStatus: **"+str(row.get("status","unresolved"))+"**. "+row["finding"]+"\n")
    (out/"PASSENGER_SCENARIOS.md").write_text("\n".join(text),encoding="utf-8")
    print(json.dumps(report["metadata"],indent=2))


if __name__=="__main__":main()
