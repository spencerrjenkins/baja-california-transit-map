#!/usr/bin/env python3
"""Integration check: rebuild and validate only the extracted release inputs."""
import hashlib
import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def run(archive):
    start=time.perf_counter()
    report=dict(status="running",tested_candidate_archive_sha256=digest(archive),private_research_cache_available=False,network_allowed=False,checks=[])
    with tempfile.TemporaryDirectory(prefix="bc_transit_release_") as temporary:
        release=Path(temporary)/"release";release.mkdir();rebuilt=Path(temporary)/"rebuilt"
        with zipfile.ZipFile(archive) as z:
            for name in z.namelist():
                parts=Path(name).parts
                if Path(name).is_absolute() or ".." in parts:raise ValueError("Unsafe archive path")
            z.extractall(release)
        assert not (release/"research/core/inegi_geo.json").exists()
        assert not (release/"research/core/cache").exists()
        assert not (release/"sources/input_feeds/ycat_official_input_feed_extract.zip").exists()
        environment=dict(os.environ,HTTPS_PROXY="http://127.0.0.1:9",HTTP_PROXY="http://127.0.0.1:9",ALL_PROXY="http://127.0.0.1:9",NO_PROXY="")
        # Block Python socket connections as well as proxy-mediated requests.
        wrapper="import runpy,sys,socket; socket.socket.connect=lambda *args,**kwargs: (_ for _ in ()).throw(RuntimeError('Network disabled for offline rebuild')); sys.argv=sys.argv[1:]; runpy.run_path(sys.argv[0],run_name='__main__')"
        # Reconcile the packaged immutable base bundles plus explicit expansion
        # patches before export; this must reproduce the supplied canonical file.
        expected_canonical=digest(release/"data/canonical.json")
        assembled=subprocess.run([sys.executable,"-c",wrapper,str(release/"scripts/assemble.py")],cwd=release,env=environment,text=True,capture_output=True,timeout=120)
        if assembled.returncode:raise RuntimeError(assembled.stdout+assembled.stderr)
        if digest(release/"data/canonical.json")!=expected_canonical:raise AssertionError("Packaged checkpoints do not reproduce canonical data")
        report["checks"].append(dict(command="assemble.py",exit_code=0,canonical_sha256_matches=True))
        commands=[
            [sys.executable,"-c",wrapper,str(release/"scripts/build.py"),"--output",str(rebuilt)],
            [sys.executable,"-c",wrapper,str(release/"scripts/validate_delivery.py"),"--canonical",str(release/"data/canonical.json"),"--output",str(rebuilt),"--schema-dir",str(release/"research/schema")],
        ]
        for command in commands:
            result=subprocess.run(command,cwd=release,env=environment,text=True,capture_output=True,timeout=120)
            report["checks"].append(dict(command=Path(command[3]).name,exit_code=result.returncode,stderr=result.stderr[-1500:]))
            if result.returncode:raise RuntimeError(result.stdout+result.stderr)
        # Regenerate the passenger audit through packaged checkpoint fallbacks,
        # including the dated scenario revisions, without private caches.
        for script in [release/'research/checkpoints/expansion_south/audit_expansion_scenarios.py',release/'scripts/audit_local_scenarios.py']:
            result=subprocess.run([sys.executable,'-c',wrapper,str(script)],cwd=release,env=environment,text=True,capture_output=True,timeout=120)
            report['checks'].append(dict(command=script.name,exit_code=result.returncode))
            if result.returncode:raise RuntimeError(result.stdout+result.stderr)
        scenario_expected=json.loads((release/'audits/PASSENGER_SCENARIOS.json').read_text())
        scenario_actual=json.loads((release/'output/audits/PASSENGER_SCENARIOS.json').read_text())
        if scenario_expected['scenarios']!=scenario_actual['scenarios']:raise AssertionError('Packaged scenario regeneration changed passenger facts')
        if scenario_actual['metadata']['reference_validation_errors']:raise AssertionError('Rebuilt scenarios contain invalid references')
        report['checks'].append(dict(command='passenger_scenario_reproduction',scenario_rows=len(scenario_actual['scenarios']),facts_match=True,reference_errors=0))
        names=["Baja_California_Transporte_Publico.kml","route_patterns.geojson","located_stops.geojson","reference_geography.geojson"]
        for name in names:
            same=digest(release/name)==digest(rebuilt/name)
            report["checks"].append(dict(file=name,sha256=digest(release/name),sha256_matches=same))
            if not same:raise AssertionError("Non-deterministic rebuild: "+name)
        expected=json.loads((release/"summary.json").read_text());actual=json.loads((rebuilt/"summary.json").read_text())
        if expected!=actual:raise AssertionError("Summary counts changed on clean rebuild")
        validation=json.loads((rebuilt/"validation.json").read_text())
        if validation["errors"]:raise AssertionError("Clean rebuilt artifacts failed validation")
        report.update(status="passed",elapsed_seconds=round(time.perf_counter()-start,3),canonical_sha256=digest(release/"data/canonical.json"),rebuilt_validation_errors=0,rebuilt_validation_warnings=len(validation["warnings"]),summary_matches=True,notes="Existing installed Python dependencies were used. Build and validation had no private raw inputs; Python socket connections and proxies were blocked. GeoPackage equivalence is validated by geometry/table identities, not byte hashes containing creation timestamps.")
    target=ROOT/"output/offline_rebuild.json";target.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(report,indent=2))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive",type=Path,default=ROOT/"output/Baja_California_Transporte_Publico.zip")
    run(parser.parse_args().archive)
