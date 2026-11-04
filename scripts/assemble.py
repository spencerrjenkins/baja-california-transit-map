#!/usr/bin/env python3
"""Reconcile independent research bundles without overwriting source inputs."""
import argparse
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
KEYS={"patterns":"route_patterns","schedules":"departures_or_frequency_bands",
      "travel_times":"travel_time_estimates","gaps":"gaps_and_conflicts","coverage":"source_coverage_observations"}
TABLES=["operators","routes","route_patterns","stops","pattern_stops","service_calendars",
        "calendar_exceptions","departures_or_frequency_bands","stop_times","travel_time_estimates",
        "fares","transfers","crossings","sources","field_evidence","gaps_and_conflicts",
        "source_coverage_observations","exclusions","reconciliation","booking_queries",
        "published_stop_time_lists","inventory_leads","border_wait_snapshots","discovery_log","validation","source_route_records","research_revisions"]


def aslist(value):
    if value is None:return []
    return value if isinstance(value,list) else [value]


def normalize_date(value):
    if isinstance(value,str) and re.fullmatch(r"\d{8}",value):return value[:4]+"-"+value[4:6]+"-"+value[6:]
    return value


def assemble():
    data={k:[] for k in TABLES}
    for part in ["core","municipal_gis","local_networks","through_services"]:
        path=ROOT/"research"/part/"bundle.json"
        if not path.exists():path=ROOT/"research/checkpoints"/part/"bundle.json"
        if not path.exists():raise SystemExit(f"Missing completed checkpoint {path}")
        bundle=json.loads(path.read_text())
        for key,rows in bundle.items():
            key=KEYS.get(key,key)
            if key not in data or not isinstance(rows,list):continue
            for row in rows:
                if not isinstance(row,dict):continue
                row=dict(row)
                row["research_bundle"]=part
                for field in ["start_date","end_date","date","service_date"]:
                    if field in row:row[field]=normalize_date(row[field])
                if key=="border_wait_snapshots" and isinstance(row.get("date"),str) and re.fullmatch(r"\d{1,2}/\d{1,2}/\d{4}",row["date"]):
                    month,day,year=map(int,row["date"].split("/"));row["source_date_original"]=row["date"];row["date"]=f"{year:04}-{month:02}-{day:02}"
                for field in ["source_ids","municipalities","related_municipalities","external_jurisdictions"]:
                    if field in row:row[field]=aslist(row[field])
                if "id" not in row:
                    row["id"]=part+"_"+key+"_"+hashlib.sha256(json.dumps(row,sort_keys=True).encode()).hexdigest()[:15]
                data[key].append(row)
    for table,rows in data.items():
        unique={}
        for row in rows:
            if row["id"] in unique and unique[row["id"]]!=row:
                raise ValueError(f"Conflicting duplicate ID in {table}: {row['id']}")
            unique[row["id"]]=row
        data[table]=list(unique.values())
    # Revisions are explicit patches against immutable source checkpoints.
    # Missing targets and conflicting new IDs fail rather than silently replacing
    # evidence. Arrays in a patch are intentional replacements; omitted fields
    # retain their previous values, and explicit null clears a field.
    batches=[(part,"bundle.json") for part in ["expansion_core","expansion_tijuana","expansion_intercity","expansion_south"]]+[("expansion_south","alignment_updates.json")]+[(part,"bundle.json") for part in ["continuation_core","continuation_north","continuation_south","safety_map_review"]]+[("continuation_north","abc_corridor_updates.json"),("continuation_airport_ground","bundle.json")]
    for part,filename in batches:
        batch_id=part+("_alignment" if filename=="alignment_updates.json" else "_"+Path(filename).stem if filename!="bundle.json" else "")
        path=ROOT/"research"/part/filename
        if not path.exists():path=ROOT/"research/checkpoints"/part/filename
        if not path.exists():continue
        bundle=json.loads(path.read_text())
        for key,rows in bundle.items():
            table=KEYS.get(key,key)
            if table not in data or not isinstance(rows,list):continue
            index={r["id"]:r for r in data[table]}
            for original in rows:
                row=dict(original)
                row.setdefault("research_bundle",part)
                if row["id"] in index:raise ValueError(f"Expansion new ID already exists in {table}: {row['id']}; use updates")
                data[table].append(row);index[row["id"]]=row
        for key,patches in bundle.get("updates",{}).items():
            table=KEYS.get(key,key)
            if table not in data:raise ValueError(f"Unknown revision table: {table}")
            index={r["id"]:r for r in data[table]}
            for revision_index,patch in enumerate(patches,1):
                rid=patch["id"]
                if rid not in index:raise ValueError(f"Revision target missing in {table}: {rid}")
                previous=dict(index[rid])
                index[rid].update(patch)
                index[rid].setdefault("revision_bundles",[]).append(part)
                changed=[k for k in patch if previous.get(k)!=patch[k]]
                data["research_revisions"].append(dict(id=f"revision_{batch_id}_{table}_{rid}_{revision_index}",entity_type=table,entity_id=rid,research_bundle=part,changed_fields=changed,previous_record_sha256=hashlib.sha256(json.dumps(previous,sort_keys=True).encode()).hexdigest(),notes="Original record remains in the immutable source checkpoint; patch is supplied with the expansion checkpoint."))
    # Source catalog + primary publication are evidence for the same route, not
    # extra families. Alias mapping is recorded in a separate reconciliation table.
    aliases={}
    routes={r["id"]:r for r in data["routes"]}
    # Primary Mexicali geometry supersedes matching undated Violeta profile.
    for r in data["routes"]:
        low=r["name"].lower()
        if "violeta" in low and r.get("research_bundle")=="municipal_gis":
            if "Mexicali" in r.get("municipalities",[]):
                target="core_violeta_mexicali2" if re.search(r"(?:2|ii)\b",low) else "core_violeta_mexicali1"
                if target in routes:aliases[r["id"]]=target
            elif "Ensenada" in r.get("municipalities",[]):aliases[r["id"]]="core_violeta_ensenada"
    # Other aliases are asserted by researcher reconciliation, not fuzzy text.
    for record in data["reconciliation"]:
        old=record.get("alias_route_id") or record.get("duplicate_route_id")
        target=record.get("canonical_route_id")
        if old in routes and target in routes and old!=target:aliases[old]=target
    # Catalog SITT is same current trunk family; feeder A405 remains independent
    # and uncertain. Catalog Violeta mappings only use explicit endpoint evidence.
    sitt=[r for r in data["routes"] if r.get("research_bundle")=="local_networks" and r.get("mode") in ["sitt","brt","trunk_bus"] and "catalog" not in r.get("notes","").lower()]
    for r in data["routes"]:
        if r.get("research_bundle")=="local_networks" and r["id"].startswith("tj_"):
            mode=r.get("mode","")
            if "violeta" in r["name"].lower():
                low=r["name"].lower()
                if "rosarito" in low:aliases[r["id"]]="core_violeta_rosarito"
                elif "tijuana" in low or r.get("municipalities")==["Tijuana"]:
                    if "refugio" in low or "pradera" in low or re.search(r"\b2\b",low):aliases[r["id"]]="core_violeta_tijuana2"
                    elif "centro" in low and ("presa" in low or "agual" in low or "caliente" in low):aliases[r["id"]]="core_violeta_tijuana1"
            if mode in ["sitt","brt","trunk_bus"] and sitt and r not in sitt:aliases[r["id"]]=sitt[0]["id"]
    for old,target in list(aliases.items()):
        if old==target or target not in routes:del aliases[old];continue
        data["source_route_records"].append(dict(id="source_record_"+old,canonical_route_id=target,source_route_id=old,original_route=routes[old],source_ids=routes[old].get("source_ids",[]),notes="Original source record retained losslessly after identity reconciliation; it is not another canonical route."))
        if old.startswith("mg_route_rutas_masivo26_") and "violeta" in routes[old]["name"].lower():
            routes[target]["authority_operator_id"]=routes[target]["operator_id"]
            routes[target]["operating_operator_id"]=routes[old]["operator_id"]
            routes[target]["operator_id"]=routes[old]["operator_id"]
            routes[target]["operating_operator_evidence_source_ids"]=routes[old].get("source_ids",[])
        routes[target].setdefault("aliases",[]).append(routes[old]["name"])
        routes[target]["source_ids"]=list(dict.fromkeys(aslist(routes[target].get("source_ids"))+aslist(routes[old].get("source_ids"))))
        routes[target].setdefault("merged_source_route_ids",[]).append(old)
        data["reconciliation"].append(dict(id="merge_"+old,alias_route_id=old,canonical_route_id=target,disposition="same_service_different_publications",reason="Explicit route identity/municipality corroboration; patterns retain source-specific currentness."))
    data["routes"]=[r for r in data["routes"] if r["id"] not in aliases]
    for table,rows in data.items():
        for row in rows:
            if row.get("route_id") in aliases:row["route_id"]=aliases[row["route_id"]]
            if row.get("entity_id") in aliases:row["entity_id"]=aliases[row["entity_id"]]
            if row.get("canonical_route_id") in aliases:row["canonical_route_id"]=aliases[row["canonical_route_id"]]
    # Expand embedded stop order while retaining the original attributes.
    psids={r["id"] for r in data["pattern_stops"]}
    for pattern in data["route_patterns"]:
        embedded=pattern.get("stops")
        if isinstance(embedded,list) and embedded and isinstance(embedded[0],dict):
            for i,stop in enumerate(embedded,1):
                row=dict(stop,id=pattern["id"]+"_embedded_stop_"+str(i),pattern_id=pattern["id"],source_ids=pattern.get("source_ids",[]))
                row.setdefault("stop_sequence",row.get("sequence",i))
                if row["id"] not in psids:data["pattern_stops"].append(row);psids.add(row["id"])
        elif pattern.get("stop_ids") and not any(r.get("pattern_id")==pattern["id"] for r in data["pattern_stops"]):
            for i,stopid in enumerate(pattern["stop_ids"],1):
                data["pattern_stops"].append(dict(id=pattern["id"]+"_ordered_"+str(i),pattern_id=pattern["id"],stop_id=stopid,stop_sequence=i,source_ids=pattern.get("source_ids",[]),notes="Published stop order; stopping/boarding restrictions remain source-specific."))
    for r in data["pattern_stops"]:
        r.setdefault("stop_sequence",r.get("sequence"))
    for stop in data["stops"]:
        if stop["id"].startswith(("ts_mts_","ts_ivt_","ts_ycat_")):
            stop["timezone_basis"]="agency_schedule_clock"
        if stop["id"]=="ts_ycat_stop_509":
            stop["geographic_timezone"]="America/Los_Angeles"
            stop["notes"]+=" The feed's clock is America/Phoenix, although Andrade is in California. Convert by service date; do not interpret Arizona-clock departures as California local time."
    # Preserve explicitly published transfer requirements even when no legal
    # walking geometry or measured interchange time has been established.
    for route in data["routes"]:
        if "omex" in route["id"].lower() and "phoenix" in (route["name"]+route.get("notes","")).lower():
            data["transfers"].append(dict(id="transfer_"+route["id"]+"_el_monte",route_id=route["id"],transfer_type="compulsory_vehicle_change",interchange_name="El Monte",from_stop_id=None,to_stop_id=None,walk_minutes=None,minimum_transfer_minutes=None,guaranteed=None,geometry=None,source_ids=route.get("source_ids",[]),notes="Provider explicitly requires changing vehicles at El Monte. Exact bay, interchange time, ticket protection and path are unverified; no distance-only transfer inferred."))
    cbx=next((c for c in data["crossings"] if "Cross Border Xpress" in c.get("name","")),None)
    if cbx:
        data["transfers"].append(dict(id="transfer_cbx_bus_restricted_bridge",transfer_type="restricted_pedestrian_bridge_separate_ticket",crossing_id=cbx["id"],from_stop_id=None,to_stop_id=None,walk_minutes=None,minimum_transfer_minutes=None,guaranteed=None,geometry=None,source_ids=cbx.get("source_ids",[]),eligibility=cbx.get("access_restrictions"),notes="US-side shuttle and CBX bridge are separate products; transfer requires eligible TIJ airline journey and bridge ticket. No walking track or duration established."))
    routeindex={r["id"]:r for r in data["routes"]}
    pindex={r["id"]:r for r in data["route_patterns"]}
    for pattern in data["route_patterns"]:
        r=routeindex[pattern["route_id"]]
        pattern.setdefault("geometry_class",r.get("geometry_class","unknown"))
        if not pattern.get("geometry"):pattern["geometry_class"]="unknown"
    # Foreign IDs remain exact; generate grouped evidence only from actual row
    # source references. Unknown facts are not promoted to sourced claims.
    sourceindex={s['id']:s for s in data['sources']}
    for table in ["routes","route_patterns","stops","departures_or_frequency_bands","fares","travel_time_estimates","crossings"]:
        for row in data[table]:
            row.setdefault("source_ids",[])
            if not row["source_ids"] and row.get("pattern_id") in pindex:row["source_ids"]=pindex[row["pattern_id"]].get("source_ids",[])
            if row["source_ids"]:
                retrievals={sid:sourceindex.get(sid,{}).get('retrieved_at') for sid in row['source_ids']}
                data["field_evidence"].append(dict(id="assembled_evidence_"+table+"_"+row["id"],entity_type=table,entity_id=row["id"],field_group="non-null source-derived attributes; interpretation and confidence retained on row",source_ids=row["source_ids"],evidence_type=row.get("evidence_type","published_source"),locator=row.get("source_feature_id",row.get("source_route_id",row.get("source_id"))),interpretation=row.get("notes"),source_retrieval_dates=retrievals,retrieved_at=max((v for v in retrievals.values() if v),default=None)))
    data["metadata"]={"title":"Baja California passenger transport evidence inventory","cutoff":"2026-11-03","initial_research_cutoff":"2026-11-01","previous_release_cutoff":"2026-11-02","service_window_basis":"Original commissioned November1–28 audit retained for comparison; continuation queries retain their exact dates, including supplemental November29. Complete rolling28-day coverage is not established.","cutoff_timezone":"America/Los_Angeles","window_start":"2026-11-01","window_end":"2026-11-28","continuation_target_window_start":"2026-11-03","continuation_target_window_end":"2026-11-30","seasonal_horizon_end":"2027-11-01","exhaustive":False,"version":"2026.11.03-research.3","revision_date":"2026-11-03","observed_operations":False,"limitations":"Public-source research inventory; current operating roster and complete28-day timetables not established. See coverage/gaps; no blanket open-data license.","null_convention":"JSON null / blank CSV means unknown or not supplied; not zero. Empty arrays mean no linked records discovered, not proven no service.","route_aliases":aliases}
    (ROOT/"data").mkdir(exist_ok=True)
    target=ROOT/"data/canonical.json"
    target.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({k:len(v) for k,v in data.items() if isinstance(v,list)},indent=2))


if __name__=="__main__":assemble()
