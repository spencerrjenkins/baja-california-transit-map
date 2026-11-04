#!/usr/bin/env python3
"""Stage reproducibility inputs and create the downloadable research ZIP.

Only explicitly selected deliverables are copied. Proprietary/raw research
caches, browser profiles and the virtual environment are never packaged.
"""
import hashlib
import json
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"output"


def copy_tree(source,destination):
    if source.exists():shutil.copytree(source,destination,dirs_exist_ok=True,ignore=shutil.ignore_patterns("__pycache__",".DS_Store","*.pyc"))


def stage():
    copy_tree(ROOT/"scripts",OUT/"scripts")
    copy_tree(ROOT/"tests",OUT/"tests")
    copy_tree(ROOT/"docs",OUT/"docs")
    copy_tree(ROOT/"research/schema",OUT/"research/schema")
    for name in ["requirements.txt","requirements.lock.txt","RESEARCH_CHECKPOINT.md"]:
        shutil.copyfile(ROOT/name,OUT/name)
    # Official feed extracts with explicit producer redistribution terms.
    feeds=OUT/"sources/input_feeds";feeds.mkdir(parents=True,exist_ok=True)
    for provider in ["mts","ivt"]:
        name=provider+"_official_input_feed_extract.zip"
        shutil.copyfile(ROOT/"research/through_services/feed_extracts"/name,feeds/name)
    # YCAT facts/provenance are retained; its raw feed is not bundled because
    # no explicit redistribution permission was located.
    ycat=feeds/"ycat_official_input_feed_extract.zip"
    if ycat.exists():ycat.unlink()
    copy_tree(ROOT/"research/through_services/validation",OUT/"validation/gtfs")
    extra=ROOT/"research/through_services/VALIDATION_SUMMARY.json"
    if extra.exists():shutil.copyfile(extra,OUT/"validation/gtfs/VALIDATION_SUMMARY.json")
    rights=ROOT/"research/through_services/FEED_RIGHTS.md"
    if rights.exists():shutil.copyfile(rights,OUT/"sources/FEED_RIGHTS.md")
    for name in ["PASSENGER_SCENARIOS.md","PASSENGER_SCENARIOS.json","PASSENGER_SCENARIOS.csv"]:
        source=ROOT/"research/through_services"/name
        if source.exists():shutil.copyfile(source,OUT/"audits"/name)
    if (ROOT/"research/through_services/PASSENGER_SCENARIOS.json").exists():
        refreshed=ROOT/"research/expansion_south/audit_expansion_scenarios.py"
        if refreshed.exists():subprocess.run([sys.executable,str(refreshed)],check=True,capture_output=True)
        subprocess.run([sys.executable,str(ROOT/"scripts/audit_local_scenarios.py")],check=True,capture_output=True)
    for part in ["municipal_gis","local_networks","through_services","expansion_core","expansion_tijuana","expansion_intercity","expansion_south","continuation_core","continuation_north","continuation_south","safety_map_review","continuation_airport_ground"]:
        folder=OUT/"research/checkpoints"/part;folder.mkdir(parents=True,exist_ok=True)
        for filename in ["bundle.json","RESEARCH_SUMMARY.md","VALIDATION_SUMMARY.json","validation.json","crs_validation.json","core_review.json","FEED_RIGHTS.md","CHECKPOINT.md","enruta_summary.json","odm_summary.json","summary.json","ensenada_stop_alignment.json","independent_alignment_review.json","alignment_updates.json","osm_extract_manifest.json","expanded_scenarios.json","expanded_scenarios.md","INDEPENDENT_REVIEW.md","PASSENGER_SCENARIOS.json","PASSENGER_SCENARIOS.md","PASSENGER_SCENARIOS.csv","collection_metrics.json","road_spacing_audit.json","dated_query_index.json","odm_query_index.json","clickbus_query_index.json","clickbus_summary.json","dated_regional_geometry_audit.json","cross_zone_clock_audit.json","odm_clock_conflicts.json","geometry_attachment_audit.json","odm_geometry_audit.json","terminal_conflicts.json","clickbus_terminal_audit.json","clickbus_conflicts.json","clickbus_exclusions.json","excluded_exploratory_queries.json","final_independent_review.json","final_independent_review.md"]:
            source=ROOT/"research"/part/filename
            if source.exists():shutil.copyfile(source,folder/filename)
        for filename in ["abc_corridor_updates.json","georeference_audit.json","tecate_digitization_pixels.json","tecate_digitized_alignment.json","amarillos_map_facts.json","suburbaja_image_retrieval_audit.json","claim_reconciliation.json","CLAIM_RECONCILIATION.md","enruta_mode_audit.json","rosarito_itineraries.json","rosarito_reconstruction_summary.json","comunder_procurement_reconciliation.json","colef_geometry_audit.json","taxi_rank_facts.json","facility_summary.json","independent_review.json","independent_review.md","baseline_summary.json","costa_offer_facts.json","seller_query_index.json","seller_place_query_index.json","costa_display_check.json","aguila_access_check.json","sq_approach_patterns.json","sq_terminal_approach_audit.json","airport_provider_facts.json","directory_reconciliation.json","fare_facts.json"]:
            source=ROOT/"research"/part/filename
            if source.exists():shutil.copyfile(source,folder/filename)
        for source in (ROOT/"research"/part).glob("*.py"):shutil.copyfile(source,folder/source.name)
        copy_tree(ROOT/"research"/part/"scripts",folder/"scripts")
        if part=='continuation_airport_ground':
            for filename in ['provider_facts.json','taxigap_tariff_facts.json']:
                source=ROOT/'research'/part/filename
                if source.exists():shutil.copyfile(source,folder/filename)
    for filename,target in [("CLAIM_RECONCILIATION.md","SAFETY_MAP_CLAIM_RECONCILIATION.md"),("claim_reconciliation.json","SAFETY_MAP_CLAIM_RECONCILIATION.json"),("CHECKPOINT.md","SAFETY_MAP_CHECKPOINT.md")]:
        source=ROOT/"research/safety_map_review"/filename
        if source.exists():shutil.copyfile(source,OUT/"audits"/target)
    for part,label in [("continuation_core","CORE_CONTINUATION"),("continuation_south","SOUTH_CONTINUATION")]:
        for filename,extension in [("independent_review.md","md"),("independent_review.json","json"),("INDEPENDENT_REVIEW.md","md")]:
            source=ROOT/"research"/part/filename
            if source.exists():shutil.copyfile(source,OUT/"audits"/(label+"_INDEPENDENT_REVIEW."+extension))
    # Include the factual core bundle, not its raw booking/API/source cache.
    core=OUT/"research/checkpoints/core";core.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(ROOT/"research/core/bundle.json",core/"bundle.json")
    (feeds/"README.md").write_text("# Official input feed extracts\n\nMTS and IVT extracts preserve original agency IDs and source stop times for the relevant border feeder subset. Producer reuse terms are recorded in the source ledger. Current canonical GTFS Validator v8.0.1 reports are in `validation/gtfs/` at the package root: zero errors, original-source warnings retained. These are imported official inputs, not reconstructed statewide GTFS or a realtime service.\n\nYCAT's raw extract is withheld because no explicit redistribution license was located. Retrieve the producer feed using the URL and checksum in `tables/sources.csv`; the attributed normalized records and validation report remain available. No logo or browser/account data is bundled.\n",encoding="utf-8")


