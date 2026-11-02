#!/usr/bin/env python3
"""Extract the core research checkpoint into evidence-bearing structured facts.

Run after public-source acquisition. This does not query new service dates.
Source geometry is retained, without invented return shapes or boarding points.
"""
import csv
import hashlib
import json
import re
from collections import defaultdict
from datetime import datetime
from pathlib import Path

from pyproj import Transformer
from shapely.geometry import Point, shape
from shapely.ops import transform

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "research/core"
DAY = "2026-11-01"
B = {k:[] for k in ["sources","operators","routes","patterns","stops","pattern_stops",
    "service_calendars","calendar_exceptions","schedules","stop_times","fares",
    "travel_times","gaps","coverage","field_evidence","crossings","exclusions"]}


def source(id, url, title, file=None, **kw):
    row = dict(id=id,url=url,title=title,retrieved_at=DAY,publication_date=None,
               status="opened_and_read",rights="Source-specific rights retained; no blanket redistribution license asserted.", **kw)
    if file and Path(file).exists():row["sha256"]=hashlib.sha256(Path(file).read_bytes()).hexdigest()
    B["sources"].append(row)
    return id


def gap(id, entity, description, action, sources, **kw):
    B["gaps"].append(dict(id=id,entity_id=entity,description=description,required_action=action,
                         source_ids=sources,status="unresolved",**kw))


def clock(text):
    """Keep source wording; do not silently correct invalid clocks."""
    if not text:return None
    clean=str(text).lower().replace("\u00a0"," ").replace(".","")
    if "apm" in clean or "pam" in clean:return None
    m=re.search(r"(?<!\d)(\d{1,2}):(\d{2})\s*([ap])?",clean)
    if not m:return None
    h,minute=int(m[1]),int(m[2])
    if minute>59 or h>23:return None
    if m[3]:h=h%12+(12 if m[3]=="p" else 0)
    return f"{h:02}:{minute:02}:00"


