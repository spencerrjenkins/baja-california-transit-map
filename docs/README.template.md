# Baja California passenger transport evidence inventory

**Research cutoff:** November 2, 2026, in America/Los_Angeles (initial research November 1). **Original service audit window retained for this revision:** November 1–28, 2026, inclusive. **Seasonal research horizon:** November 1, 2027. **Expanded research revision:** November 2, 2026; the original service window is retained.

This delivery contains **{route_inventory_records} route inventory records assembled from public sources**. It is non-exhaustive. These records include historical services, source-specific variants, unresolved operator identities and services whose current operation has not been confirmed. They are not a count of distinct active route families. The statewide denominator is unknown; the dated report of 534 routes is a discovery benchmark, not a completeness denominator.

The map preserves known information when a route has no usable geometry or timetable. It does not invent missing routes, return directions, boarding points, fares, departures or accessibility. No field observations were made. Publication, a booking listing and a map line are separate kinds of evidence; none alone proves that a vehicle ran.

## Open the map

Open `Baja_California_Transporte_Publico.kmz` in Google Earth Pro. It contains `doc.kml` and local icons, so its core information works without network links or scripts. The standalone `Baja_California_Transporte_Publico.kml` uses the adjacent `assets/` directory; keep them together. Background imagery and clicked source links may require internet access.

Expand the numbered folders and a route's operator group. Select its **Info** entry or a direction/variant to read boarding information, schedules, fares, eligibility, geometry quality and sources. A route without coordinates remains selectable in the outline and in the tables. A locality name is not a terminal, and an airport reference point is not an entrance or bus boarding bay.

| Folder | Contents |
| --- | --- |
| 00 | Read me, legend, dates and evidence |
| 01 | Local buses and trunk/feeder services |
| 02 | Shared taxis, combis, calafias and colectivos |
| 03 | Rural, regional, intermunicipal and in-state intercity services |
| 04 | Interstate and international through-service records |
| 05 | Dedicated airport and border shuttles |
| 06 | Passenger boat and ferry inventory |
| 07 | Air connections, explicitly schematic |
| 08 | Passenger rail and excursions |
| 09 | Eligibility-based public services |
| 10 | On-demand and shared mobility inventory |
| 11 | Stops, terminals and crossing access |
| 12 | External feeder connections |
| 13 | Uncertain, suspended, historical and proposed services |
| 14 | INEGI reference geography |

Air, eligibility-based services, uncertain and historical records, reference boundaries and the dense stop subfolder generally start off. Some source-conflicting patterns are individually hidden. Turn these on deliberately; an empty-looking default layer does not mean no service exists. Each geometry has one canonical home, with secondary geographic memberships in the tables. Ordinary stop names appear on hover or selection; major terminals retain modest labels. This keeps the map readable when dense stops are enabled.

Other viewers may omit folder controls, HTML tables, local links or ExtendedData. Their behavior is not a substitute for a Google Earth Pro viewer test. Essential facts are embedded in the map; full long tables remain in the companion data.

## What the counts mean

There are **{source_vector_patterns} patterns with source-vector geometry**, **{schematic_patterns} schematic connection patterns**, and **{located_stops} located stop/reference records** out of **{stops_including_unlocated} named records**. A pattern is not a route family; a full out-and-return trace is not two independently verified directions. Source-vector geometry can still be old, coarse or operationally unconfirmed.

The **{schedule_rows_not_daily_departures} schedule rows are not a daily departure count**. They include trip templates, dated air offers, frequency bands, reported windows and preserved historical timetables. The inventory contains {routes_with_published_departures} route records with a retained published departure, {routes_with_frequency} with a headway field, {routes_with_duration} with duration information and {routes_with_fares} with a fare fact. These are data-availability flags, not proof of complete, current passenger information in both directions. Inspect each row's evidence, dates, calendar and status before using it.

All seven municipalities are represented. Counts below overlap for intermunicipal services and include unresolved or historical records.

| Municipality | Associated inventory records |
| --- | ---: |
| Tijuana | {counts_by_municipality_non_additive[Tijuana]} |
| Playas de Rosarito | {counts_by_municipality_non_additive[Playas de Rosarito]} |
| Tecate | {counts_by_municipality_non_additive[Tecate]} |
| Mexicali | {counts_by_municipality_non_additive[Mexicali]} |
| Ensenada | {counts_by_municipality_non_additive[Ensenada]} |
| San Quintín | {counts_by_municipality_non_additive[San Quintín]} |
| San Felipe | {counts_by_municipality_non_additive[San Felipe]} |

`summary.json` supplies counts by source mode and status. `audits/service_inventory.csv` distinguishes line geometry, linked points only and unlocated inventory. The municipality/mode/operator and boundary/operator/direction audits retain unknown denominators and specific gaps.

## Coverage and material limits

Mexicali includes official 2026 WFS route vectors, with inactive and older records kept distinct. Northern catalogs reveal many shared taxi and calafia services, but legal operators, duplicate families and current calendars remain incompletely reconciled. The expanded revision restores the public source coordinate facts from Pasajero and all twelve located Rutea MX routes, adds reconciled Ruta664 and Tijuana en Ruta patterns, and retains source-specific rights. Contemporary reported routes appear in their mode layers with currentness notes. Historical variants and source-conflicting traces start off. Southern rural and informal transport is a major outstanding area.

The school transport source identifies 44 COMUNDER routes. School-term applicability, missing 404/405 evening records and source time/coordinate conflicts require confirmation. Violeta sources have different ages and route definitions; unresolved overlaps do not establish additional active routes. Eligibility and wheelchair access must be checked for the actual service and boarding location.

