# Core continuation checkpoint

The normalized `bundle.json` is assembled after the original expansion and
before the other continuation bundles. Public sources were retrieved on
November 2; integration and audits continued on November 3, 2026. Source dates
remain separate from the release cutoff. No field observation, contact, booking,
hold, purchase or paid acquisition occurred.

## Material work

- **COMUNDER eligibility and contractor scope:** 44 route records gain the
  semester 2026-2 registration qualifications and past enrollment windows. The
  general announcement specifies ages 14–29 and selected registered students;
  Violeta-specific admission remains qualified. The March 23 award act identifies
  Transportes Bajabus for **package 1 only**. Thirty-three source-number
  configurations retain package, original endpoints and planned end date;
  package 2 is not assigned to that contractor. Older 401/402 configurations are
  retained as dated references and do not overwrite September routes. No
  administrative end date becomes a complete school operating calendar.
- **COLEF institutional/student transport:** all 11 listed detail pages and
  linked public maps yield five corridor families, ten direction/stopping
  patterns, 11 timetable templates, 30 timepoints and 14 stop references, 12
  located. Two identical Centro return shapes share one pattern with separate
  departures. Playas schedules contain two additional pickup locations missing
  from their maps: those points stay unlocated and the geometry is labeled
  partial. Source-labeled arrivals and departures remain separate. Homepage
  08:30 versus detail 08:15 for Pensión departure is an unresolved conflict.
  Staff/student use and approved academic-stay transport are separately sourced;
  unrestricted public boarding, current admission, exact term dates and fares
  are not asserted.
- **Taxi ranks/shared-route bases:** 26 explicit OSM node references retain
  original coordinates, tags, versions and edit timestamps. Many features are
  years old. Twenty-four optional references live in layer 10; two mode conflicts
  live in layer 13. No fixed service, operator, fare, radius or service polygon
  is inferred from a rank tag. The node linked to an older COLEF route is not
  treated as proof of an unrestricted hired-taxi rank.
- **Newer IMPLAN GIS:** the ordinary public atlas request returned 117 risk
  layers and no public transport layer in that response. The separate resource
  area explicitly requires authentication. No protected resource was retrieved;
  the older transport GIS access gap remains unresolved.

## Reproduction and evidence

`build_comunder.py` patches against immutable original core facts, avoiding
repeated notes when the current canonical dataset already contains this work.
`build_colef.py` extracts timetable headings, explicit marker matches and the
original vector coordinates. `extract_taxi_ranks.py` reads the documented
Geofabrik PBF snapshot and current INEGI reference polygons; `build_facilities.py`
retains factual points and discovery notes. `compile_bundle.py` merges the three
normalized parts and rejects duplicate new IDs.

These extraction scripts require reacquiring the source inputs in the private
`cache/` paths shown in the scripts. Source URLs, checksums, dates and locators
are retained in the bundle. The official award and clarification scans were OCRed
with `ocr_documents.py`; relevant award pages were visually inspected. Raw PDFs,
HTML, map artwork, API keys, session data and the country PBF are not delivery
assets. Canonical reassembly and map rebuilding require only the normalized
bundle, not these private caches.

`comunder_procurement_reconciliation.json`, `colef_geometry_audit.json`,
`taxi_rank_facts.json` and `facility_summary.json` retain the normalized audit
inputs. The independent review in `independent_review.json` and `.md` identifies
its reviewed bundle hash and check scope. Its initial clock comparison checked
values and order; the later heading-to-arrival/departure check strengthens that
review after the role correction. Full release validation and current operating
verification are separate tests.