def comunder():
    sid=source("core_comunder_json","https://transportecomunderbc.com.mx/rutas.json?v6",
        "COMUNDER operator-published route shapes and timed points",WORK/"comunder_data.json",
        notes="Public map requests this JSON through view/js/routes.php?v1. Raw source archived locally only. Source municipal IDs are proprietary categories, not INEGI codes.")
    source("core_comunder_page","https://transportecomunderbc.com.mx/view/routes/","COMUNDER public route map",WORK/"comunder.html")
    source("core_comunder_rules","https://retys.bajacalifornia.gob.mx/Portal/TyS/536","COMUNDER enrollment and free student service",
        notes="Page displays updated20September2024. Enrollment, selection and electronic credential required; six-month benefit. Office hours are not route hours.")
    announcement=source("core_comunder_sept26","https://bajacalifornia.gob.mx/juventudbc/Prensa/NoticiaCompleta/27625",
        "September2026 San Quintín six-route announcement",WORK/"cache/comunder_announcement")
    B["sources"][-1]["publication_date"]="2026-09-15"
    B["operators"].append(dict(id="core_op_comunder",name="Juventud BC — COMUNDER / Sistema Integral del Transporte Escolar",agency_timezone="America/Tijuana",source_ids=[sid,"core_comunder_rules"]))
    B["service_calendars"].append(dict(id="core_comunder_school",name="School term — exact service dates and weekday calendar unconfirmed",start_date=None,end_date=None,
        monday=None,tuesday=None,wednesday=None,thursday=None,friday=None,saturday=None,sunday=None,timezone="America/Tijuana",source_ids=[sid],notes="Matutino, vespertino and nocturno are separate source patterns. Do not assume every dated school day operates."))
    municipalities={1:"Mexicali",2:"Tijuana",3:"Tecate",4:"San Quintín",5:"San Felipe",6:"Playas de Rosarito",7:"Ensenada",8:"Mexicali"}
    records=json.loads((WORK/"comunder_data.json").read_text())
    stops={}
    for r in records:
        if "id" not in r or "idMunicipio" not in r:
            B["exclusions"].append(dict(id="core_comunder_malformed",reason="Unidentified RUTA101 object has neither ID nor municipality and blank timepoint; not counted as another route. Source coordinate array is preserved in local cache.",source_ids=[sid]))
            continue
        rid=f"core_comunder_{r['id']}";municipality=municipalities[int(r["idMunicipio"])]
        route=dict(id=rid,name=r["name"],source_route_id=str(r["id"]),operator_id="core_op_comunder",mode="student_bus",municipalities=[municipality],
            source_municipality_category=r["idMunicipio"],source_ids=[sid,"core_comunder_rules"],service_status="operator_published_service",eligibility="Selected enrolled students; registration and electronic credential required. COMUNDER Violeta eligibility must be confirmed separately.",
            geometry_class="source_vector",notes="Operator-authored shape; retrieval does not establish that a vehicle ran. School-term applicability and holidays unresolved.",wheelchair_accessibility="unknown")
        if int(r["idMunicipio"])==8:route["mode"]="student_violeta"
        if municipality=="San Quintín":route["source_ids"].append(announcement)
        if r["id"]==27:
            route["municipalities"]=["San Felipe","Mexicali"]
        if r["id"] in [24,29,38,39,40]:route["municipalities"]=["Tecate","Tijuana"]
        if r["id"]==28:route["municipalities"]=["Playas de Rosarito","Tijuana"]
        B["routes"].append(route)
        B["fares"].append(dict(id=rid+"_free",route_id=rid,amount=0,currency="MXN",category="eligible enrolled student",evidence_type="published_fare",source_ids=["core_comunder_rules",announcement],payment_methods="credential",notes="Zero is an evidenced free benefit, never a placeholder for unknown."))
        for suffix,label,coordkey in [("Mat","matutino","coordenatesMat"),("Ves","vespertino","coordenadasVes"),("Noc","nocturno","coordenatesNoc")]:
            points=r.get("waypoints"+suffix,[]);coords=r.get(coordkey,[])
            if not points and not coords:continue
            pid=rid+"_"+label
            geom={"type":"LineString","coordinates":[[float(p["lon"]),float(p["lat"])] for p in coords if p.get("lon") not in [None,""] and p.get("lat") not in [None,""]]}
            if len(geom["coordinates"])<2:geom=None
            pattern=dict(id=pid,route_id=rid,direction=label,geometry=geom,geometry_class="source_vector" if geom else "unknown",source_ids=[sid],calendar_id="core_comunder_school",stop_ids=[],notes="Source pattern orientation retained. Time-of-day label is not an inferred return direction.")
            for seq,p in enumerate(points,1):
                try:lon,lat=float(p["lon"]),float(p["lat"])
                except (ValueError,TypeError,KeyError):lon=lat=None
                name=p.get("name","").strip()
                key=hashlib.sha256(json.dumps([name,lon,lat],ensure_ascii=False).encode()).hexdigest()[:15]
                stopid="core_comunder_stop_"+key
                if stopid not in stops:stops[stopid]=dict(id=stopid,name=name,lon=lon,lat=lat,location_precision="operator_published_point" if lon is not None else "unlocated",source_ids=[sid],timezone="America/Tijuana",stop_type="published_boarding_timepoint",wheelchair_accessibility="unknown",notes="Coordinates supplied by operator; street side/platform not independently surveyed.")
                pattern["stop_ids"].append(stopid)
                B["pattern_stops"].append(dict(id=pid+f"_s{seq}",pattern_id=pid,stop_id=stopid,sequence=seq,is_timepoint=bool(p.get("schedule")),boarding_instructions=name,source_ids=[sid]))
                B["stop_times"].append(dict(id=pid+f"_t{seq}",pattern_id=pid,stop_id=stopid,stop_sequence=seq,time_original=p.get("schedule"),departure_time=clock(p.get("schedule")),evidence_type="published_timetable",calendar_id="core_comunder_school",source_ids=[sid]))
            B["patterns"].append(pattern)
            B["schedules"].append(dict(id=pid+"_schedule",route_id=rid,pattern_id=pid,calendar_id="core_comunder_school",evidence_type="published_timetable",departure_time=clock(points[0].get("schedule")) if points else None,
                arrival_time=clock(points[-1].get("schedule")) if points else None,first_departure=None,last_departure=None,timezone="America/Tijuana",source_ids=[sid],notes="One published timed pattern, not a recurrence guarantee. Full timepoints in stop_times.csv; first/last field deliberately unknown."))
        B["field_evidence"].append(dict(id=rid+"_evidence",entity_type="route",entity_id=rid,fields=["name","geometry","stops","timepoints"],source_ids=[sid],locator=f"JSON object id={r['id']}",evidence_type="operator_publication",interpretation="Facts extracted from publicly displayed operator map. Service dates remain unknown."))
    B["stops"].extend(stops.values())
    gap("core_comunder_calendar","core_op_comunder","44 identified source route records match September15 published total; route404/405 afternoon/night service is announced but JSON exposes only morning shapes/timepoints.","Obtain2026-2 school calendars,404/405 evening trips, capacities, Violeta eligibility and independent operational confirmation.",[sid,announcement])
    gap("core_comunder_morelos_coordinate","core_comunder_1","Morning CD.MORELOS COBACH timepoint is at32.407150,-115.194924; afternoon same-institution name is near32.631832,-114.864413. Source geography is internally inconsistent.","Confirm boarding coordinate with program. Retain original; quarantine suspect morning pattern, do not move the stop to a guessed position.",[sid],kind="coordinate_conflict")
    for p in B["patterns"]:
        if p["id"]=="core_comunder_1_matutino":p["quality_flag"]="source_coordinate_conflict";p["notes"]+=" CD.Morelos named timepoint conflicts with return source; see gap."
        times=[t for t in B["stop_times"] if t["pattern_id"]==p["id"]]
        first_clock=next((t.get("departure_time") for t in times if t.get("departure_time")),None)
        if p["direction"]=="matutino" and first_clock and int(first_clock[:2])>=12:
            gap(p["id"]+"_period_label",p["route_id"],f"Source labels the pattern matutino but its first published clock is {first_clock}. The label and clock have not been reconciled.","Confirm the intended school shift and direction with the program; retain both source values.",[sid],kind="schedule_conflict")
            p["quality_flag"]="source_period_label_conflict"
        previous=None
        for t in times:
            current=t.get("departure_time")
            if not current and t.get("time_original"):
                gap(t["id"]+"_clock",p["route_id"],"Invalid or ambiguous source clock: "+str(t["time_original"]),"Confirm original timepoint with program; normalized time withheld.",[sid],kind="schedule_conflict")
            if current and previous and current<previous:
                gap(t["id"]+"_regression",p["route_id"],f"Source timepoint decreases from {previous} to {current} in pattern {p['id']}; not treated as a next-day trip.","Obtain corrected directional timepoints. Preserve source wording and do not calculate intermediate durations.",[sid],kind="schedule_conflict")
                p["quality_flag"]="source_timepoint_conflict"
            if current:previous=current


