# Tijuana Metropolitan Transit Gap Study

A pre-registered, reproducible study of public transport in Tijuana, Playas de Rosarito and Tecate (Baja California, Mexico). It covers how the concession-based, hail-anywhere network actually serves 2.1 million people, where it fails them, and which algorithmically generated expansions are worth their probabilistic 30-year cost.

| Deliverable | Where |
|---|---|
| Paper (US English, written for a U.S. planning audience) | [`paper/main.pdf`](paper/main.pdf) (source: `paper/main.tex`) |
| Desktop atlas (macOS, Linux, Windows; offline) | [`../app/`](../app/): `npm install && npm start`, or the packaged builds in `app/dist/` |
| Pre-analysis plan (registered before H3–H8 were tested) | [`PREANALYSIS_PLAN.md`](PREANALYSIS_PLAN.md) |
| Model iteration and validation log | [`MODEL_ITERATIONS.md`](MODEL_ITERATIONS.md) |
| Field dossier: what riding transit here is actually like (193 confidence-tagged facts) | [`research/field_dossier_tijuana.md`](research/field_dossier_tijuana.md) |
| Planning and governance context (152 facts) | [`research/planning_context.md`](research/planning_context.md) |
| Cost library (69 parameters, 92 references, 2026 MXN) | [`research/cost_benchmarks.md`](research/cost_benchmarks.md), [`research/cost_parameters.json`](research/cost_parameters.json) |
| Every assumption, with its source | [`analysis/assumptions.json`](analysis/assumptions.json) |
| Machine-readable results | [`results/`](results/) |
| Figures (PDF + PNG) | [`figures/`](figures/) |

## Design in brief

* **Bounded supply.** Fewer than half of the official routes have any open geometry, and there is no GTFS feed. Every result is therefore computed on a *documented-only* network (L) and on L *plus imputed hail-anywhere service on every named arterial without a documented route* (U). A result is reported as robust only when both agree.
* **Terrain-aware walking.** Tobler's hiking function on the Copernicus 30 m DEM.
* **Frequency-based, hail-anywhere transit.** Boarding every 250 m; half-headway waits; each fare converted to minutes, because there is no fare integration.
* **Two-segment gravity model.** Calibrated to census commute times. Validated against the census time distribution and observed corridor ridership; one validation test fails, as recorded in the iteration log.
* **Five strictly algorithmic candidate generators.** G1 trunk corridors, G2 coverage feeders, G3 aerial cable, G4 Tijuana–Tecate rail, G5 fare integration. Each candidate is re-evaluated on the full network under both bounds.
* **10,000-draw Monte Carlo life-cycle cost model.** Mexican unit costs, the SHCP 10% discount rate, optimism-bias uplifts and reference-class forecast-error factors. Portfolios are chosen by integer programming at P80 budgets of MXN 1, 3 and 6 billion.

## Reproduce

```bash
python3.11 -m venv .venv && .venv/bin/pip install -r study/requirements.txt
python scripts/assemble.py                 # builds data/canonical.json (route evidence inventory)
bash study/analysis/s00_fetch_data.sh      # ~5 GB of public raw data; needs curl, unzip, osmium-tool
.venv/bin/python study/run_all.py          # full pipeline, paper and app data (about 3–4 h on 8 cores)
cd app && npm install && npm run dist:all  # packaged desktop builds in app/dist/
```

| Step | Script | Output |
|---|---|---|
| 1 | `s01_zones.py` | Census tracts and blocks, DENUE jobs, CONAPO marginalization |
| 2 | `s02_commute.py` | Commute mode and time with Rao–Wu bootstrap CIs |
| 3 | `s03_staff_transport.py` | H1: national test of the census "school transport" category |
| 4 | `s04_street_graph.py` | Street graph with terrain-aware walking and calibrated driving |
| 5 | `s05_supply.py` | Documented supply; completeness vs. official counts |
| 6 | `s06_access.py` | Accessibility under L and U |
| 7 | `s07_demand.py` | Demand model, assignment, H6 validation |
| 8 | `s08_candidates.py` | Candidate generators G1–G5 |
| 9 | `s09_evaluate.py` | Network evaluation of every candidate |
| 10 | `s10_hypotheses.py` | H3, H4, H5, H8 |
| 11 | `s11_appraisal.py`, `s11b_joint.py` | Monte Carlo appraisal, H7, portfolios, joint evaluation |
| 12–13 | `s12_export_layers.py`, `s13_export_app.py` | Desktop atlas data |
| 14–15 | `s14_figures.py`, `s15_paper_numbers.py` | Figures; every number in the paper |
| 16 | `s16_sensitivity.py` | One-at-a-time sensitivity |

## Data sources

All public: INEGI Census 2020 (block and tract tabulations, long-form microdata for all 32 states), Marco Geoestadístico 2020, DENUE 11/2026; CONAPO Urban Marginalization Index 2020; OpenStreetMap (Geofabrik, December 11, 2026); Copernicus GLO-30; Natural Earth; this repository's route evidence inventory; official plans (IMPLAN PIMUS 2019, PDUCPT 2025–2040); and IMOS, WRI México and press sources collected in the research dossiers. Moovit's route index refused automated access (HTTP 403) and was not used.

## Honest limitations

See the paper's limitations section and `MODEL_ITERATIONS.md`. The most important ones:
* Absolute ridership forecasts are **not** validated: Corredor Agua Caliente is under-predicted by about a factor of four.
* The demand model covers work trips only.
* Unit costs are benchmarks, not site engineering estimates.
