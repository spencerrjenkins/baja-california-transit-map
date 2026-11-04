# Baja California passenger transport evidence inventory

**Research cutoff:** November 3, 2026, in America/Los_Angeles; earlier November 1 and 2 research dates are preserved. **Original service audit window:** November 1–28, 2026, inclusive. **Continuation target:** November 3–30, 2026, with incomplete coverage; supplemental November 29 queries retain their exact dates. **Seasonal research horizon:** November 1, 2027. Neither audit window has complete service-by-service verification.

This delivery contains **{route_inventory_records} route inventory records assembled from public sources**. It is non-exhaustive. These records include historical services, source-specific variants, unresolved operator identities and services whose current operation has not been confirmed. They are not a count of distinct active route families. The statewide denominator is unknown; the dated report of 534 routes is a discovery benchmark, not a completeness denominator. Evidence is grouped under {operators_including_unresolved_identity_groups} operator or organization identity records, including unresolved groups rather than only verified legal companies.

The November 3 continuation addresses omissions found in the user’s safety map, adds northern and eligibility-based services, and corrects source identities and southern terminal access. The [59-claim safety-map review](audits/SAFETY_MAP_CLAIM_RECONCILIATION.md) distinguishes actual omissions from existing services, historical evidence and unresolved claims.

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

There are **{patterns_with_geometry} mapped patterns out of {route_patterns} retained pattern records**, including **{source_vector_patterns} with source-vector geometry** and **{schematic_patterns} schematic connections**, and **{located_stops} located stop/reference records** out of **{stops_including_unlocated} named records**. Other mapped patterns use explicitly labeled text reconstructions or approximate highway corridors. A pattern is not a route family; a full out-and-return trace is not two independently verified directions. Source-vector geometry can still be old, coarse or operationally unconfirmed.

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

Mexicali includes official 2026 WFS route vectors, with inactive and older records kept distinct. The November 2 expansion restored 121 Pasajero line parts and all twelve located Rutea MX paths, reviewed all 85 Ruta664 lines and all 33 public Tijuana en Ruta detail records, and retained source-specific rights. Northern catalogs reveal many shared taxi and calafia services, but legal operators, duplicate families and current calendars remain incompletely reconciled. Contemporary reported routes appear in their mode layers with currentness notes; historical variants and source-conflicting traces start off.

The November 3 northern pass adds **Los Amarillos’ twelve operator-listed Tecate families**, with two exact published circuits. The other ten families have no published route geometry. Ruta 13’s Villa del Campo–Andalucía source map is digitized as one pattern with two downtown branches whose directions remain unresolved. Neither a source circuit nor a digitized line establishes current operation, a timetable or an exact boarding bay. See the [northern checkpoint](research/checkpoints/continuation_north/CHECKPOINT.md).

The safety-map review corrects the **Azul y Blanco Playas Ruta 2 bus trace previously attached to a shared-taxi family**, preserving the original geometry and fare provenance. Whether the Pasajero taxi entry is misclassified or represents a distinct service remains unresolved. It also adds the omitted ordinary **ABC La Línea–Rosarito–Ensenada corridor** and La Línea terminal, southern Rosarito taxi identities, two historical CTM local taxi identities and EibyTaxi dispatch. ABC road geometry is limited to the supported MEX 1D section; terminal approaches and the Rosarito boarding spur remain undrawn. The 2024/2025 guide fares and windows remain historical. **32 partial historical Rosarito patterns** recover supported street sections for 14 existing bus families and two local taxi identities; they are not 32 new current route families. The 59-claim audit also rejects blanket absence claims about SITT and Valle de Guadalupe, qualifies A–E boarding references, and preserves the unidentified Centro–Central minibus as a lead. See the [safety-map checkpoint](audits/SAFETY_MAP_CHECKPOINT.md).

The restored Ensenada paths retain 4,983 original source vertices. Of 772 checked source stop–pattern associations, 770 lie within 30 metres of their linked path and two within 78 metres. The points are source-mapped boarding locations or endpoints, not field-verified stations or platforms. A separate 2018 official street-itinerary roster supports 53 partial historical reconstructions; it does not establish present operation. Source coordinates were not snapped to lines, and remaining alignment discrepancies elsewhere are explicitly annotated.

