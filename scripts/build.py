#!/usr/bin/env python3
"""Build offline KML/KMZ, GeoPackage, CSVs and audits from canonical data.

No network access is used by this build. Research/update is a separate operation.
"""
import argparse
import csv
import hashlib
import html
import json
import math
import shutil
import sqlite3
import textwrap
import zipfile
from collections import Counter,defaultdict
from pathlib import Path

import fiona
from lxml import etree as ET
from PIL import Image,ImageDraw
from pyproj import Transformer
from shapely.geometry import mapping,shape
from shapely.ops import transform

ROOT=Path(__file__).resolve().parents[1]
NS="http://www.opengis.net/kml/2.2"
MUNICIPALITIES=["Tijuana","Playas de Rosarito","Tecate","Mexicali","Ensenada","San Quintín","San Felipe"]
MODES=["urban_bus","trunk_bus","shared_taxi","rural_bus","regional_bus","interstate_international_coach","airport_border_shuttle","eligibility_bus","passenger_boat","passenger_air","passenger_rail_excursion","on_demand","shared_bike_scooter"]
LAYERS=["00 Read me, legend, dates, evidence","01 Local buses and trunk or feeder services","02 Shared taxis, combis, calafias, colectivos","03 Rural, regional, intermunicipal and in-state intercity","04 Interstate and international through services","05 Dedicated airport and border shuttles","06 Passenger boats and ferries","07 Passenger air connections — SCHEMATIC","08 Passenger rail and excursions","09 Eligibility-based public services","10 On-demand and shared mobility","11 Stops, terminals and crossing access","12 External feeder connections","13 Uncertain, suspended, historical, proposed","14 Reference geography — INEGI statistical boundaries"]
COLORS={"bus":"0072B2","taxi":"E69F00","rural":"D55E00","through":"7B3294","shuttle":"009E73","boat":"007F8B","air":"56B4E9","rail":"882255","eligible":"CC79A7","ondemand":"666666","external":"117733","uncertain":"888888","stop":"333333","reference":"789580"}


def el(parent,tag,text=None,**attrs):
    child=ET.SubElement(parent,"{"+NS+"}"+tag,**attrs)
    if text is not None:child.text=str(text)
    return child


def values(value):
    return value if isinstance(value,list) else [] if value is None else [value]


def readable(value):
    if value is None or value=="":return "Unknown / no verificado"
    if isinstance(value,(dict,list)):return json.dumps(value,ensure_ascii=False)
    return str(value)


def esc(value):return html.escape(readable(value))


def csvwrite(path,rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    keys=list(dict.fromkeys(["id"]+[k for r in rows for k in r]))
    with path.open("w",encoding="utf-8",newline="") as file:
        writer=csv.DictWriter(file,fieldnames=keys);writer.writeheader()
        for r in rows:writer.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v for k,v in r.items()})


def category(mode):
    if mode in ["local_bus","urban_bus"]:return "urban_bus"
    if mode in ["calafia","shared_taxi","combi","colectivo"]:return "shared_taxi"
    if mode in ["student_bus","student_violeta","eligibility_bus"]:return "eligibility_bus"
    if mode in ["scheduled_air","regional_air","air_taxi","charter_air"]:return "passenger_air"
    if "rail" in mode:return "passenger_rail_excursion"
    if mode in ["interstate_coach","international_coach","international_shuttle"]:return "interstate_international_coach"
    if mode in ["airport_shuttle","border_shuttle"]:return "airport_border_shuttle"
    if mode in ["in_state_intercity"]:return "regional_bus"
    if mode in ["external_bus","external_rail"]:return "external_feeder"
    return mode


def uncertain(row):
    status=str(row.get("service_status",row.get("status",""))).lower()
    # A published current-route catalog is useful evidence even when operation
    # has not been independently observed. Keep that uncertainty in its popup;
    # do not hide the entire contemporary local network as historical material.
    return status in ["unresolved","direct_service_disputed_unresolved"] or any(x in status for x in ["histor", "inactive", "suspend", "proposed", "reactivation", "existence_unresolved"])


def home(route):
    mode=category(route.get("mode","unknown"))
    if uncertain(route):return 13,"uncertain"
    return {"urban_bus":(1,"bus"),"trunk_bus":(1,"bus"),"shared_taxi":(2,"taxi"),"rural_bus":(3,"rural"),"regional_bus":(3,"rural"),"interstate_international_coach":(4,"through"),"airport_border_shuttle":(5,"shuttle"),"passenger_boat":(6,"boat"),"passenger_air":(7,"air"),"passenger_rail_excursion":(8,"rail"),"eligibility_bus":(9,"eligible"),"on_demand":(10,"ondemand"),"external_feeder":(12,"external")}.get(mode,(13,"uncertain"))


def linked(rows,key):
    out=defaultdict(list)
    for row in rows:
        if row.get(key):out[row[key]].append(row)
    return out


def write_geometry(parent,geom):
    if not geom:return
    typ=geom["type"];coords=geom.get("coordinates",[])
    if typ=="Point":
        g=el(parent,"Point");el(g,"altitudeMode","clampToGround");el(g,"coordinates",",".join(str(float(v)) for v in coords[:2])+",0")
    elif typ in ["LineString","LinearRing"]:
        g=el(parent,typ);el(g,"tessellate",1)
        if typ!="LinearRing":el(g,"altitudeMode","clampToGround")
        el(g,"coordinates"," ".join(f"{float(c[0]):.8f},{float(c[1]):.8f},0" for c in coords))
    elif typ=="Polygon":
        g=el(parent,"Polygon");el(g,"tessellate",1);el(g,"altitudeMode","clampToGround")
        for i,ring in enumerate(coords):write_geometry(el(g,"outerBoundaryIs" if i==0 else "innerBoundaryIs"),{"type":"LinearRing","coordinates":ring})
    elif typ.startswith("Multi"):
        g=el(parent,"MultiGeometry");subtype={"MultiLineString":"LineString","MultiPoint":"Point","MultiPolygon":"Polygon"}[typ]
        for coord in coords:write_geometry(g,{"type":subtype,"coordinates":coord})
    elif typ=="GeometryCollection":
        g=el(parent,"MultiGeometry")
        for sub in geom["geometries"]:write_geometry(g,sub)
    else:raise ValueError("Unsupported geometry "+typ)