def package():
    stage()
    excluded={"Baja_California_Transporte_Publico.zip","checksums.sha256","release_manifest.json"}
    files=sorted(p for p in OUT.rglob("*") if p.is_file() and p.name not in excluded and "__pycache__" not in p.parts and p.name!=".DS_Store")
    manifest=[dict(path=str(p.relative_to(OUT)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in files]
    metadata=json.loads((OUT/'data/canonical.json').read_text())['metadata']
    (OUT/"release_manifest.json").write_text(json.dumps(dict(cutoff=metadata['cutoff'],version=metadata['version'],exhaustive=False,files=manifest),ensure_ascii=False,indent=2),encoding="utf-8")
    (OUT/"checksums.sha256").write_text("\n".join(f"{r['sha256']}  {r['path']}" for r in manifest)+"\n",encoding="utf-8")
    files.extend([OUT/"release_manifest.json",OUT/"checksums.sha256"])
    target=OUT/"Baja_California_Transporte_Publico.zip"
    with zipfile.ZipFile(target,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=6) as archive:
        for file in sorted(files):archive.write(file,file.relative_to(OUT))
    with zipfile.ZipFile(target) as archive:
        failure=archive.testzip()
        if failure:raise ValueError("Invalid ZIP member: "+failure)
    print(json.dumps(dict(zip=str(target),bytes=target.stat().st_size,files=len(files),sha256=hashlib.sha256(target.read_bytes()).hexdigest()),indent=2))


if __name__=="__main__":package()
