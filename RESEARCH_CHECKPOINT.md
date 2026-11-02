# Research checkpoint

Research cutoff: **2026-11-01, America/Los_Angeles**. Target ordinary service window:
2026-11-01 through 2026-11-28 inclusive; announced seasonal changes through
2027-11-01. Retrieval timestamps may be UTC on November 2; those timestamps do
not alter the cutoff. No future source publication is evidence at the cutoff.

The entire master prompt, including Part II, has been read. The workspace was
empty except for the prompt. This is a geospatial deliverable, not a website.

Research ownership:

- `research/local_networks/`: Tijuana, Tecate, Rosarito, SITT, northern catalogs,
  operators, route traces and schedules.
- `research/municipal_gis/`: Mexicali official current and historic GIS,
  Ensenada, San Quintín, San Felipe local networks and rural leads.
- `research/through_services/`: coaches, interstate/international services,
  border access, CBX, and MTS/IVT/YCAT feeders.
- `research/core/`: eligibility services, airports/air, islands/boats, train,
  shared mobility, INEGI geography, evidence synthesis and reproducible build.

Preserve original source IDs and facts. Third-party raw HTML/PDF/images and
proprietary bulk geometry are research caches and must not be included in the
redistributable ZIP. Source-specific rights must remain explicit. Public
availability is not a blanket open license.

Current findings: Mexicali exposes 2026 bus/taxi/rural WFS vectors. Some taxi
features are inactive. The official MTS feed generated 2026-10-27 has service
through 2027-01-30. COMUNDER exposes an operator-authored route JSON with 44
identified routes and one malformed unnamed-ID object, including actual route
shapes and stop/timepoint records. These source records require quality checks;
retrieval alone does not establish operation. INEGI's public municipality API
returns all seven municipalities, and its geometry endpoint identifies the
Marco Geoestadístico as December 2025, EPSG:6365. This is statistical reference
geography, not a ruling on legal boundaries.

Every discovered lead must become an included record, an evidenced exclusion,
or a specific unresolved gap. Exhaustiveness is not established by any located
source. Never describe the final inventory as all operating services unless a
reconciled current denominator is actually obtained.

## Delivery checkpoint

All three research bundles are frozen. The canonical assembled checkpoint has
425 route inventory records, 594 patterns (177 with source vectors, 74 with
schematic connection geometry), 2,281 named stop/reference records (1,746
located), 254 sources and 263 explicit gap/conflict records. These are inventory
counts, not distinct active route-family totals. Unreconciled leads remain in a
separate 152-record ledger. Source-specific historical status and unknown
operating calendars are retained. The 534-route press benchmark is not an
exhaustive denominator.

Builds use `scripts/build.py` and `data/canonical.json`, with lawful reference
geography in `data/reference_geography.geojson`. Reassembly uses
`scripts/assemble.py`; packaged checkpoint fallback paths are supported. Clean
documentation templates are in `docs/`. KML/KMZ, GeoPackage, GeoJSON, normalized
CSVs and audits are generated under `output/`.

Current independent validation passes official OGC KML 2.2 XSD, identifiers,
relationships, finite WGS84 coordinates, calendar/clock checks, actual Fiona/GDAL
GeoPackage and GeoJSON reimports, local icon packaging and default descendant
visibility. Three COMUNDER source time regressions remain acknowledged warnings;
an additional malformed clock is kept unnormalized and logged. Validator
self-tests detect invalid coordinates, relationships, dates, clocks, duplicate
IDs and unexplained zero/negative fares. No QGIS GUI or GDAL KML driver is
available. Google Earth Pro actually imported/rendered the file; this exposed a
default-visibility issue, now corrected and covered by validation.

Official MTS/IVT/YCAT feed extracts passed MobilityData GTFS Validator 8.0.1 with
zero ERROR notices and retained source warnings. MTS and IVT extracts may be
packaged under their explicit producer agreements. YCAT raw archive is withheld
because explicit redistribution terms were not established; attributed facts,
producer URL/checksum and validation report remain. No realtime feed is claimed.

Eighteen passenger scenario audits identify actual source legs, local clocks,
costs and unresolved end-to-end essentials. They are not promised itineraries.
ASG had 168 executed dated searches over November 1–28; other planned booking
probes are explicitly marked unexecuted. No holds, purchases, paid acquisition
or third-party contact occurred.

Final packaging uses `scripts/package_delivery.py` and includes reproducibility
inputs without proprietary/raw caches, browser data or the virtual environment.
Before delivery, record the clean offline rebuild and final viewer limits,
refresh validation, then create/check the ZIP and checksum manifest.