def airports():
    source("core_ourairports","https://ourairports.com/data/","OurAirports public-domain airport reference points",WORK/"cache/ourairports",notes="Airport reference points are not boarding gates or terminal entrances. Source scheduled_service flag is not used as proof of flight existence.")
    B["sources"][-1]["rights"]="OurAirports declares data public domain; attribution retained."
    source("core_inegi_geo","https://gaia.inegi.org.mx/wscatgeo/v2/geo/mgem/02","INEGI Marco Geoestadístico December2025 — seven municipality boundaries",WORK/"inegi_geo.json",notes="Geo-statistical reference; not definitive legal boundaries. Source EPSG:6365 transformed to EPSG:4326 using PROJ.")
    B["sources"][-1]["rights"]="INEGI Términos de Libre Uso, https://www.inegi.org.mx/inegi/terminos.html; retain attribution and transformation notice."
    source("core_inegi_catalog","https://gaia.inegi.org.mx/wscatgeo/v2/mgem/02","INEGI public catalog of seven Baja California municipalities",WORK/"inegi_mgem.json",notes="Only geographic keys and names used; suspect cabecera metadata and legacy2020 population fields not propagated.")
    source("core_fc_tij","https://www.flightconnections.com/flights-from-tijuana-tij","Independent nonstop destination/airline inventory — Tijuana, updated2026-10-16",notes="Underlying full page opened in web research; direct requests returned403/202. Fact inventory only; proprietary map/schedule database not copied. Published inventory is not a completed28-day booking check.")
    source("core_fc_mxl","https://www.flightconnections.com/flights-from-mexicali-mxl","Independent nonstop destination/airline inventory — Mexicali, updated2026-10-16",notes="Underlying page read,9 domestic airports; round-trip booking coverage not established.")
    source("core_volaris","https://www.volaris.com/es-mx/vuelos-desde-tijuana","Volaris current marketed Tijuana offers",notes="Opened full public landing page. Marketing offers alone do not establish direct or daily flights; no advertised low fare imported as a valid trip quotation.")
    source("core_volaris_mxl","https://www.volaris.com/es-mx/vuelos-desde-mexicali","Volaris current marketed Mexicali offers",notes="Landing page opened; direct requests406. No seat-hold/purchase action.")
    source("core_viva","https://www.vivaaerobus.com/es-mx/vuelos-desde-tijuana","Viva marketed Tijuana offers and newly promoted routes",notes="Full page opened. Hermosillo marketing offer forFebruary2027 is a lead, not proof ofNovember2026 direct operation.")
    source("core_gap_airlines","https://www.aeropuertosgap.com.mx/es/tijuana/aerolineas.html","GAP Tijuana airline directory",notes="Directory contains older Calafia entry; business hours not flight timetables.")
    source("core_gap_beijing","https://www.aeropuertosgap.com.mx/es/comunicados-generales/4728-reinicia-operaciones-vuelo-tijuana-beijing.html","GAP historic Hainan reinstatement notice",notes="Older operational notice; two-weekly timetable not treated as current2026 schedule.")
    airline_names={"Y4":"Volaris","VB":"Viva","AM":"Aeroméxico","HU":"Hainan Airlines","CZ":"China Southern Airlines","XN":"Mexicana de Aviación"}
    for code,name in airline_names.items():B["operators"].append(dict(id="core_airline_"+code,name=name,agency_timezone="America/Tijuana",source_ids=["core_fc_tij","core_fc_mxl"]))
    destinations={
        ("TIJ","Y4"):"ACA AGU CUN CUU CJS CEN CLQ CUL DGO GDL HMO ZIH LAP BJX LTO LMM MZT MID MEX TLC NLU MTY MLM OAX PBC PXM PVR QRO SJD SLP TAP TPQ TRC TGZ UPN VER ZCL".split(),
        ("TIJ","VB"):"CUN CUL GDL LAP BJX MZT MEX NLU MTY MLM OAX PBC PVR QRO SJD VER".split(),
        ("TIJ","AM"):["MEX"], ("TIJ","HU"):["MEX","PEK"], ("TIJ","CZ"):["SZX"], ("TIJ","XN"):["NLU"],
        ("MXL","Y4"):"CUL GDL HMO BJX LMM MEX PVR SJD".split(), ("MXL","AM"):["MEX"], ("MXL","VB"):["MTY"]}
    rows=list(csv.DictReader((WORK/"cache/ourairports").open()))
    airportmap={r["iata_code"]:r for r in rows if r["iata_code"] and r["type"]!="closed"}
    for code,icao in [("ENS","MMES"),("ICD","MMCD"),("GRN","MMGR"),("SFH","MMSF")]:
        airportmap[code]=next(r for r in rows if r["ident"]==icao or r["gps_code"]==icao)
    wanted=set(["TIJ","MXL","ENS","ICD","GRN","SFH"]+[c for dests in destinations.values() for c in dests])
    selfmap={}
    zone_regions={"MX-BCN":"America/Tijuana","MX-BCS":"America/Mazatlan","MX-SON":"America/Hermosillo","MX-SIN":"America/Mazatlan","MX-ROO":"America/Cancun","MX-CHH":"America/Chihuahua"}
    for code in sorted(wanted):
        a=airportmap[code];zone="Asia/Shanghai" if a["iso_country"]=="CN" else zone_regions.get(a["iso_region"],"America/Mexico_City")
        if code=="CJS":zone="America/Ciudad_Juarez"
        stop=dict(id="core_airport_"+code,name=a["name"],source_airport_code=code,iata_code=a["iata_code"] or None,icao_code=a["gps_code"] or a["ident"],lon=float(a["longitude_deg"]),lat=float(a["latitude_deg"]),location_precision="airport_reference_point",stop_type="airport_reference_not_boarding_gate",timezone=zone,iso_region=a["iso_region"],source_ids=["core_ourairports"],wheelchair_accessibility="unknown",notes="Airport reference point only. Check operator terminal/check-in location.")
        if code in ["ENS","ICD","GRN"]:stop["notes"]+=" ENS/ICD/GRN are ASG internal booking codes; do not substitute them for IATA codes."
        if code=="GRN":stop["notes"]+=" Physically inSanQuintín,BajaCalifornia north ofparallel28; servesGuerreroNegro town inBCS. Airport clock convention needsoperatorconfirmation."
        B["stops"].append(stop);selfmap[code]=stop
    for (origin,airline),dests in destinations.items():
        sourceid="core_fc_"+origin.lower();src=[sourceid]+(["core_volaris" if origin=="TIJ" else "core_volaris_mxl"] if airline=="Y4" else ["core_viva"] if airline=="VB" else ["core_gap_airlines"] if origin=="TIJ" else [])
        for dest in dests:
            rid=f"core_air_{origin}_{dest}_{airline}"
            a,b=selfmap[origin],selfmap[dest]
            seasonal=(airline=="Y4" and dest in ["MID","PXM"]) or(airline=="VB" and dest in ["CUN","LAP","QRO","VER"])
            route=dict(id=rid,name=f"{origin} – {dest} | {airline_names[airline]}",operator_id="core_airline_"+airline,mode="scheduled_air",origin=origin,destination=dest,municipalities=["Tijuana" if origin=="TIJ" else "Mexicali"],jurisdictions=["Baja California, MX",b["iso_region"]],external_jurisdictions=[b["iso_region"]],geometry_class="schematic_connection",service_status="catalog_nonstop_operation_unverified",source_ids=src,eligibility="Publicly bookable airline passenger; documents/check-in conditions per operator",notes="Nonstop destination fact reported by independent catalog; airline origin page is corroborating marketing only. Actual dates, inbound direction, seat availability and same-aircraft conditions not fullyverified.",seasonality="catalog reports seasonal; exact dated calendarunknown" if seasonal else "catalog reports yearround; exact dated calendarunknown",wheelchair_accessibility="unknown")
            if airline in ["CZ","HU"]:route["notes"]+=" Chinese through-flight boarding/traffic rights and return stop sequence require airline confirmation; never assume local Mexico cabotage rights."
            B["routes"].append(route)
            B["patterns"].append(dict(id=rid+"_out",route_id=rid,direction=f"{origin} → {dest} (catalog)",geometry={"type":"LineString","coordinates":[[a["lon"],a["lat"]],[b["lon"],b["lat"]]]},geometry_class="schematic_connection",source_ids=src,stop_ids=[a["id"],b["id"]],notes="Airport-to-airport connection diagram, not a flight track. No timetable or daily frequency inferred."))
            B["patterns"].append(dict(id=rid+"_return_unresolved",route_id=rid,direction=f"{dest} → {origin} (unverified)",geometry=None,geometry_class="unknown",source_ids=[sourceid],stop_ids=[],notes="Return direction must be independently checked; no reverse geometry/timetable invented."))
            gap(rid+"_booking_gap",rid,"28-day representative weekday/weekend, second-week and return booking results unavailable; current airline traffic rights/through conditions notestablished.","Query operator forNov2/7/8/9/14/15 and seasonal horizon; confirm directness, terminals, departure/arrival clocks, farequote and seat availability.",src)
    gap("core_air_nonexistent_tij_san","air_inventory","Some aggregators advertiseTIJ–TJX virtualairport/CBX as a flight. No airservice inferred.","TreatCBXbridge/ground product separately; do not drawTIJ–SanDiego flight without actualoperating evidence.",["core_gap_airlines"],kind="exclusion_reason")
    gap("core_air_other_airfields","air_inventory","SanFelipe and other state aerodromes: publiclybookable scheduled-seat roster notestablished. Charter availability does not imply fixedschedule.","Obtaincurrent SICT/airport/operator scheduled,seat-airtaxi and whole-aircraft charter roster.",["core_ourairports"])
    return selfmap