def extdata(parent,row):
    node=el(parent,"ExtendedData")
    for key,value in row.items():
        if key=="geometry":continue
        data=el(node,"Data",name=key);el(data,"value",readable(value))


def icon_assets(out):
    assets=out/"assets";assets.mkdir(exist_ok=True)
    for mode,color in COLORS.items():
        img=Image.new("RGBA",(48,48),(0,0,0,0));d=ImageDraw.Draw(img)
        d.ellipse((3,3,45,45),fill="#"+color,outline="#ffffff",width=3)
        if mode in ["air"]:d.polygon([(24,10),(28,23),(39,30),(39,34),(27,30),(27,38),(21,38),(21,30),(9,34),(9,30),(20,23)],fill="white")
        elif mode in ["stop","reference"]:d.ellipse((18,18,30,30),fill="white")
        elif mode=="boat":d.polygon([(12,26),(36,26),(31,35),(17,35)],fill="white");d.line([(24,12),(24,25),(34,25)],fill="white",width=3)
        else:
            d.rounded_rectangle((15,12,33,34),radius=3,fill="white");d.rectangle((18,16,30,24),fill="#"+color);d.ellipse((18,29,22,33),fill="#"+color);d.ellipse((26,29,30,33),fill="#"+color)
        img.save(assets/(mode+".png"))