Dated public coach booking searches now retain actual terminal pairs, operating company, source dates, arrival dates and quoted fares. Marketed origin–destination offers are distinguished from full vehicle runs; overlapping ODM offers are reconciled by the source run identifier. Highway reconstructions are explicitly approximate and retain missing extents.

External inventory includes useful California and Arizona feeder services, US-side CBX corridors, Mexican coach links to Sonora and more distant destinations, and air connection records reaching other Mexican states and China. Full advertised endpoints are retained where found; external shapes, intermediate jurisdictions, stopping patterns, directness and calendars often remain incomplete. MTS, IVT and YCAT feeders do not become buses crossing into Mexico. US-side CBX buses and the flight-restricted pedestrian bridge are separate services. Unknown legal walking paths are not drawn, and border waits are not vehicle running times.

Aéreo Servicio Guerrero's public booking endpoint was queried for 168 origin/destination/date combinations in the target window. The results contain **{unique_asg_dated_journeys} distinct dated flight identifiers**, with segment and through offers sometimes referring to the same aircraft journey. Zero online seats does not mean cancellation; an empty response does not prove no service. Ensenada, Cedros and Guerrero Negro booking codes are source identifiers, not assumed IATA codes. Guerrero Negro airport is physically north of parallel 28 in Baja California, while the town is in Baja California Sur. The source clock convention remains unresolved, so affected elapsed times are withheld. A flight identifier containing “TIJ” does not establish public boarding in Tijuana.

No active passenger boat, shared bike/scooter network or tourist train is asserted without operating evidence. Unresolved categories are not claims of statewide absence. La Paz–mainland ferries do not become Baja California departures. Meaningful freight, closed-service and private-operation exclusions are recorded separately.

Blank/null means unknown or not supplied, never a zero fare, wait, duration or headway. Office hours are not departure times. Historical Suburbaja pandemic-era clocks are preserved for audit and excluded from current timetable advice. COMUNDER time regressions remain conflicts rather than invented overnight trips. IANA time zones and service dates govern elapsed-time calculations, including the November 1 daylight-saving change. No generic-speed or private-car travel time is presented as measured transit running time.

## Files, evidence and validation

- `Baja_California_Transporte_Publico.kml` and `.kmz`: primary layered map.
- `Baja_California_Transporte_Publico.gpkg`: spatial layers and normalized attribute tables.
- `route_patterns.geojson`, `located_stops.geojson` and `reference_geography.geojson`: interoperable spatial exports; null geometry preserves unlocated pattern records.
- `data/canonical.json` and `tables/`: canonical facts and UTF-8 CSV tables. `DATA_DICTIONARY.md` explains relationships, evidence types, units and nulls.
- `tables/sources.csv`: the {source_count}-source ledger, with URLs, dates, locators, retrieval status, checksums where available and source-specific rights.
- `audits/`: service and geographic coverage audits, gaps, unlocated services and outstanding work. See `OUTSTANDING_WORK.md` and `tables/gaps_and_conflicts.csv` for the exact remaining work.
- `validation.json` and `validation.md`: actual check results and limitations. Generated previews, where included, visualize the delivered data; they are not operating observations.
- `sources/input_feeds/` and `validation/gtfs/`: provenance-preserving official GTFS subset extracts and their validator reports.
- `scripts/`, dependency files and build manifests: reproducible export and update tools.

Programmatic checks cover KML XML/schema conformance, unique IDs, styles, packaged assets, canonical relationships, coordinate plausibility, schedule quantities, CSV reimport and available Fiona/GDAL/SQLite imports. Read the report for actual passes, warnings, failures and unavailable drivers. Google Earth Pro was actually opened and navigated; separate viewer captures and findings identify the views inspected and limits. This review exposed missing Ensenada lines, hidden contemporary Tijuana routes, stop-label clutter and oversized sidebar snippets, which were corrected. QGIS GUI testing was not performed; no operational reliability is implied.

The official MTS, IVT and YCAT research input extracts were checked with the canonical GTFS validator **v8.0.1**, with **zero errors**. MTS and IVT extracts are included under their producer terms. YCAT's raw extract is withheld because explicit redistribution permission was not established; its attributed facts, producer URL/checksum and validation report remain. Warnings and informational notices are retained, including calendar and stop/shape issues. This validates those extracts, not an exhaustive Baja California GTFS network or every source claim. No reconstructed Mexican GTFS product or GTFS-Realtime feed is claimed.

## Rebuild and update

Use Python 3.11 and the locked dependencies. From the project or extracted delivery root:

```sh
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.lock.txt
.venv/bin/python scripts/build.py
.venv/bin/python scripts/validate_delivery.py
```

The build reads the canonical data and local reference inputs; it does not fetch live service data. Initial validation may download the official KML schemas if they are not cached. Source caches containing copyrighted HTML, PDFs and images are not distributed. Source URLs, locators, checksums and extraction/retrieval instructions support reacquisition where needed.

For an update, preserve the delivered canonical version, retrieve the relevant source again, record its actual dates and rights, reconcile changed identities and statuses, then rebuild and validate. `scripts/assemble.py` reassembles research checkpoints when those checkpoints are available. `scripts/research_asg.py` performs read-only booking searches for the configured window; it makes no booking. Changing the cutoff requires reviewing service calendars, exceptions, booking horizons, source versions and time zones, not merely replacing a date string.

Reference boundaries: **Fuente: INEGI. Marco Geoestadístico, diciembre de 2025.** The project transforms the source EPSG:6365 geometry to WGS84/EPSG:4326. These geo-statistical boundaries do not decide legal boundary disputes. INEGI does not endorse this compilation. Source rights remain distinct; see `ATTRIBUTION_AND_RIGHTS.md`.