def asg(airportmap):
    sid=source("core_asg_queries","https://www.asg.com.mx/api/api.php","ASG public dated flight search —168queries, sixODdirections,Nov1–28",WORK/"asg_booking_queries.json",notes="Read-only search-session parameters and BuscarVuelosSemanaSession. No passenger names, holds, selection or purchases. Each exact query preserved in booking_queries table; empty results and price0 are not non-operation. Raw JSON private research cache only.")
    source("core_asg_home","https://www.asg.com.mx/","ASG booking city selector",WORK/"asg.html",notes="Destination menu alone not used as proof of flights.")
    B["operators"].append(dict(id="core_op_asg",name="Aéreo Servicio Guerrero",agency_timezone="America/Tijuana",source_ids=[sid,"core_asg_home"]))
    rid="core_asg_ensenada_cedros_guerrero"
    B["routes"].append(dict(id=rid,name="Ensenada – Isla de Cedros – Guerrero Negro | ASG",operator_id="core_op_asg",mode="regional_air",municipalities=["Ensenada","San Quintín"],origin="Ensenada / El Ciprés",destination="Guerrero Negro airport",source_ids=[sid],geometry_class="schematic_connection",service_status="dated_booking_listing",eligibility="Public individual airline seat; reserve/checkin withoperator",notes="One service family with linkedjourneys. Soldthrough ENS–GRN and segmentoffers share flightIDs; notcounted as separateflights. Some source flightlabels includeTIJ prefix; Tijuana boarding isunverified. GuerreroNegro airport is physicallyBC; onwardgroundtransfer intoBCS notestablished.",wheelchair_accessibility="unknown"))
    patterns={};queries=[];uniquejourneys=set()
    records=json.loads((WORK/"asg_booking_queries.json").read_text())
    for q in records:
        flights=q.get("response",{}).get("data",{}).get("ida",{}).get("vuelos",[])
        queries.append(dict(id=f"asgq_{q['origin']}_{q['destination']}_{q['query_date']}",operator_id="core_op_asg",origin=q["origin"],destination=q["destination"],query_date=q["query_date"],retrieved_at=q["retrieved_at"],http_status=q.get("http_status"),result="request_failed" if q.get("error") else "flight_listed_available" if any(f.get("espacios",0)>0 for f in flights) else "flight_listed_no_online_seats" if flights else "unavailable_online_not_proof_nonoperation",listed_flight_offers=len(flights),source_id=sid,sha256=q.get("sha256"),notes=q.get("error")))
        for f in flights:
            codes=f["ruta_vuelo"].replace(" ","").split("-")
            pid=rid+"_"+"_".join(codes)
            if pid not in patterns:
                patterns[pid]=dict(id=pid,route_id=rid,direction=" → ".join(codes),geometry={"type":"LineString","coordinates":[[airportmap[c]["lon"],airportmap[c]["lat"]] for c in codes]},geometry_class="schematic_connection",stop_ids=[airportmap[c]["id"] for c in codes],source_ids=[sid],notes="Connection diagram via published airport sequence. No navigatedflightpath. MarketedODpatterns can share the sameaircraftjourney.")
            journey="asg_flight_"+str(f["id"])+"_"+f["fecha"]
            uniquejourneys.add(journey)
            cal="core_asg_date_"+f["fecha"]
            if not any(x["id"]==cal for x in B["service_calendars"]):B["service_calendars"].append(dict(id=cal,name="ASG exact listed date "+f["fecha"],start_date=f["fecha"],end_date=f["fecha"],calendar_type="single_date",source_ids=[sid]))
            oid=f"{journey}_{q['origin']}_{q['destination']}"
            duration=None
            if set(codes).issubset({"ENS","ICD"}):
                dep=datetime.fromisoformat(f["fecha"]+"T"+f["h_salida"]);arr=datetime.fromisoformat(f["fecha"]+"T"+f["h_llegada"])
                duration=(arr-dep).total_seconds()/60
            B["schedules"].append(dict(id=oid,route_id=rid,pattern_id=pid,journey_id=journey,source_flight_number=f["nombre"],calendar_id=cal,service_date=f["fecha"],departure_time=f["h_salida"],arrival_time=f["h_llegada"],duration_minutes=duration,origin_stop_id=airportmap[q["origin"]]["id"],destination_stop_id=airportmap[q["destination"]]["id"],evidence_type="published_timetable",booking_status="available" if f.get("espacios",0)>0 else "no_online_seats",seats_at_retrieval=f.get("espacios"),timezone="America/Tijuana" if duration is not None else None,source_ids=[sid],query_id=queries[-1]["id"],full_source_route_label=f["ruta"],notes="Flight listing atquerytime, not operationalobservation. Zero seats means noonlineinventory. GuerreroNegro schedule timezone convention unverified; elapsedtime withheld."))
            quote=round(float(f["precioimpuestos"]),2)
            B["fares"].append(dict(id=oid+"_fare",route_id=rid,pattern_id=pid,journey_id=journey,service_date=f["fecha"],amount=quote if quote>0 else None,currency="MXN",category="adult one-way quoted inclusive of displayed taxes",evidence_type="booking_quote",source_ids=[sid],query_id=queries[-1]["id"],booking_status="available" if f.get("espacios",0)>0 else "no_online_seats",notes="Snapshot; not a guaranteed price or purchasable when zero seats. A zero source quote is unknown, not free. Baggage/check-in/cancellation conditions separate."))
    B["patterns"].extend(patterns.values());B["booking_queries"]=queries
    gap("core_asg_timezone",rid,"GRNairport isphysicallyBC, but source08:30GRN→08:00ICD wouldrequire different localclock conventions. Operatordoesnot stateclock basis inAPI.","Obtain writtenairport/airline clockbasis. Do not infernegative or nextday elapsedtime, or assertBCS timezone from destinationname.",[sid,"core_inegi_geo","core_ourairports"],kind="timezone_conflict")
    gap("core_asg_tij_prefix",rid,"Some dated flightlabels areTIJ–ENS–ICD–GRN, while currentoriginselector doesnot offerTIJ. It isunknownwhetherTIJ supports publicboarding, positioning or stale operationalnaming.","Verify full advertisedroute and publicboarding withoperator; preserveTIJ label but do not draw activeTIJ leg.",[sid,"core_asg_home"])