class Build:
    def __init__(self,data,out):
        self.d=data;self.out=out;out.mkdir(parents=True,exist_ok=True)
        self.sources={s["id"]:s for s in data["sources"]};self.operators={o["id"]:o for o in data["operators"]};self.routes={r["id"]:r for r in data["routes"]};self.stops={s["id"]:s for s in data["stops"]}
        self.patterns=linked(data["route_patterns"],"route_id");self.schedules=linked(data["departures_or_frequency_bands"],"pattern_id");self.fares=linked(data["fares"],"route_id");self.stoppatterns=linked(data["pattern_stops"],"pattern_id");self.times=linked(data["stop_times"],"pattern_id");self.durations=linked(data["travel_time_estimates"],"pattern_id")
        self.clocklists=linked(data.get("published_stop_time_lists",[]),"pattern_id")
        self.route_schedules=linked(data["departures_or_frequency_bands"],"route_id")
        self.calendars={c["id"]:c for c in data["service_calendars"]}
        self.exceptions=linked(data["calendar_exceptions"],"calendar_id")
        self.references=[];self.service_inventory=[];self.boundary=[]
        self.counts={}

    def citations(self,ids):
        rows=[]
        for id in dict.fromkeys(values(ids)):
            s=self.sources.get(id)
            if s:rows.append(f'<li><a href="{html.escape(s["url"],quote=True)}">{html.escape(s.get("title",id))}</a> [{html.escape(id)}; retrieved {esc(s.get("retrieved_at"))}; published {esc(s.get("publication_date"))}]</li>')
        return "<ul>"+"".join(rows)+"</ul>"

    def route_popup(self,r,p=None):
        op=self.operators.get(r.get("operator_id"),{})
        patterns=[p] if p else self.patterns.get(r["id"],[])
        shown_schedules=[]
        cutoff=self.d.get("metadata",{}).get("cutoff","unknown")
        parts=[f"<h2>{esc(r['name'])}</h2><p><b>Research cutoff: {esc(cutoff)}. Public-source publication; operation was not observed.</b></p>","<table border='1' cellpadding='4'>"]
        for label,value in [("Operator / operador",op.get("name")),("Status / estado",str(r.get("service_status") or "unknown").replace('_',' ')),("Where / recorrido",str(r.get("origin") or "Unknown origin")+" → "+str(r.get("destination") or "Unknown destination")),("Municipalities",r.get("municipalities")),("External jurisdictions",r.get("external_jurisdictions")),("Who may use it / acceso",r.get("eligibility")),("Boarding / abordaje",r.get("boarding_instructions",r.get("boarding"))),("Wheelchair boarding",r.get("wheelchair_accessibility",r.get("accessibility"))), ("Source notes",r.get("notes"))]:
            parts.append(f"<tr><th align='left'>{label}</th><td>{esc(value)}</td></tr>")
        parts.append("</table>")
        if r.get('contracted_provider_reference'):
            parts.append('<p><b>Contracted provider reference:</b> '+esc(r['contracted_provider_reference'])+'. A procurement award does not independently establish current individual vehicle operation or every school service date.</p>')
        if r.get('schedule_source_conflict_note'):
            parts.append('<p><b>Published schedule conflict:</b> '+esc(r['schedule_source_conflict_note'])+'</p>')
        if r.get("authority_operator_id"):
            parts.append("<p><b>Authority / marketed program:</b> "+esc(self.operators.get(r["authority_operator_id"],{}).get("name"))+". The operating organization above comes from the separately cited GIS roster.</p>")
        for pat in patterns:
            parts.append(f"<h3>{esc(pat.get('direction'))} · {esc(pat.get('headsign'))}</h3><p>Pattern status: <b>{esc(str(pat.get('service_status',r.get('service_status')) or 'unknown').replace('_',' '))}</b>. Geometry: <b>{esc(str(pat.get('geometry_class') or 'unknown').replace('_',' '))}</b>. Confidence/reason: {esc(pat.get('geometry_confidence',pat.get('geometry_reason')))}. {esc(pat.get('notes'))}</p>")
            ps=sorted(self.stoppatterns.get(pat["id"],[]),key=lambda s:(s.get("stop_sequence") is None,int(s.get("stop_sequence") or 0)))
            names=[self.stops.get(s.get("stop_id"),{}).get("name","Unknown boarding point") for s in ps]
            ordered=bool(ps) and all(s.get("stop_sequence") is not None for s in ps)
            parts.append("<p><b>"+("Published ordered stop records / paradas" if ordered else "Named source associations — order and boarding unresolved")+":</b> "+((" → " if ordered else "; ").join(html.escape(n) for n in names[:45]) if names else "Unknown; do not board at a city centroid.")+(f"; {len(names)-45} more in pattern_stops.csv" if len(names)>45 else "")+"</p>")
            sch=self.schedules.get(pat["id"],[])
            historical=[s for s in sch if "historical" in str(s.get("status",""))]
            sch=[s for s in sch if s not in historical]
            parts.append("<p><b>When and how often / horarios y frecuencia:</b></p>")
            if sch:
                parts.append("<table border='1' cellpadding='3'><tr><th>Date/calendar</th><th>Departure/window</th><th>Arrival</th><th>Headway</th></tr>")
                condition_notes=[]
                for s in sch[:12]:
                    shown_schedules.append(s)
                    dep=s.get("departure_time") or s.get("first_departure") or s.get("start_time") or s.get("published_text") or s.get("schedule_original")
                    end=s.get("end_time") or s.get("last_departure")
                    if end:dep=readable(dep)+"–"+str(end)
                    head=[s.get("headway_min_minutes"),s.get("headway_max_minutes")]
                    arrival=s.get('arrival_time')
                    if arrival and s.get('arrival_date'):arrival=s['arrival_date']+' '+arrival
                    elif arrival and s.get('arrival_day_offset') is not None:arrival=arrival+' (day +'+str(s['arrival_day_offset'])+')'
                    segment=''
                    if s.get('origin_stop_id') or s.get('destination_stop_id'):
                        segment='Marketed segment: '+self.stops.get(s.get('origin_stop_id'),{}).get('name','Unknown boarding point')+' → '+self.stops.get(s.get('destination_stop_id'),{}).get('name','Unknown destination point')+'. '
                    clock='Departure clock zone: '+readable(s.get('timezone'))+'; arrival clock zone: '+readable(s.get('arrival_timezone'))+'. '
                    note=readable(s.get('notes'))
                    if note not in condition_notes:condition_notes.append(note)
                    parts.append("<tr>"+"".join(f"<td>{esc(v)}</td>" for v in [s.get("service_date") or self.calendar_text(s.get("calendar_id")) or s.get("day_type"),dep,arrival,(str(head[0])+"–"+str(head[1])+" min") if any(v is not None for v in head) else None])+"</tr>")
                    parts.append("<tr><td colspan='4'>"+esc(s.get('evidence_type'))+' · '+esc(segment+clock)+f" Condition {condition_notes.index(note)+1}."+"</td></tr>")
                parts.append("</table>")
                for number,note in enumerate(condition_notes,1):parts.append(f'<p><b>Condition {number}:</b> '+esc(note)+'</p>')
                if len(sch)>12:parts.append(f"<p>{len(sch)} source trip/schedule rows; first12 shown. Full exact calendars and departures in companion CSV tables; these are not all valid on every day.</p>")
            else:parts.append("<p>Unknown. No clock departures or frequency invented.</p>")
            if historical:parts.append(f"<p>{len(historical)} historical timetable rows are preserved in the companion tables and are not current-travel advice.</p>")
            if self.clocklists.get(pat["id"]):
                parts.append("<p><b>Published boarding-location clocks:</b> service days, clock-zone convention and trip-column alignment are unconfirmed. Do not pair successive locations into an invented through journey.</p><table border='1' cellpadding='3'><tr><th>Boarding location</th><th>Address</th><th>Clocks as published</th></tr>")
                for row in self.clocklists[pat["id"]]:
                    parts.append("<tr>"+"".join("<td>"+esc(row.get(k))+"</td>" for k in ["location","address","times_as_published"])+"</tr>")
                parts.append("</table>")
            durations=self.durations.get(pat["id"],[])
            timed=[s["duration_minutes"] for s in sch if s.get("duration_minutes") is not None]
            if durations:
                dur="; ".join(f"{x.get('min_minutes')}–{x.get('max_minutes')} min ({x.get('evidence_type')}; {x.get('scope')})" for x in durations)
            elif timed:dur=f"{min(timed):g}–{max(timed):g} min, published endpoint elapsed time for timed records only"
            else:dur="Unknown. Waiting, check-in and border processing are separate and unmeasured."
            parts.append("<p><b>How long / duración:</b> "+html.escape(dur)+"</p>")
            if pat.get("quality_flag"):parts.append("<p><b>SOURCE CONFLICT: "+esc(pat["quality_flag"])+". Consult gaps_and_conflicts.csv before using these timepoints.</b></p>")
            parts.append(self.citations(pat.get("source_ids")))
        if not patterns:
            route_schedules=self.route_schedules.get(r["id"],[])
            parts.append("<p><b>When and how often / horarios y frecuencia:</b> No direction-specific pattern established. "+("Source-level timing facts: "+html.escape(json.dumps(route_schedules,ensure_ascii=False)) if route_schedules else "Unknown; no departure, frequency or calendar invented.")+"</p><p><b>How long / duración:</b> Unknown; no defensible running time supplied. Waiting and transfer time are separate.</p>")
        fares=[f for f in self.fares.get(r["id"],[]) if not p or not f.get("pattern_id") or f["pattern_id"]==p["id"]]
        if fares:
            snippets=[]
            def fare_key(row):return tuple(row.get(k) for k in ['journey_id','origin_stop_id','destination_stop_id','service_date'])
            exact_schedules={fare_key(s):s for s in shown_schedules if all(fare_key(s))}
            prioritized=sorted(fares,key=lambda f:fare_key(f) not in exact_schedules)
            for f in prioritized[:8]:
                match=exact_schedules.get(fare_key(f))
                label='Exact displayed journey/segment quote' if match else 'Other segment/date quote' if f.get('origin_stop_id') or f.get('destination_stop_id') else 'Published fare fact'
                clock=' · departure: '+readable(match.get('departure_time')) if match else ''
                currency=f.get('currency') or ((f.get('currency_symbol_original')+' ') if f.get('currency_symbol_original') else '')+'[currency not stated]'
                destinations=values(f.get('destination_labels_original'))
                scope=' · Source destination labels: '+', '.join(destinations[:12])+(f'; {len(destinations)-12} more in fares.csv' if len(destinations)>12 else '') if destinations else ''
                if f.get('unit'):scope+=' · Billing unit: '+str(f['unit'])
                snippets.append('<li>'+html.escape(f"{label}: {readable(f.get('amount',f.get('min_amount')))} {currency} · {f.get('category',f.get('name','fare'))} · {f.get('evidence_type','unknown')} · date: {readable(f.get('service_date',f.get('effective_date')))}{clock} · booking: {readable(f.get('booking_status'))} · {f.get('payment_methods',f.get('payment_method','payment unknown'))}{scope}")+'</li>')
            parts.append("<p><b>Cost / tarifa:</b></p><ul>"+''.join(snippets)+"</ul><p>"+html.escape(r.get("fare_notes") or "Exact applicability, dates and conditions are in fares.csv; an undated catalog fare is not a current quotation.")+"</p>")
            if len(fares)>8:parts.append(f'<p>Showing8 of {len(fares)} fare records; exact displayed journey/segment matches are prioritized. Other segments are not the full-route price. See fares.csv for every retained quote.</p>')
        else:parts.append("<p><b>Cost / tarifa:</b> Unknown; not zero. "+esc(r.get("fare_notes"))+"</p>")
        parts.append("<p><b>Certainty / certeza:</b> Identity, geometry, dates, clocks, fares, eligibility and accessibility have separate evidence. A published line does not prove that a vehicle operated. Verify volatile details with the linked operator.</p>")
        parts.append(self.citations(r.get("source_ids")))
        css="<style>.bc-popup{font:13px Arial,sans-serif;width:620px;max-width:100%;box-sizing:border-box;overflow-wrap:anywhere;word-wrap:break-word}.bc-popup table{width:100%;table-layout:fixed;border-collapse:collapse}.bc-popup td,.bc-popup th{vertical-align:top;overflow-wrap:anywhere;word-wrap:break-word;padding:4px}.bc-popup th{text-align:left}.bc-popup ul{padding-left:20px}</style>"
        return css+"<div class='bc-popup'>"+"".join(parts)+"</div>"

    def calendar_text(self,id):
        cal=self.calendars.get(id)
        if not cal:return None
        days=[day[:3].title() for day in ["monday","tuesday","wednesday","thursday","friday","saturday","sunday"] if cal.get(day) in [True,1,"1"]]
        description=f"{cal.get('name',cal.get('service_name',id))}; {readable(cal.get('start_date'))}–{readable(cal.get('end_date'))}; "+(", ".join(days) if days else "weekday applicability unknown / single-date calendar")
        meta=self.d.get('metadata',{});start=meta.get('window_start','0000-00-00');end=max(meta.get('window_end','9999-99-99'),meta.get('continuation_target_window_end',''))
        ex=[e for e in self.exceptions.get(id,[]) if start<=str(e.get("date",""))<=end]
        if ex:description+="; exceptions: "+", ".join(str(e["date"])+(" added" if str(e.get("exception_type"))=="1" else " removed" if str(e.get("exception_type"))=="2" else " (see table)") for e in ex)
        return description

    def geography(self):
        file=ROOT/"research/core/inegi_geo.json"
        if file.exists():
            reference=json.loads(file.read_text());tx=Transformer.from_crs(6365,4326,always_xy=True).transform
            for f in reference["features"]:
                properties=dict(f["properties"])
                # Upstream mgem lists Asientos (Aguascalientes) as Ensenada's
                # seat. Its matching locality record 020010001 says Ensenada.
                if properties.get("cvegeo")=="02001" and properties.get("nom_cab")=="Asientos":
                    properties.update(nom_cab="Ensenada",nom_cab_source_original="Asientos",nom_cab_correction_source_url="https://gaia.inegi.org.mx/wscatgeo/v2/localidades/020010001",nom_cab_correction_note="Corrected by full municipality+locality key; upstream municipal API metadata conflict retained.")
                if properties.get("pob_total") is not None:properties["population_reference_year"]=2020
                self.references.append(dict(type="Feature",id="inegi_"+properties["cvegeo"],geometry=mapping(transform(tx,shape(f["geometry"]))),properties=dict(properties,source_id="core_inegi_geo",source_crs="EPSG:6365",output_crs="EPSG:4326",vintage="2025-12",reference_type="geo_statistical_not_legal_boundary",transformation="PROJ EPSG6365 to4326, always_xy")))
        else:
            # The lawful transformed reference dataset travels with the release;
            # a clean offline rebuild must not silently drop its seven polygons.
            reference_file=ROOT/"data/reference_geography.geojson"
            if not reference_file.exists():raise FileNotFoundError("Missing INEGI reference input: data/reference_geography.geojson")
            self.references=json.loads(reference_file.read_text())["features"]
        reference_text=json.dumps({"type":"FeatureCollection","features":self.references},ensure_ascii=False)
        (self.out/"reference_geography.geojson").write_text(reference_text,encoding="utf-8")
        (ROOT/"data/reference_geography.geojson").write_text(reference_text,encoding="utf-8")

    def audits(self):
        for r in self.d["routes"]:
            patterns=self.patterns.get(r["id"],[])
            ps=[s for p in patterns for s in self.stoppatterns.get(p["id"],[])]
            located={s["stop_id"] for s in ps if self.stops.get(s["stop_id"],{}).get("lon") is not None}
            sch=[s for p in patterns for s in self.schedules.get(p["id"],[]) if "historical" not in str(s.get("status","")) and "histor" not in str(r.get("service_status",""))]
            shape_count=sum(bool(p.get("geometry")) for p in patterns)
            record=dict(id=r["id"],name=r["name"],operator_id=r.get("operator_id"),mode=r.get("mode"),municipalities=r.get("municipalities",[]),related_municipalities=r.get("related_municipalities",[]),service_status=r.get("service_status"),route_pattern_count=len(patterns),geographic_pattern_count=shape_count,geographic_line_types=list({p.get("geometry_class") for p in patterns if p.get("geometry")}),located_linked_stops=len(located),named_linked_stops=len({s["stop_id"] for s in ps}),schedule_record_count=len(sch),with_published_departure=any(s.get("departure_time") and s.get("evidence_type")=="published_timetable" for s in sch),with_frequency=any(s.get("headway_min_minutes") is not None for s in sch),with_duration=any(self.durations.get(p["id"]) or any(s.get("duration_minutes") is not None for s in self.schedules.get(p["id"],[])) for p in patterns),fare_record_count=len(self.fares.get(r["id"],[])),accessibility_known=r.get("wheelchair_accessibility") in ["yes","no"],canonical_home=LAYERS[home(r)[0]],map_status="line_or_schematic" if shape_count else "linked_points_only" if located else "unlocated_inventory",denominator_known=False,source_ids=r.get("source_ids",[]),remaining_work="Confirm current operation, unreconciled identities/variants and incomplete passenger fields against current roster.")
            self.service_inventory.append(record)
            if r.get("external_jurisdictions") or category(r.get("mode",""))=="external_feeder" or len(r.get("municipalities",[]))>1:
                for p in patterns or [dict(id=None,direction="unknown")]:
                    self.boundary.append(dict(id=r["id"]+"_"+str(p["id"]),route_id=r["id"],pattern_id=p["id"],operator_id=r.get("operator_id"),direction=p.get("direction"),origin=p.get("origin",r.get("origin")),destination=p.get("destination",r.get("destination")),jurisdictions=r.get("external_jurisdictions",r.get("jurisdictions",[])),crossing_id=r.get("crossing_id"),crossing_behavior=r.get("crossing_type",r.get("border_crossing_type",r.get("border_relationship","external_feeder_no_vehicle_crossing" if category(r.get("mode",""))=="external_feeder" else "unresolved"))),through_conditions=r.get("through_service_conditions",r.get("notes")),geometry_class=p.get("geometry_class","unknown"),mapped=bool(p.get("geometry")),schedule_records=len(self.schedules.get(p["id"],[])),source_ids=list(dict.fromkeys(values(r.get("source_ids"))+values(p.get("source_ids")))),denominator_known=False,required_action="Verify full advertised endpoints, traversed states, boarding restrictions, both-direction calendars and actual crossing/transfer conditions."))
        coverage=[]
        for municipality in MUNICIPALITIES:
            for mode in MODES:
                records=[x for x in self.service_inventory if municipality in x["municipalities"] and category(x["mode"])==mode]
                observations=[o for o in self.d["source_coverage_observations"] if o.get("municipality")==municipality and category(o.get("mode",""))==mode]
                checked=list(dict.fromkeys([s for o in observations for s in values(o.get("inventory_source_ids",o.get("source_ids")))]+[s for r in records for s in r["source_ids"]]))
                operators=sorted({r["operator_id"] for r in records if r.get("operator_id")})
                facilities=[s for s in self.d['stops'] if municipality in values(s.get('municipalities',s.get('municipality'))) and s.get('canonical_layer')==10] if mode=='on_demand' else []
                groups=operators or [None]
                if facilities and None not in groups:groups.append(None)
                for operator in groups:
                    rows=[r for r in records if r["operator_id"]==operator] if operator else []
                    coverage.append(dict(id=municipality+"_"+mode+"_"+str(operator),municipality=municipality,mode=mode,operator_id=operator,checked_at=self.d.get('metadata',{}).get('cutoff'),status="found_with_currentness_gaps" if rows else "source_facility_points_only_operator_and_currentness_unverified" if facilities else "unresolved",known_inventory_records=len(rows),point_inventory_count=len(facilities) if operator is None else 0,with_lines=sum(r["geographic_pattern_count"]>0 for r in rows),with_located_stops=sum(r["located_linked_stops"]>0 for r in rows),with_published_departures=sum(r["with_published_departure"] for r in rows),with_frequencies=sum(r["with_frequency"] for r in rows),with_durations=sum(r["with_duration"] for r in rows),with_fares=sum(r["fare_record_count"]>0 for r in rows),with_accessibility=sum(r["accessibility_known"] for r in rows),unlocated_records=sum(r["map_status"]=="unlocated_inventory" for r in rows),inventory_source_ids=checked,denominator_known=False,denominator=None,coverage_percentage=None,remaining_work="No exhaustive current denominator. Obtain current operator/IMOS roster and complete location, calendar, fare, travel-time and access fields." if rows else "Source facility points do not establish current services, operators, zones or every real rank." if facilities else "No qualifying roster resolved. Complete municipality-specific modal search and operating verification; unresolved is not no service."))
        self.coverage=coverage
        csvwrite(self.out/"audits/service_inventory.csv",self.service_inventory)
        csvwrite(self.out/"audits/municipality_mode_coverage.csv",coverage)
        csvwrite(self.out/"audits/boundary_crossing_audit.csv",self.boundary)
        csvwrite(self.out/"audits/unlocated_services.csv",[r for r in self.service_inventory if r["map_status"]=="unlocated_inventory"])
        self.counts={"route_inventory_records":len(self.d["routes"]),"operators_including_unresolved_identity_groups":len(self.d["operators"]),"route_patterns":len(self.d["route_patterns"]),"patterns_with_geometry":sum(bool(p.get("geometry")) for p in self.d["route_patterns"]),"source_vector_patterns":sum(p.get("geometry_class")=="source_vector" and bool(p.get("geometry")) for p in self.d["route_patterns"]),"schematic_patterns":sum(p.get("geometry_class")=="schematic_connection" and bool(p.get("geometry")) for p in self.d["route_patterns"]),"stops_including_unlocated":len(self.d["stops"]),"located_stops":sum(s.get("lon") is not None for s in self.d["stops"]),"schedule_rows_not_daily_departures":len(self.d["departures_or_frequency_bands"]),"source_count":len(self.sources),"routes_with_published_departures":sum(r["with_published_departure"] for r in self.service_inventory),"routes_with_frequency":sum(r["with_frequency"] for r in self.service_inventory),"routes_with_duration":sum(r["with_duration"] for r in self.service_inventory),"routes_with_fares":sum(r["fare_record_count"]>0 for r in self.service_inventory),"routes_without_located_geometry_or_linked_stop":sum(r["map_status"]=="unlocated_inventory" for r in self.service_inventory),"crossing_records":len(self.d["crossings"]),"gap_and_conflict_records":len(self.d["gaps_and_conflicts"]),"unresolved_gap_records":sum(not str(g.get("status","")).startswith("resolved") for g in self.d["gaps_and_conflicts"]),"counts_by_mode":dict(Counter(r.get("mode") for r in self.d["routes"])),"counts_by_status":dict(Counter(r.get("service_status") for r in self.d["routes"])),"counts_by_municipality_non_additive":{m:sum(m in r.get("municipalities",[]) for r in self.d["routes"]) for m in MUNICIPALITIES},"unique_asg_dated_journeys":len({s.get("journey_id") for s in self.d["departures_or_frequency_bands"] if s.get("journey_id") and s["id"].startswith("asg_")}),"exhaustive":False}
        (self.out/"summary.json").write_text(json.dumps(self.counts,ensure_ascii=False,indent=2))

    def kml(self):
        icon_assets(self.out)
        root=ET.Element("{"+NS+"}kml",nsmap={None:NS});doc=el(root,"Document",id="bc_transport")
        el(doc,"name","Baja California · Passenger transport evidence inventory · "+self.d.get("metadata",{}).get("version","unknown"))
        el(doc,"description","Evidence-backed research inventory; NOT exhaustive or a live journey planner. Source operation/currentness varies. Unknowns and rights are explicit. See README and gaps.")
        look=el(doc,"LookAt");el(look,"longitude",-115.7);el(look,"latitude",30.4);el(look,"altitude",0);el(look,"heading",0);el(look,"tilt",0);el(look,"range",680000);el(look,"altitudeMode","clampToGround")
        for mode,color in COLORS.items():
            sty=el(doc,"Style",id="style_"+mode)
            icon=el(sty,"IconStyle");el(icon,"scale",0.28 if mode=="stop" else 0.85);el(el(icon,"Icon"),"href","assets/"+mode+".png")
            label=el(sty,"LabelStyle");el(label,"scale",0 if mode=="stop" else 0.8)
            line=el(sty,"LineStyle");el(line,"color","ff"+color[4:6]+color[2:4]+color[0:2]);el(line,"width",2 if mode in ["air","uncertain"] else 3)
            if mode=="reference":
                poly=el(sty,"PolyStyle");el(poly,"color","18789580");el(poly,"fill",1);el(poly,"outline",1)
        for sid,scale,labelscale in [("stop_highlight",0.65,0.9),("terminal",0.5,0.6)]:
            sty=el(doc,"Style",id="style_"+sid)
            icon=el(sty,"IconStyle");el(icon,"scale",scale);el(el(icon,"Icon"),"href","assets/stop.png")
            label=el(sty,"LabelStyle");el(label,"scale",labelscale)
        sm=el(doc,"StyleMap",id="stop_interactive")
        for state,target in [("normal","style_stop"),("highlight","style_stop_highlight")]:
            pair=el(sm,"Pair");el(pair,"key",state);el(pair,"styleUrl","#"+target)
        folders={}
        for i,name in enumerate(LAYERS):
            folder=el(doc,"Folder",id="layer_"+str(i));el(folder,"name",name);el(folder,"visibility",1 if i in [0,1,2,3,4,5,11,12] else 0);el(folder,"open",1 if i==0 else 0);folders[i]=folder
        intro=el(folders[0],"Placemark",id="read_me");el(intro,"name","READ FIRST · evidence, dates and missing services")
        desc="<h2>Baja California passenger transport inventory</h2><p><b>Research updated "+esc(self.d.get('metadata',{}).get('cutoff'))+"; original audit window November 1–28, 2026 retained. Continuation target November 3–30 is not fully sampled. Seasonal research horizon November 1, 2027. NOT exhaustive.</b></p><p>Published source geometry/timetables are not field observation. Expand numbered layers; dense stops, eligibility, air and uncertain layers start off. Air lines are connection diagrams, not flight paths. Select unlocated route entries in the outline to read their known facts.</p><p>Unknown ≠ zero ≠ no service. No fabricated road lines, return routes, departures, fares or accessibility. Full tables and gaps accompany this map.</p><p>Source-vector: published linework; digitized/text-reconstructed: interpretation with provenance; schematic: connection only; unknown: no line. Each route popup reports boarding, timing, fare, eligibility, geometry and evidence gaps.</p><p>Reference boundaries: Fuente: INEGI, Marco Geoestadístico, diciembre 2025, EPSG6365→WGS84 transformed by this project. Statistical, not definitive legal boundaries.</p><p>Core map is offline; source links and background imagery require internet. Source-specific rights retained; see ATTRIBUTION_AND_RIGHTS.md.</p>"
        el(intro,"description").text=ET.CDATA(desc)
        legend=el(folders[0],"Placemark",id="legend");el(legend,"name","Legend · colors and data coverage")
        el(legend,"description").text=ET.CDATA("<h3>Mode colors</h3>"+"".join(f'<p><span style="color:#{c}">●</span> {m}</p>' for m,c in COLORS.items())+"<pre>"+html.escape(json.dumps(self.counts,ensure_ascii=False,indent=2))+"</pre>")
        groups={}
        for r in self.d["routes"]:
            layer,style=home(r);mun=" / ".join(values(r.get("municipalities"))) or "External connections"
            default_visible=1 if layer in [1,2,3,4,5,12] else 0
            op=self.operators.get(r.get("operator_id"),{}).get("name",r.get("operator_id") or "Operator unresolved")
            key=(layer,mun,op)
            if key not in groups:
                group=el(folders[layer],"Folder");el(group,"name",mun+" · "+op);el(group,"visibility",default_visible);groups[key]=group
            rf=el(groups[key],"Folder",id="route_folder_"+r["id"]);el(rf,"name",r["name"]);el(rf,"visibility",default_visible)
            index=el(rf,"Placemark",id="route_index_"+r["id"]);el(index,"name","Info · "+r["name"]);el(index,"visibility",default_visible);el(index,"description").text=ET.CDATA(self.route_popup(r));el(index,"styleUrl","#style_"+style);extdata(index,dict(r,route_id=r["id"]))
            for p in self.patterns.get(r["id"],[]):
                # Source-conflicting patterns and old alternate traces stay off
                # even when the route family is displayed.
                pm=el(rf,"Placemark",id="pattern_"+p["id"]);name=readable(p.get("direction"))+" · "+r["name"]
                if uncertain(p):name=("HISTORICAL · " if "histor" in str(p.get("service_status","")) else "UNCERTAIN · ")+name
                if p.get("geometry_class")=="approximate_corridor":name="APPROXIMATE HIGHWAY CORRIDOR · "+name
                if p.get("geometry_class")=="schematic_connection":name="SCHEMATIC · "+name
                if p.get("quality_flag"):name="SOURCE CONFLICT · "+name
                el(pm,"name",name);el(pm,"visibility",0 if not default_visible or p.get("quality_flag") or p.get("default_visibility") in [False,0] or uncertain(p) else 1)
                el(pm,"description").text=ET.CDATA(self.route_popup(r,p));el(pm,"styleUrl","#style_"+("uncertain" if p.get("quality_flag") or uncertain(p) else style));extdata(pm,dict(p,pattern_id=p["id"]));write_geometry(pm,p.get("geometry"))
        stopfolder=el(folders[11],"Folder",id="all_stops");el(stopfolder,"name","All located source stops and reference points (dense; toggle on)");el(stopfolder,"visibility",0)
        majorfolder=el(folders[11],"Folder",id="major_terminals");el(majorfolder,"name","Major terminals and interchanges");el(majorfolder,"visibility",1)
        taxifolder=el(folders[10],"Folder",id='taxi_rank_base_references');el(taxifolder,'name','Mapped taxi ranks/shared-route bases · currentness unverified');el(taxifolder,'visibility',0)
        conflictingfacilities=el(folders[13],'Folder',id='source_facility_conflicts');el(conflictingfacilities,'name','Facility classification conflicts · source points retained');el(conflictingfacilities,'visibility',0)
        stoproutes=defaultdict(set)
        p_route={p["id"]:p["route_id"] for p in self.d["route_patterns"]}
        for ps in self.d["pattern_stops"]:stoproutes[ps["stop_id"]].add(p_route[ps["pattern_id"]])
        for s in self.d["stops"]:
            if s.get("lon") is None or s.get("lat") is None:continue
            stoptype=str(s.get("stop_type",s.get("location_type",""))).lower()
            major=stoptype in ["terminal","bus_terminal","bus_station","coach_terminal","interchange","intercity_terminal_reference","interstate_coach_terminal","coach_airport_terminal"] or any(term in s["name"].lower() for term in ["transit center","central camionera","central de autobuses","san ysidro station","otay mesa tc"])
            display_name=s["name"]
            if major and s["id"].startswith("mg_stop_") and len(display_name)>48:
                # Full legal operator name remains in the popup/ExtendedData;
                # an address is a more useful compact map label than a company
                # registration name covering several city blocks of imagery.
                display_name="Terminal · "+(s.get("address") or display_name.title())
            if major and len(display_name)>55:display_name=display_name[:52]+"…"
            customhome=s.get('canonical_layer')
            parent=taxifolder if customhome==10 else conflictingfacilities if customhome==13 else majorfolder if major else stopfolder
            pm=el(parent,"Placemark",id="stop_"+s["id"]);el(pm,"name",display_name);el(pm,"visibility",1 if major and customhome not in [10,13] else 0)
            desc="<h3>"+esc(s["name"])+"</h3><p>Location precision: "+esc(s.get("location_precision"))+". This may be a reference point or approximate address, not an entrance.</p><p>Boarding: "+esc(s.get("boarding_instructions",s.get("notes")))+"</p><p>Wheelchair boarding: "+esc(s.get("wheelchair_boarding",s.get("wheelchair_accessibility")))+"</p><p>Associated source route records: "+html.escape("; ".join(self.routes[r]["name"] for r in sorted(stoproutes[s["id"]])))+"</p>"+self.citations(s.get("source_ids"))
            if s.get('source_timestamp'):desc+='<p><b>Original mapped-feature timestamp:</b> '+esc(s['source_timestamp'])+'. Snapshot/retrieval date is not a new field survey.</p>'
            if s.get('service_status'):desc+='<p><b>Facility currentness:</b> '+esc(s['service_status'])+'</p>'
            if s.get('source_feature_url'):desc+='<p><a href="'+html.escape(s['source_feature_url'],quote=True)+'">Original mapped feature</a></p>'
            el(pm,"description").text=ET.CDATA(desc);el(pm,"styleUrl","#style_terminal" if major else "#stop_interactive");extdata(pm,dict(s,stop_id=s["id"]));write_geometry(pm,{"type":"Point","coordinates":[s["lon"],s["lat"]]})
        for c in self.d["crossings"]:
            pm=el(folders[11],"Placemark",id="crossing_"+c["id"]);el(pm,"name",c["name"]);el(pm,"description").text=ET.CDATA("<h3>"+esc(c["name"])+"</h3><pre>"+html.escape(json.dumps(c,ensure_ascii=False,indent=2))+"</pre>"+self.citations(c.get("source_ids")));extdata(pm,c)
            if c.get("lon") is not None:write_geometry(pm,{"type":"Point","coordinates":[c["lon"],c["lat"]]})
        for f in self.references:
            pm=el(folders[14],"Placemark",id=f["id"]);el(pm,"name",f["properties"]["nomgeo"]+" · INEGI statistical geography 2025-12");el(pm,"visibility",0);el(pm,"styleUrl","#style_reference");extdata(pm,f["properties"]);write_geometry(pm,f["geometry"])
        kml=self.out/"Baja_California_Transporte_Publico.kml"
        # Google Earth otherwise expands long HTML descriptions into multi-line
        # snippets in Places, obscuring the numbered layer controls.
        for feature in doc.iter():
            if ET.QName(feature).localname not in ["Document","Folder","Placemark"]:continue
            snippet=ET.Element("{"+NS+"}Snippet",maxLines="0")
            descnode=feature.find("{"+NS+"}description")
            if descnode is not None:feature.insert(feature.index(descnode),snippet)
            else:
                prefix={"name","visibility","open","address","phoneNumber"}
                i=0
                while i<len(feature) and ET.QName(feature[i]).localname in prefix:i+=1
                feature.insert(i,snippet)
        kml.write_bytes(ET.tostring(root,encoding="UTF-8",xml_declaration=True,pretty_print=True))
        with zipfile.ZipFile(self.out/"Baja_California_Transporte_Publico.kmz","w",compression=zipfile.ZIP_DEFLATED) as z:
            z.write(kml,"doc.kml")
            for a in sorted((self.out/"assets").iterdir()):z.write(a,"assets/"+a.name)
        manifest=dict(kml_placemark_count=len(root.findall(".//{"+NS+"}Placemark")),route_ids=list(self.routes),pattern_ids=[p["id"] for p in self.d["route_patterns"]],geographic_pattern_ids=[p["id"] for p in self.d["route_patterns"] if p.get("geometry")],located_stop_ids=[s["id"] for s in self.d["stops"] if s.get("lon") is not None and s.get("lat") is not None],unlocated_stop_ids=[s["id"] for s in self.d["stops"] if s.get("lon") is None or s.get("lat") is None],table_rows={k:len(v) for k,v in self.d.items() if isinstance(v,list)},gpkg_layer_counts=dict(route_geometries=sum(bool(p.get("geometry")) for p in self.d["route_patterns"]),located_stop_points=sum(s.get("lon") is not None and s.get("lat") is not None for s in self.d["stops"]),statistical_geography=len(self.references)))
        (self.out/"build_manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2))

    def geospatial(self):
        lines=[];points=[]
        for p in self.d["route_patterns"]:
            r=self.routes[p["route_id"]]
            lines.append({"type":"Feature","id":p["id"],"geometry":p.get("geometry"),"properties":dict(id=p["id"],route_id=r["id"],name=r["name"],direction=p.get("direction"),geometry_class=p.get("geometry_class"),service_status=r.get("service_status"),source_ids=p.get("source_ids",[]))})
        for s in self.d["stops"]:
            if s.get("lon") is not None and s.get("lat") is not None:points.append(dict(type="Feature",id=s["id"],geometry=dict(type="Point",coordinates=[s["lon"],s["lat"]]),properties=dict(id=s["id"],name=s["name"],location_precision=s.get("location_precision"),source_ids=s.get("source_ids",[]))))
        for name,features in [("route_patterns",lines),("located_stops",points)]:
            (self.out/(name+".geojson")).write_text(json.dumps({"type":"FeatureCollection","features":features},ensure_ascii=False),encoding="utf-8")
        gpkg=self.out/"Baja_California_Transporte_Publico.gpkg"
        if gpkg.exists():gpkg.unlink()
        schemas={"route_geometries":{"geometry":"Unknown","properties":{"id":"str","route_id":"str","name":"str","direction":"str","geometry_class":"str","service_status":"str"}},"located_stop_points":{"geometry":"Point","properties":{"id":"str","name":"str","location_precision":"str"}},"statistical_geography":{"geometry":"Unknown","properties":{"id":"str","name":"str","vintage":"str"}}}
        for name,features in [("route_geometries",[f for f in lines if f["geometry"]]),("located_stop_points",points),("statistical_geography",[dict(f,properties=dict(id=f["id"],name=f["properties"]["nomgeo"],vintage="2025-12")) for f in self.references])]:
            schema=schemas[name]
            with fiona.open(gpkg,"w",driver="GPKG",layer=name,crs="EPSG:4326",schema=schema) as dst:
                for f in features:dst.write(dict(type="Feature",geometry=f["geometry"],properties={k:readable(f["properties"].get(k)) for k in schema["properties"]}))
        # Attribute tables retain every row, including unlocated records, and
        # original JSON-valued attributes. Lossless master also shipped as JSON.
        with sqlite3.connect(gpkg) as connection:
            for name,rows in self.d.items():
                if not isinstance(rows,list):continue
                cols=list(dict.fromkeys(["id"]+[k for r in rows for k in r]))
                quote=lambda s:'"'+s.replace('"','""')+'"'
                connection.execute("CREATE TABLE "+quote(name)+" ("+",".join(quote(c)+" TEXT" for c in cols)+")")
                if rows:
                    connection.executemany("INSERT INTO "+quote(name)+" VALUES ("+",".join("?" for _ in cols)+")",[[json.dumps(r[c],ensure_ascii=False) if isinstance(r.get(c),(dict,list)) else str(r[c]) if r.get(c) is not None else None for c in cols] for r in rows])
                connection.execute("INSERT INTO gpkg_contents(table_name,data_type,identifier,description,srs_id) VALUES(?, 'attributes', ?, ?, NULL)",(name,name,"Normalized source facts; see DATA_DICTIONARY.md. JSON columns retain arrays/objects."))

    def tables(self):
        for name,rows in self.d.items():
            if isinstance(rows,list):csvwrite(self.out/"tables"/(name+".csv"),rows)
        (self.out/"data").mkdir(exist_ok=True);(self.out/"data/canonical.json").write_text(json.dumps(self.d,ensure_ascii=False,indent=2),encoding="utf-8")
        shutil.copyfile(ROOT/"data/reference_geography.geojson",self.out/"data/reference_geography.geojson")

    def docs(self):
        templates=ROOT/"docs"
        (self.out/"README.md").write_text((templates/"README.template.md").read_text().format(**self.counts),encoding="utf-8")
        for name in ["DATA_DICTIONARY.md","ATTRIBUTION_AND_RIGHTS.md"]:
            shutil.copyfile(templates/name,self.out/name)
        shutil.copyfile(templates/"OUTSTANDING_WORK.md",self.out/"audits/OUTSTANDING_WORK.md")
        cols=[]
        for table,rows in self.d.items():
            if not isinstance(rows,list):continue
            for column in dict.fromkeys(k for r in rows for k in r):
                types=sorted({type(r[column]).__name__ for r in rows if r.get(column) is not None})
                cols.append(dict(table=table,column=column,json_types=types,non_null_rows=sum(r.get(column) is not None for r in rows),csv_encoding="JSON for list/dict; blank for null",meaning="Source field retained literally; see table definition and source notes."))
        csvwrite(self.out/"audits/column_catalog.csv",cols)

    def run(self):
        self.geography();self.tables();self.audits();self.kml();self.geospatial();self.docs()
        print(json.dumps(self.counts,ensure_ascii=False,indent=2))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--input",type=Path,default=ROOT/"data/canonical.json");parser.add_argument("--output",type=Path,default=ROOT/"output")
    args=parser.parse_args();Build(json.loads(args.input.read_text()),args.output).run()
