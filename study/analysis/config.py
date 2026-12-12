"""Shared configuration for the Tijuana metropolitan transit gap study.

All paths are relative to the repository root so that the pipeline is portable
across macOS, Linux and Windows. Every tunable constant used by an algorithm is
declared here (or in ``assumptions.json``) so that results are reproducible and
the sensitivity analysis can vary them explicitly.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STUDY = ROOT / "study"
RAW = STUDY / "data" / "raw"
PROC = STUDY / "data" / "processed"
RESULTS = STUDY / "results"
FIGS = STUDY / "figures"
RESEARCH = STUDY / "research"
for _p in (PROC, RESULTS, FIGS):
    _p.mkdir(parents=True, exist_ok=True)

# Study area: the three municipalities of the Tijuana metropolitan zone
# (CONAPO/INEGI/SEDATU "Zona Metropolitana de Tijuana", 2020 delimitation).
STATE = "02"
MUNICIPALITIES = {"003": "Tecate", "004": "Tijuana", "005": "Playas de Rosarito"}
# Bounding box used to clip OpenStreetMap (lon/lat, WGS84).
BBOX = (-117.16, 32.05, -116.40, 32.72)

# Metric working CRS: UTM zone 11N (WGS84). Distances are in meters.
CRS_METRIC = "EPSG:32611"
CRS_WGS84 = "EPSG:4326"

# Hexagonal analysis grid resolution (H3). Resolution 8 ~ 0.74 km^2 cells,
# appropriate for a walk-access/OD model of a 2.2 M-person region.
H3_RES = 8

SEED = 20261211


def load_assumptions() -> dict:
    return json.loads((STUDY / "analysis" / "assumptions.json").read_text())


def save_json(obj, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, default=float), encoding="utf-8")