def supplemental():
    sid=source("core_violeta_pdf","https://www.bajacalifornia.gob.mx/Documentos/imos/Ruta%20Transporte%20Violeta.pdf","IMOS Transporte Violeta municipality maps, windows and frequencies",WORK/"cache/violeta",notes="Nine-page undated official PDF;7routeprofiles. Undated publication is not current operation confirmation. Source circuit lengths are not one-way travel times.")
    B["operators"].append(dict(id="core_op_violeta",name="IMOS — Transporte Violeta",agency_timezone="America/Tijuana",source_ids=[sid]))
    profiles=[("tijuana1","Tijuana","Tijuana1", "05:30:00","20:00:00",10,10,"Clínica7IMSS;Clínica27IMSS;HospitalGeneral;ISSSTECALIClínicaPalmas;MinisterioPúblicoUnidadCentro;HospitaldelaMujeryelNiño;FiscalíaGeneralRepública",3),
      ("tijuana2","Tijuana","Tijuana2","05:30:00","20:00:00",15,20,"CentroComunitarioLaMesa;CentroComunitarioPraderasdelaMesa;CruzRoja;IMSS;SecretaríadeSalud;CerroColorado;InsurgentesSITT",4),
      ("rosarito","Playas de Rosarito","PlayasdeRosarito","06:00:00","21:00:00",15,20,"HospitalGeneral;PalacioMunicipal;FGE;ISSSTECALI;CentroAtenciónVíctimas;CruzRoja;UMF21;UMF17",5),
      ("mexicali1","Mexicali","Mexicali1","05:50:00","20:00:00",30,30,"Clínicas30y31IMSS;PlazaLaCachanilla;MuseoSoldelNiño;HospitalGeneral;CentroGobierno;INMUJER;Clínica20;UABCCentral;Clínica27;UABCCienciasSalud;HospitalMaternoInfantil",6),
      ("mexicali2","Mexicali","Mexicali2","06:00:00","20:00:00",30,30,"CECYTEPortales;CBTIS140;Clínica16;PlazaLaCachanilla;Clínicas30y31;CAEM;CBTIS21",7),
      ("tecate","Tecate","Tecate","05:50:00","20:00:00",20,20,"IMSS;ParqueMiguelHidalgo;PalacioMunicipal;CentroMédicoEspecializado;CruzRoja;IMMUJER;RecaudacióndeRentas;DIF",8),
      ("ensenada","Ensenada","Ensenada","06:00:00","20:00:00",25,25,"CentroGobierno;UABC;ISSSTE;Riviera;ClínicaIMSS32;CentroConciliación;CEDH;UnidadMédicaObrera;ClínicaIMSS8",9)]
    for key,mun,label,start,end,lo,hi,destinations,page in profiles:
        rid="core_violeta_"+key
        names={
            "tijuana1":["Clínica No. 7 IMSS","Clínica No. 27 IMSS","Hospital General","ISSSTECALI Clínica Palmas","Ministerio Público Unidad Centro","Hospital de la Mujer y el Niño","Fiscalía General de la República"],
            "tijuana2":["Centro Comunitario La Mesa","Centro Comunitario Praderas de La Mesa","Cruz Roja","Clínica del IMSS","Secretaría de Salud de BC","Delegación Cerro Colorado","Subdelegación Insurgentes","Estación SITT Insurgentes"],
            "rosarito":["Hospital General de Playas de Rosarito","Palacio Municipal","Fiscalía General del Estado de Baja California","ISSSTECALI","Centro de Atención a Víctimas","Cruz Roja Mexicana en Playas de Rosarito","Unidad de Medicina Familiar Núm. 21 del IMSS","Unidad de Medicina Familiar Núm. 17 del IMSS"],
            "mexicali1":["Clínicas 30 y 31 del IMSS","Plaza La Cachanilla","Museo Sol del Niño","Hospital General","Centro de Gobierno","INMUJER","Clínica 20 del IMSS","UABC Central","Clínica 27 del IMSS","UABC Ciencias de la Salud","Hospital Materno Infantil"],
            "mexicali2":["CECYTE Portales","CBTIS 140","Clínica IMSS #16","Plaza La Cachanilla","Clínicas 30 y 31 del IMSS","Centro de Apoyo Educativo para la Mujer (CAEM)","CBTIS 21"],
            "tecate":["IMSS subdelegación","Parque Miguel Hidalgo","Palacio Municipal","Centro Médico Especializado","Cruz Roja","IMMUJER Tecate","Recaudación de Rentas","DIF Municipal"],
            "ensenada":["Centro de Gobierno","UABC","Clínica ISSSTE Ensenada","Centro Cultural Riviera","Clínica IMSS #32","Centro de Conciliación Laboral","Comisión Estatal de Derechos Humanos","Unidad Médica Col. Obrera","Clínica IMSS #8"]}[key]
        B["routes"].append(dict(id=rid,name="Ruta Violeta "+label,operator_id="core_op_violeta",mode="eligibility_bus",municipalities=[mun],source_ids=[sid],service_status="official_undated_publication",geometry_class="unknown",eligibility="Women and their young children, per source; confirm current age and boarding rules",notes="Major destinations (notorderedstops): "+destinations+". Dated2026operations, weekdaycalendar and direction-specifictimings unconfirmed.",wheelchair_accessibility="unknown"))
        B["patterns"].append(dict(id=rid+"_profile",route_id=rid,direction="undirected PDF profile",geometry=None,geometry_class="unknown",source_ids=[sid],stop_ids=[]))
        B["routes"][-1]["major_destinations"]=names
        for name in names:
            stopid="core_violeta_destination_"+hashlib.sha256((mun+"|"+name).encode()).hexdigest()[:15]
            if not any(s["id"]==stopid for s in B["stops"]):B["stops"].append(dict(id=stopid,name=name,municipalities=[mun],lon=None,lat=None,stop_type="named_destination_not_verified_boarding_stop",location_precision="unlocated",source_ids=[sid],notes="PDF major destination only; no verified boarding entrance, coordinates or stop order. Locator: PDF page "+str(page)))
            B["pattern_stops"].append(dict(id=rid+"_destination_"+stopid,pattern_id=rid+"_profile",stop_id=stopid,stop_sequence=None,is_timepoint=False,boarding_status="not_verified",source_ids=[sid],notes="Named destination association; source list is not a boarding-stop sequence."))
        B["schedules"].append(dict(id=rid+"_frequency",route_id=rid,pattern_id=rid+"_profile",evidence_type="published_frequency",source_ids=[sid],start_time=start,end_time=end,headway_min_minutes=lo,headway_max_minutes=hi,service_days=None,timezone="America/Tijuana",notes="Source servicewindow, not endpoint-specificfirst/lastdeparture. Datedeffectivenessunknown.",locator=f"PDF page {page}"))
        B["fares"].append(dict(id=rid+"_free",route_id=rid,amount=0,currency="MXN",evidence_type="published_fare",category="eligible women/children",source_ids=[sid]))
    source("core_rail_operator","https://wfsites.websitecreatorprotool.com/aba8ef41.com/pasajeros.html","ADMICARGA passenger service status",WORK/"cache/rail_operator",notes="Page says inprocessofreactivation and has2026heading butno dated upcomingdepartures. Tourist92kmroundtrip stated; not ordinarynetworkservice.")
    source("core_rail_retys","https://retys.bajacalifornia.gob.mx/Portal/TyS/1242?temaId=22","Tourist-train ticket procedure",notes="Administrativeprocedure doesnotprove operation.")
    source("core_rail_regulator","https://www.gob.mx/attrapi/articulos/asignaciones","Federal railway assignment/status source",status_override="403",notes="Browserfullpagefetch403; searchindexedmetadata alone notcertified. Unresolved againsttouristannouncements.")
    B["sources"][-1]["status"]="inaccessible_403"
    B["operators"].append(dict(id="core_op_admicarga",name="ADMICARGA",source_ids=["core_rail_operator"]))
    B["routes"].append(dict(id="core_rail_tourist",name="Tren Turístico Tijuana – Tecate (reactivation unresolved)",operator_id="core_op_admicarga",mode="tourist_rail",municipalities=["Tijuana","Tecate"],source_ids=["core_rail_operator","core_rail_retys","core_rail_regulator"],service_status="reactivation_unresolved",geometry_class="unknown",eligibility="Ticketed public excursion if dated trip confirmed",notes="92kmroundtrip described historically. No activepassengerline drawn; no ordinarycommuter service asserted."))
    gap("core_rail_status","core_rail_tourist","Operatorreactivationbanner, administrative ticketprocedure, and dateless2026tourheading do notestablish currentdepartures.","Obtain datedNov2026departurenotice and actualbookingavailability; reconcileregulatorstatus.",["core_rail_operator","core_rail_retys","core_rail_regulator"])
    for category in ["passenger_boat","shared_bike_scooter","disability_senior_transport","whole_aircraft_charter","sightseeing_transfer"]:
        gap("core_mode_"+category,category,"Current state-wide roster and publicly available boarding conditions notestablished. Islandlaunches and privatewhole-vehicle services cannot be assumed tosell publicseats.","Complete municipality-specific inventory; verify publicbooking,individualboarding,dates,prices,and access. Retain unresolved rather than claimserviceabsence.",["core_asg_home","core_gap_airlines"])