All **44 COMUNDER route records** now retain the semester 2026-2 eligibility and enrollment evidence. Ordinary student admission requires the published qualifications and approval; past enrollment windows do not establish November walk-up access. Violeta-specific admission remains separately qualified. The March 23, 2026 award establishes Transportes Bajabus for procurement package 1 only, not every current route or package 2; procurement prices are not passenger fares and the planned contract end is not a school calendar. Route 601’s operator text specifies **Friday 17:15 toward San Felipe and Sunday 17:15 toward Mexicali**, while the February tender specifies **17:00**. Both source versions are retained. Exact term dates, missing 404/405 evening details and source time/coordinate conflicts remain unresolved.

COLEF adds **five institutional/student families, ten published direction or stopping-pattern geometries and eleven timetable rows**. Staff, students and approved academic visitors are distinct from unrestricted public boarding. Current authorization, term dates, holidays, fares and accessibility remain unknown; Playas shapes are partial, and the Pensión departure has an unresolved homepage 08:30/detail 08:15 conflict. Violeta sources likewise have different ages and route definitions; unresolved overlaps do not establish additional active routes. San Quintín Amilpa Route 03 and Taxis del Pacífico–CEJUM records add source-qualified eligibility benefits, without treating restricted free travel as a universal fare.

The November 2 dated public coach pass executed **1,571 distinct search parameter sets**, with **1,605 initial-search attempts including retained failures and retries**. It recovered 2,020 Reservamos market offers, 4,240 ODM market offers and 3,872 ClickBus single-part offer records. These are attributed seller records and overlapping segments, not independent buses. The 287 exact ClickBus matches to existing TUFESA provider/date/clock records retain their existing journey identities. TAP is the search entry for the recovered Ómnibus de México services, not their substituted operating company.

The coach tables preserve terminal pairs, operating company, actual queried service dates, explicit arrival dates and quoted segment fares. ODM offers form 208 source journey groups only where carrier/template and an exact terminal event agree; one source date field alone is not a daily vehicle identifier. These groups support seven full advertised corridor families, including Ciudad de México, while unresolved terminal and final geometry extents remain explicit. The November 2 reconstruction pass produced **215 approximate coach direction geometries** following source-supported itineraries on directed OSM roads; exact operator turns remain unverified. Drawn spacing is at most 2 km and simplification deviation at most 15 m in EPSG:3857, which describes rendering against the road reference, not bus-path accuracy. Full 28-day, holiday, seasonal and complete operating-network coverage is not established by the representative searches.

The southern continuation executed **111 of 132 planned Reservamos queries**: twelve positive listings, 97 empty responses, one HTTP error and one publisher rate-limit stop. The remaining 21 parameters were not executed after that stop. Costa de Oro supplies **two Tijuana markets, Oaxaca and Puebla, with twelve listings** on November 3, 7, 8, 9, 16 and 29: a reported 13:00 departure and public seller total of 3,616 MXN. Impossible or implausible source arrival/duration values are preserved as raw evidence but withheld from normalized passenger times. Potentially cached availability does not establish live seats, daily recurrence, a verified highway itinerary or two distinct full buses. The San Quintín terminal correction adds only independently directed, approximate MEX 1 approach sections; unsupported final frontage remains undrawn. Southern rural and informal coverage remains a major gap. See the [southern checkpoint](research/checkpoints/continuation_south/CHECKPOINT.md).

A bounded airport-ground pass adds **seven provider identities from 24 sources**, with unknown line geometry. TaxiGAP’s ten undated tariff images yield **73 grouped fare facts preserving 184 source destination rows and 706 vehicle-column amounts**. The printed `$` does not establish ISO currency; effective date and billing unit are also unknown. Amounts are not converted into MXN, USD, per-person fares or current quotes. Provider directory hours are business/counter hours, not departures. Existing airport coordinates remain aerodrome references, not ranks, counters or loading curbs; no new points or service polygons are invented. Duplicate-provider relationships, exact loading and cross-border arrangements remain qualified. See the [airport-ground checkpoint](research/checkpoints/continuation_airport_ground/CHECKPOINT.md).

External inventory includes useful California and Arizona feeder services, US-side CBX corridors, Mexican coach links to Sonora and more distant destinations, and air connection records reaching other Mexican states and China. Full advertised endpoints are retained where found; external shapes, intermediate jurisdictions, stopping patterns, directness and calendars often remain incomplete. MTS, IVT and YCAT feeders do not become buses crossing into Mexico. US-side CBX buses and the flight-restricted pedestrian bridge are separate services. Unknown legal walking paths are not drawn, and border waits are not vehicle running times.

Aéreo Servicio Guerrero's public booking endpoint was queried for 168 origin/destination/date combinations in the target window. The results contain **{unique_asg_dated_journeys} distinct dated flight identifiers**, with segment and through offers sometimes referring to the same aircraft journey. Zero online seats does not mean cancellation; an empty response does not prove no service. Ensenada, Cedros and Guerrero Negro booking codes are source identifiers, not assumed IATA codes. Guerrero Negro airport is physically north of parallel 28 in Baja California, while the town is in Baja California Sur. The source clock convention remains unresolved, so affected elapsed times are withheld. A flight identifier containing “TIJ” does not establish public boarding in Tijuana.

No active passenger boat, shared bike/scooter network or tourist train is asserted without operating evidence. Unresolved categories are not claims of statewide absence. La Paz–mainland ferries do not become Baja California departures. Meaningful freight, closed-service and private-operation exclusions are recorded separately.

Blank/null means unknown or not supplied, never a zero fare, wait, duration or headway. Office hours are not departure times. Historical Suburbaja pandemic-era clocks are preserved for audit and excluded from current timetable advice. COMUNDER time regressions remain conflicts rather than invented overnight trips. IANA time zones and explicit service dates govern supported elapsed-time calculations, including the November 1 daylight-saving change; cross-zone durations are withheld when the publisher's clock convention is unresolved. No generic-speed or private-car travel time is presented as measured transit running time.

## Files, evidence and validation

- `Baja_California_Transporte_Publico.kml` and `.kmz`: primary layered map.
- `Baja_California_Transporte_Publico.gpkg`: spatial layers and normalized attribute tables.
- `route_patterns.geojson`, `located_stops.geojson` and `reference_geography.geojson`: interoperable spatial exports; null geometry preserves unlocated pattern records.
- `data/canonical.json` and `tables/`: canonical facts and UTF-8 CSV tables. `DATA_DICTIONARY.md` explains relationships, evidence types, units and nulls.
- `tables/sources.csv`: the {source_count}-source ledger, with URLs, dates, locators, retrieval status, checksums where available and source-specific rights.
- `audits/`: service and geographic coverage audits, gaps, unlocated services and outstanding work. See `OUTSTANDING_WORK.md` and `tables/gaps_and_conflicts.csv` for the exact remaining work.
- [Actual Google Earth review](audits/GOOGLE_EARTH_REVIEW.md): inspected views, captured artifact versions and explicit final viewer limits.
- [Passenger scenarios](audits/PASSENGER_SCENARIOS.md): source-linked audits with costs, timing and unresolved end-to-end information; use the generated report for the current scenario count.
- [Safety-map claims](audits/SAFETY_MAP_CLAIM_RECONCILIATION.md) and [review checkpoint](audits/SAFETY_MAP_CHECKPOINT.md): all 59 transit claims, corrections, source dates and remaining gaps.
- [Research checkpoint](RESEARCH_CHECKPOINT.md): continuation inputs, assembly order, limits and validation provenance. The [core checkpoint](research/checkpoints/continuation_core/CHECKPOINT.md) covers COMUNDER, COLEF and taxi/base references.
- `validation.json` and `validation.md`: actual check results and limitations. Generated previews, where included, visualize the delivered data; they are not operating observations.
- `sources/input_feeds/` and `validation/gtfs/`: provenance-preserving official GTFS subset extracts and their validator reports.
- `scripts/`, dependency files and build manifests: reproducible export and update tools.

Programmatic checks cover KML XML/schema conformance, unique IDs, styles, packaged assets, canonical relationships, coordinate plausibility, schedule quantities, CSV reimport and available Fiona/GDAL/SQLite imports. The November 3 integrated validation reports **zero material errors and three acknowledged COMUNDER source-clock warnings**. All **27 validator self-tests** pass, including positive and negative checks for explicitly unknown fare currency with original-symbol and source provenance. Read `validation.md` and `validation.json` for the actual scope and unavailable drivers. Unknown currency is preserved rather than inferred from a dollar symbol.