def polish_explanations():
    """Keep generated explanations readable without altering literal source facts."""
    for r in B["routes"]:
        if r["id"].startswith("core_comunder_"):
            r["notes"]="Operator-authored route shape and timed boarding points. Retrieval does not establish that a vehicle ran. Exact school-term dates and holidays remain unresolved."
        if r.get("mode")=="scheduled_air":
            r["notes"]="The independent catalog reports a nonstop destination. The airline origin page provides corroborating marketing only. Exact operating dates, inbound direction, seat availability and through-flight conditions have not been fully verified."
            if r["operator_id"] in ["core_airline_CZ","core_airline_HU"]:r["notes"]+=" Confirm boarding and traffic rights with the airline, including any Mexican domestic segment; a technical stop is not public boarding permission."
        if r["id"]=="core_asg_ensenada_cedros_guerrero":
            r["notes"]="One ASG service family with linked dated journeys. Sold-through Ensenada–Guerrero Negro and segment offers share dated flight IDs and are not counted as separate flights. Some source flight names include a TIJ prefix, but public Tijuana boarding is unverified. Guerrero Negro airport is physically in Baja California; onward ground transport into the town in Baja California Sur is unresolved."
        if r["id"].startswith("core_violeta_"):
            r["name"]=r["name"].replace("Tijuana1","Tijuana 1").replace("Tijuana2","Tijuana 2").replace("Mexicali1","Mexicali 1").replace("Mexicali2","Mexicali 2").replace("PlayasdeRosarito","Playas de Rosarito")
            r["notes"]="Undated official route profile. The PDF lists major destinations, not an ordered boarding-stop inventory. Current operating status, weekday calendar and direction-specific departures need confirmation. See the source page and retained frequency profile."
        if r["id"]=="core_rail_tourist":r["notes"]="The operator describes a 92 km tourist round trip and says reactivation is in progress. No dated current departures were established. No active passenger rail line or ordinary commuter service is asserted."
    for p in B["patterns"]:
        if p["id"].startswith("core_asg_"):p["notes"]="Schematic connection via the published airport sequence, not a navigated flight path. Different marketed origin/destination offers can refer to the same dated aircraft journey."
    for s in B["schedules"]:
        if s["id"].startswith("asg_"):s["notes"]="Dated flight listing at query time, not an operating observation. Zero online seats means unavailable online inventory. Guerrero Negro's published clock convention is unresolved, so affected elapsed times are withheld."
    for g in B["gaps"]:
        if g["id"].endswith("_booking_gap"):
            g["description"]="The full 28-day representative weekday/weekend, second-week and return booking checks remain incomplete. Current traffic rights and through-flight conditions have not been established."
            g["required_action"]="Check the operator for November 2, 7, 8, 9, 14 and 15, plus announced seasonal changes. Confirm directness, boarding terminal, both local clocks, seat availability and dated fare."
    for operator in B["operators"]:
        if operator["id"] in ["core_op_violeta","core_op_comunder"]:operator["operator_identity_status"]="public_program_or_authority; actual vehicle contractor unresolved unless separately sourced"