The November 3 native Google Earth review visually inspected **19 overview captures across all seven municipalities, external corridors and the island**, plus **one San Quintín terminal close view**. These 20 images precede the final visibility correction for five coach-terminal references that had been hidden with dense stops. The San Quintín close view exposed the bug; the export now enables those references as major terminals. Canonical facts, point coordinates and all transport geometry are unchanged between those captures and the final map. The introductory/readme bubble was actually seen before the fix, but representative route/stop balloons, dense-stop hover and layer toggles were not verified.

Native AppleEvents failed even while the Mac was unlocked, so the overview series used camera-only KML files that added no transport geometry. Camera/progress API values were unavailable; exact requested viewpoints and imagery-streaming completion were not validated. The session then locked again, preventing a post-fix native terminal display test. No unlock was attempted. The initial November 2 captures remain prior-revision evidence. See the [actual viewer report](audits/GOOGLE_EARTH_REVIEW.md) for exact artifact hashes, visual findings and unperformed tests. QGIS GUI testing was not performed, and no image or programmatic pass confirms service operation.

The November 3 [browser popup checks](audits/POPUP_RENDERING.md) pass **15 cases** at 480 px and 680 px widths, with zero horizontal overflow or clipped cells, **117 date/clock checks and 68 passenger-fact checks** passing. All eight continuation cases were visually inspected; the seven initial cases received fresh programmatic checks but were not visually re-inspected. The report identifies the tested KML hash and establishes browser rendering, not native Google Earth behavior or service operation.

The official MTS, IVT and YCAT research input extracts were checked with the canonical GTFS validator **v8.0.1**, with **zero errors**. MTS and IVT extracts are included under their producer terms. YCAT's raw extract is withheld because explicit redistribution permission was not established; its attributed facts, producer URL/checksum and validation report remain. Warnings and informational notices are retained, including calendar and stop/shape issues. This validates those extracts, not an exhaustive Baja California GTFS network or every source claim. No reconstructed Mexican GTFS product or GTFS-Realtime feed is claimed.

## Rebuild and update

The **November 3 candidate, including the terminal-visibility correction, passed an extracted-package offline rebuild in 23.847 seconds**. Canonical reassembly reproduced the exact current hash; build and validation completed with network blocked and no private research cache. All four checked KML/GeoJSON hashes matched, and all **31 passenger scenarios** reproduced identical facts with zero reference errors. Rebuilt validation reported zero errors and three known warnings. Existing installed dependencies were used. The [offline report](offline_rebuild.json) identifies the tested candidate archive and exact core hashes. The final ZIP adds refreshed documentation, viewer evidence and a camera helper; its archive hash can differ while the tested core data and map hashes remain unchanged. The earlier November 2 result applies only to that older artifact.

Use Python 3.11 and the locked dependencies. From the project or extracted delivery root:

```sh
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.lock.txt
.venv/bin/python scripts/build.py
.venv/bin/python scripts/validate_delivery.py
```

The build reads the canonical data and local reference inputs; it does not fetch live service data. Initial validation may download the official KML schemas if they are not cached. Source caches containing copyrighted HTML, PDFs and images are not distributed. Source URLs, locators, checksums and extraction/retrieval instructions support reacquisition where needed.

For an update, preserve the delivered canonical version, retrieve the relevant source again, record its actual dates and rights, reconcile changed identities and statuses, then rebuild and validate. `scripts/assemble.py` reassembles the included research checkpoint bundles and explicit revisions; it does not require the excluded raw source caches. Fresh extraction and road reconstruction do require reacquiring their documented source inputs. `scripts/research_asg.py` performs read-only booking searches for the configured window; it makes no booking. Changing the cutoff requires reviewing service calendars, exceptions, booking horizons, source versions and time zones, not merely replacing a date string.

Reference boundaries: **Fuente: INEGI. Marco Geoestadístico, diciembre de 2025.** The project transforms the source EPSG:6365 geometry to WGS84/EPSG:4326. These geo-statistical boundaries do not decide legal boundary disputes. INEGI does not endorse this compilation. Source rights remain distinct; see `ATTRIBUTION_AND_RIGHTS.md`.