def bajaride():
    """Complete the previously opened public-shuttle lead without inventing a path."""
    from bs4 import BeautifulSoup
    raw=WORK/"cache/bajaride"
    sid=source("core_bajaride","https://bajaride.mx/","Baja Ride shared-seat Ensenada–Tijuana service, boarding points, departures and fares",raw,
        notes="Full public operator page and its factual fare array read. Publication/effective date unknown. A separate private whole-vehicle service is supplementary inventory. Raw page/logo not redistributed.")
    page=BeautifulSoup(raw.read_text(),"html.parser")
    op="core_op_bajaride";rid="core_bajaride_ensenada_tijuana"
    B["operators"].append(dict(id=op,name="Baja Ride",agency_timezone="America/Tijuana",source_ids=[sid],operator_identity_status="public operating brand; legal entity unconfirmed"))
    B["routes"].append(dict(id=rid,name="Baja Ride — Ensenada ↔ Tijuana, colectivo",operator_id=op,mode="regional_bus",municipalities=["Ensenada","Playas de Rosarito","Tijuana"],origin="Ensenada (Plaza AAA and published pickup points)",destination="Tijuana destination by reservation; return timetable explicitly from Aeropuerto TIJ",source_ids=[sid],service_status="operator_publication_currentness_unconfirmed",geometry_class="unknown",eligibility="Public individually bookable shared seat; reserve with operator",boarding_instructions="Reserve a separate seat. Ensenada publishes Plaza AAA, Soriana Gastelum, AutoZone Calle10y20 and OXXO Sauzal pickup points. Airport-side pickup bay and Ensenada return drop-off require confirmation. Home/hotel pickup costs extra and depends on driver availability.",fare_notes="Source table lists MXN350 per person for Aeropuerto TIJ and MXN250 for Rosarito. Other destination fares remain in fares.csv. Night fare requires quotation; source night threshold conflicts between21:00 and22:00. Confirm trip-specific fare and fees.",wheelchair_accessibility="unknown",notes="Advertised daily shared transport with hourly departure lists. Twenty-four priced destinations are alternatives within one advertised corridor, not24 independently established fixed routes. Road geometry, full stopping pattern, current operating dates and travel times unresolved. No vehicle crossing into the US is claimed."))
    points=[("Plaza AAA",31.8592864,-116.6056985),("Soriana Gastelum",31.8687513,-116.6230271),("AutoZone Calle 10 y 20",31.874917,-116.628505),("OXXO Sauzal",31.8955313,-116.6981797)]
    stopids=[]
    for i,(name,lat,lon) in enumerate(points,1):
        stopid=f"core_bajaride_pickup_{i}";stopids.append(stopid)
        B["stops"].append(dict(id=stopid,name="Baja Ride — "+name,lon=lon,lat=lat,location_precision="operator_published_pickup_point",stop_type="published_pickup_point",municipalities=["Ensenada"],timezone="America/Tijuana",source_ids=[sid],notes="Coordinates published by operator in its Google Maps links; exact bay, street side and accessibility not independently surveyed."))
    airport="core_bajaride_airport_boarding_unlocated";dropoff="core_bajaride_ensenada_dropoff_unlocated"
    for stopid,name,municipality in [(airport,"Aeropuerto TIJ — Baja Ride pickup bay unconfirmed","Tijuana"),(dropoff,"Ensenada — Baja Ride return drop-off unconfirmed","Ensenada")]:
        B["stops"].append(dict(id=stopid,name=name,lon=None,lat=None,location_precision="unlocated",stop_type="boarding_or_dropoff_point_unconfirmed",municipalities=[municipality],timezone="America/Tijuana",source_ids=[sid],notes="Do not substitute an airport/city centroid for this unknown boarding/drop-off location."))
    cal="core_bajaride_daily_undated"
    B["service_calendars"].append(dict(id=cal,name="Baja Ride daily as advertised; dates/holiday exceptions unknown",start_date=None,end_date=None,source_ids=[sid],**{d:1 for d in ["monday","tuesday","wednesday","thursday","friday","saturday","sunday"]}))
    for direction,pickups,hours in [("outbound",stopids,list(range(5,23))),("inbound_airport",[airport,dropoff],list(range(8,24))+[0,1])]:
        pid=rid+"_"+direction
        B["patterns"].append(dict(id=pid,route_id=rid,direction="Ensenada → Tijuana, destination by reservation" if direction=="outbound" else "Aeropuerto TIJ → Ensenada",geometry=None,geometry_class="unknown",source_ids=[sid],stop_ids=pickups,notes="Only the published named pickup sequence is retained. Complete destination/return stopping pattern and road trace unknown."))
        for sequence,hour in enumerate(hours,1):
            B["schedules"].append(dict(id=pid+f"_clock_{sequence}",route_id=rid,pattern_id=pid,calendar_id=cal,departure_time=f"{hour:02}:00:00",source_sequence=sequence,evidence_type="published_timetable",timezone="America/Tijuana",source_ids=[sid],notes="Undated public operator departure list. Midnight/01:00 appear after23:00 in the return list; the calendar-day association is unspecified, so no dated overnight journey is manufactured. Reserve and confirm operation."))
        B["schedules"].append(dict(id=pid+"_hourly",route_id=rid,pattern_id=pid,calendar_id=cal,evidence_type="published_frequency",start_time="05:00:00" if direction=="outbound" else "08:00:00",end_time="22:00:00" if direction=="outbound" else "01:00:00",headway_min_minutes=60,headway_max_minutes=60,timezone="America/Tijuana",source_ids=[sid],notes="Hourly service is explicitly advertised. Return end-clock day association remains unspecified. This publication does not confirm a specific operating date or seat."))
    text=raw.read_text();match=re.search(r"var prices=\[(.*?)\];",text,re.S)
    if not match:raise ValueError("Baja Ride published price array missing")
    for i,m in enumerate(re.finditer(r'dest:"((?:[^"\\]|\\.)*)",regular:(\d+)',match[1]),1):
        destination=json.loads('"'+m[1]+'"')
        B["fares"].append(dict(id=rid+f"_fare_{i}",route_id=rid,destination_name=destination,amount=int(m[2]),currency="MXN",category="shared-seat regular fare per person",evidence_type="published_fare",source_ids=[sid],effective_date=None,applicable_direction="confirm exact trip",notes="Undated operator fare table. Starred destinations depend on driver availability. Night pricing requires a quote; threshold21:00/22:00 conflicts. Home/hotel pickup costs extra; amount unknown."))
    B.setdefault("inventory_leads",[]).append(dict(id="core_bajaride_private",name="Baja Ride private whole-vehicle transfer",operator_id=op,service_status="operator_advertised_supplementary_service",mode="whole_vehicle_transfer",disposition="supplementary_inventory_not_fixed_route",source_ids=[sid],notes="Publicly bookable complete vehicle for a private group; quote required. Separately advertised from the shared-seat corridor. No fixed timetable or route geometry inferred."))
    gap("core_bajaride_night_fare",rid,"Published timetable says night fare22:00–04:00, while fare toggle says21:00–04:00; night price is not supplied.","Confirm the current night threshold and dated fare with the operator; do not apply the regular price to an unquoted night trip.",[sid],kind="fare_conflict")
    gap("core_bajaride_currentness",rid,"Public boarding/timetable/fare publication has no effective date; road trace, trip-specific capacity, airport bay, return drop-off, durations and accessibility unknown.","Verify actual service dates and seats, both-direction boarding/stop pattern, legal operator, fare rules and travel times; retain point-only mapping until route geometry is evidenced.",[sid])


if __name__=="__main__":
    comunder();a=airports();asg(a);supplemental();polish_explanations();bajaride()
    B["metadata"]={"cutoff":DAY,"window_start":DAY,"window_end":"2026-11-28","status":"evidence_backed_inventory_not_exhaustive"}
    (WORK/"bundle.json").write_text(json.dumps(B,ensure_ascii=False,indent=2),encoding="utf-8")
    print({k:len(v) for k,v in B.items() if isinstance(v,list)})
