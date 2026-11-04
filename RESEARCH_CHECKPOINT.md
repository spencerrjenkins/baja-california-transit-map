# Research checkpoint

Research cutoff: **November 3, 2026, America/Los_Angeles**. Original November 1
and 2 research and source-retrieval dates remain preserved. The original
ordinary-service audit window, **November 1–28, 2026**, is retained. The
continuation target is **November 3–30**, with incomplete coverage and exact
supplemental November 29 queries. Neither window is a claim that every service
or date was queried. The seasonal horizon remains November 1, 2027. Publication,
retrieval and applicable service dates are separate.

This continuation addresses actual omissions and source mismatches: Playas Ruta
2, ABC La Línea, southern Rosarito taxis, Tecate operator families, institutional
transport and southern coach listings. Current inventory totals are generated in
`output/summary.json`; no static count here is a denominator for active services.

The entire master prompt, including Part II, has been read. The work is a
geospatial passenger transport inventory and layered KML/KMZ. No field
observations, third-party contacts, bookings, holds, purchases or paid data
acquisitions occurred.

## Durable inputs and assembly

Original research bundles remain unchanged:

- `research/local_networks/`: Tijuana, Tecate, Rosarito, SITT and northern catalogs.
- `research/municipal_gis/`: official Mexicali vectors, Ensenada and southern leads.
- `research/through_services/`: coaches, border access, CBX and external feeders.
- `research/core/`: eligibility services, air/island/maritime leads and geography.

Expansion checkpoints are in `research/expansion_core/`,
`research/expansion_tijuana/`, `research/expansion_intercity/` and
`research/expansion_south/`. Their `bundle.json` files contain new rows and
explicit updates to existing stable IDs. `scripts/assemble.py` validates update
targets, applies aliases and produces a revision audit, then applies the separate
southern `alignment_updates.json` notes. The November 3 continuation then applies
`continuation_core`, `continuation_north`, `continuation_south` and
`safety_map_review`, followed by `continuation_north/abc_corridor_updates.json`
and then `continuation_airport_ground/bundle.json`.
Core precedes south because the latter references shared COMUNDER source IDs;
the ABC geometry patch follows safety-map route creation. Packaged checkpoint
fallback paths allow canonical reassembly without private source caches.

New durable research records are:

- [Safety-map checkpoint](research/safety_map_review/CHECKPOINT.md) and
  [59-claim review](research/safety_map_review/CLAIM_RECONCILIATION.md).
- [Northern checkpoint](research/continuation_north/CHECKPOINT.md), with
  Tecate catalog, source-vector and digitization audits.
- [Southern checkpoint](research/continuation_south/CHECKPOINT.md), with
  query dispositions, offer normalization and terminal-approach audits.
- [Core checkpoint](research/continuation_core/CHECKPOINT.md) and
  [independent review](research/continuation_core/independent_review.md), covering
  COMUNDER award scope, COLEF clocks/vectors and OSM facility references.
- [Airport-ground checkpoint](research/continuation_airport_ground/CHECKPOINT.md),
  with provider identity, directory reconciliation and raw tariff-cell audits.

The delivery copies the safety review to
`audits/SAFETY_MAP_CLAIM_RECONCILIATION.md` and
`audits/SAFETY_MAP_CHECKPOINT.md`. Preserve the frozen evidence bundles and stable
IDs when refreshing prose or adding a separately scoped service pass.

Preserve original source IDs and facts. Raw third-party HTML, PDFs, website
images, author map assets and browser/session state are research-only and are
excluded from delivery. Extracted factual coordinates retain explicit
source-specific rights. Public visibility is not a blanket open licence.
OSM-derived geometry requires contributor attribution and ODbL terms. Full
country PBF/road graph inputs are unnecessary for the offline canonical map
rebuild and are not packaged.

## Expanded research completed November 2

- **Tijuana:** restored 121 Pasajero line parts across 104 of 135 source records;
  31 records have no published line. Reviewed all 85 Ruta664 lines, preserving
  source overlap without counting repeated paths as additional operating
  families. Reconciled the four-family Tijuana Violeta roster and source-specific
  extents, clocks, eligibility and boarding points. All 33 Tijuana en Ruta detail
  records were read and identity-reviewed; only the supported additional UTT
  Carrusel family is added as a new family. Conflicting names and incomplete
  extents remain explicit. The official 2017 tariff roster yields 129 historical
  leads, not 258 duplicated annex entries.
- **Ensenada and south:** restored all twelve located Rutea MX paths with 4,983
  original vertices and refined 613 source-mapped boarding/endpoint records.
  The 772-association audit found 770 within 30 m and two within 78 m of the
  corresponding path. No source point was snapped. The 2018 official concession
  resolution contains 57 named itineraries versus an aggregate count of 56;
  53 support partial historical road reconstructions. Fifty-one unmatched
  historical families are retained separately from present operation. The
  supported Vigía Highway 3 section is mapped; its unknown approaches and last
  mile are not invented. Ten historical San Quintín corridors and two San Felipe
  planning identities remain leads requiring current-operation evidence.
- **Coaches:** 1,571 distinct dated search parameter sets and 1,605 actual
  initial-search attempts including retained failures/retries. Reservamos:
  230 searches and 2,020 distinct marketed O–D offers. TAP/ODM: 950 searches,
  4,240 market offers, 208 source journey groups, seven corridor families and
  fourteen direction patterns. ClickBus: 391 searches, 3,872 single-part factual
  offer records, 3,540 additional unique market-offer rows and 287 exact matches
  to existing TUFESA provider/date/clock identities. These totals overlap by
  segment and seller and are not a vehicle count. The actual recovered TAP-form
  operator is Ómnibus de México. Dates, explicit arrival dates, segment fares,
  unresolved clocks and terminal limitations are preserved.
- **Road geometry:** 215 approximate coach direction geometries use supported
  source itineraries and directed OSM connectivity. Drawn edges are at most
  1,998.572 m, with independently measured road-reference Hausdorff deviation at
  most 14.999813 m in EPSG:3857. Original long source edges receive explicitly
  derived collinear subdivisions where necessary. These are rendering
  tolerances, not actual bus-path positional accuracy. Partial extents remain
  labeled; service facts and schedules were unchanged by refinement. The
  intercity pipeline's 32 independent checks pass in its retained report.
- **Cedros:** two OSM bus relations retain original member-way segments but are
  off because current existence and public access are unresolved. A separate
  employee-only ESSA contract is excluded. Old airport/town transport wording
  does not establish either current public bus identity.

Mexicali retains official 2026 bus/taxi/rural WFS vectors and separates inactive
features. COMUNDER exposes 44 identified routes and one malformed source object;
source publication does not establish every school calendar or boarding detail.
The official MTS feed generated October 27 has service through January 30, 2027.
INEGI geography is December 2025, transformed from EPSG:6365 to WGS84; these are
statistical boundaries, not a legal boundary adjudication. Population metadata
refers separately to 2020. The upstream municipality API's erroneous Ensenada
seat label is retained alongside its locality-source correction.

## Continuation completed November 3

- **Safety-map reconciliation:** all 59 passenger/transit claims were reviewed
  after rendering and visually inspecting the user’s SVG. Exact claim IDs,
  disposition codes, source IDs and canonical IDs remain in
  `research/safety_map_review/claim_reconciliation.json`. Halo text duplicates
  are counted once. The source says its road paths were computed and may differ
  from actual drivers; no computed path, subjective safety color or attraction
  symbol becomes a verified transport service.
- **Playas and ordinary coastal ABC:** the existing enRuta Ruta 2 bus pattern,
  fare and source references were moved out of the Pasajero taxi family while
  preserving original coordinates and evidence. Pasajero misclassification
  versus a separate taxi service remains unresolved; six other mode conflicts
  are not automatically split. The omitted La Línea–Rosarito–Ensenada family and
  actual La Línea facility are now retained. Two independently directed MEX 1D
  sections are reconstructed separately; urban terminal approaches and the
  Rosarito boarding spur stay undrawn. The 2024/2025 guide windows and fares are
  historical, not a 2026 timetable. A and C remain unlocated, B has a source-linked
  place reference, and the Centro–Central minibus remains an unresolved identity
  lead. SITT and the existing Vigía valley corridor contradict blanket absence
  interpretations in the SVG.
- **Rosarito:** four taxi identities are added, including separately described
  Primo Tapia–Palacio Municipal and Constitución parte alta services. The full
  2020 official response supplies 17 transcribed itineraries. Source-number
  differences are reconciled by full route name. **32 partial historical
  patterns, 4,111 original vertices**, enrich 14 existing bus families and two
  local taxi identities. Historical 10-minute intervals and service windows
  remain historical; no 2026 recurrence is generated. Unmatched names,
  disconnected parts, an unsafe current-road detour and the unresolved Primo
  Tapia geometry stay explicit. Pages 19–21 have further yellow/green branches
  awaiting exact reconciliation. Four 2026 municipal replies direct current
  roster questions to IMOS; they do not establish service absence.
- **Tecate:** Los Amarillos, legally Transportes Urbanos y Suburbanos de Tecate,
  S.A., adds twelve operator-listed families. Only two published circuits carry
  exact source vectors, with 675 original vertices; the other ten remain
  unlocated lines. No directions are manufactured by splitting or reversing
  those circuits. Ruta 13 Villa del Campo–Andalucía is digitized from its primary
  map, retaining two divergent downtown branches with unknown direction
  assignment. Reference-fit residuals are not bus-path accuracy. Current
  operation, calendars, fares and exact boarding bays remain unverified.
- **Suburbaja:** nine July 22–August 1, 2026 schedule announcements were recovered,
  but all nine timetable image URLs returned 404, so no clocks were invented.
  February 23’s toll suspension and 14-of-17 free-road trips are emergency-day
  facts, not permanent status or a normal current timetable. Cerro Azul’s newly
  recovered June service window and two-hour interval remain historical pilot
  facts, with continuation and return-pattern conflicts unresolved.
- **COLEF:** all eleven listed detail pages and linked maps were inspected,
  retaining five institutional/student families, ten exact source geometries,
  eleven timetable rows and 30 timepoints. Evidence supports staff/student use
  and approved academic visitors, not general-public walk-up boarding. Weekday
  wording does not establish school-term dates or holiday exceptions. Two Playas
  extents remain partial; the homepage 08:30/detail 08:15 Pensión conflict and
  unknown current authorization/fare remain explicit.
- **COMUNDER:** all 44 existing route records receive semester 2026-2 eligibility
  evidence. General student rules include age 14–29, enrollment, registration,
  approval and credentials, while Violeta-specific application remains qualified.
  Past enrollment windows do not establish November admission or suspension.
  The actual March 23 award establishes Bajabus for package 1 only; neither
  package 2 nor every current route is assigned to that company. The 33 February
  source configurations, reused 401/402 numbers, daily procurement price and
  planned contract end remain distinct from current operators, passenger fares
  and service calendars. The inclusive Mexicali route remains an identity lead.
- **COMUNDER 601:** original operator text explicitly gives Friday 17:15 from
  UABC Central Mexicali toward Oxxo Los Arcos, San Felipe, and Sunday 17:15 in
  reverse. Weekday calendars normalize only that text. The February tender
  instead specifies 17:00 for both flows; both sources remain available. The
  opposite Friday geometry/timepoint direction is exposed without silently
  reversing original coordinates. Term dates, holidays and actual operation
  remain unknown.
- **Southern eligibility and terminal access:** San Quintín Amilpa Route 03 has a
  July 2025 announcement and a linked existing concession lead. Taxis del
  Pacífico–CEJUM has restricted free-travel evidence, not a universal zero fare.
  Exact CEJUM/park points remain unlocated; an erroneous RETYS map was rejected.
  The ABC San Quintín terminal now has the directory’s actual reference point.
  Separate approximate MEX 1 approaches close most of the old endpoint gap while
  leaving 89.498 m of unsupported frontage undrawn. Original highway geometry
  and source coordinates are preserved; no new vehicle service is inferred.
- **Costa de Oro and dated queries:** two Tijuana markets, Oaxaca and Puebla,
  return twelve listings on November 3, 7, 8, 9, 16 and 29: 13:00 and a public
  seller total of 3,616 MXN. Impossible or implausible arrival/duration values
  remain raw evidence, with normalized arrivals and durations withheld. Seller
  result-created dates and potentially cached availability remain visible; no
  live-seat or distinct-full-bus claim follows. Of 132 planned parameters, 111
  were executed: twelve positive, 97 empty, one HTTP error and one publisher
  rate-limit stop. The remaining 21 were not executed, and no request followed
  the stop. Ordinary ABC/Águila WAF results and other failed queries remain
  access dispositions, not cancellations. No actual intermediate route is
  inferred from null paths or zero-stop flags.
- **On-demand and facilities:** primary Rosarito Uber launch/operator sources
  supersede the old guide’s ban, DiDi activation remains a dated report, and
  EibyTaxi is one dispatch-service identity without an invented fixed route or
  polygon. Twenty-six exact OSM taxi/base nodes retain edit timestamps and
  currentness/mode qualifications; two mode conflicts remain off. The newer
  IMPLAN atlas exposes risk layers but no public transit layer, and its resource
  area requires authentication. The existing transit-vector access gap remains.

- **Airport-ground providers:** seven supplementary provider identities and 24
  sources were added after reading all three GAP Tijuana directory pages and
  both Mexicali pages. Every one of the 16 entries has a disposition. Coach and
  ticket-counter listings are not automatically new route families; some share
  operator details. TaxiGAP’s ten tariff images were OCRed and visually checked
  row by row. The 73 grouped fare facts preserve all 184 destination rows and
  706 vehicle-column amounts. The images state only `$`, leaving ISO currency,
  effective date and billing unit unknown. No MXN/USD, per-person, shared-seat,
  current quote or reverse-trip tariff is inferred. Capacity-band overlaps remain
  explicit. Existing TIJ/MXL aerodrome references are not taxi ranks, modules,
  doors or loading curbs. This pass adds no points, road lines, zones, departures
  or calendars. Business hours, old MXL taxi awards, possible TTA duplication,
  the separate Más Taxis identity and TIJ–San Diego transfer claims retain their
  specific currentness, legal identity and border-arrangement gaps. Bounded
  searches did not establish another named provider for the other investigated
  airports; this is not evidence that taxis or airport access do not exist.

Each continuation’s retained validation checks its own bundle and limitations.
Those checks do not replace the full assembled release validation or establish
actual service operation.

## Counts and completeness

`output/summary.json` supplies the current assembled counts by mode, status and
municipality. Do not substitute initial-export counts or treat inventory records
as distinct active route families. The initial incomplete export had 425 route
records, 594 patterns and 251 mapped patterns; those are historical comparison
figures only.

The current statewide active-route denominator remains unknown. The press
benchmark of 534 routes is neither a compatible current roster nor a target to
fill. Every discovered claim must remain an included record, a justified
exclusion or a specific unresolved lead/gap. Rural, informal, full external
itineraries, missing calendars, boarding access and modal investigations remain
substantial. `docs/OUTSTANDING_WORK.md` and the generated exact registers identify
those limits. No exhaustive operating-network claim is justified.

## Validation and actual viewer review

`scripts/build.py` builds from `data/canonical.json` and retained local reference
geography. `scripts/validate_delivery.py` checks official OGC KML 2.2 schemas,
identifiers, references, coordinates, source/geometry parity, dates/clocks,
normalized CSVs, packaged assets, descendant visibility and actual
Fiona/GDAL/SQLite reimports. The November 3 integrated validation reports zero errors and three
acknowledged COMUNDER source-clock warnings. All 27 validator self-tests pass,
including positive and negative unknown-currency provenance cases. Explicitly
unknown currency retains the original symbol, amount and source evidence rather
than being inferred. Read `output/validation.md` and `output/validation.json` for
the exact scope and unavailable drivers. Another malformed source clock stays
unnormalized. The validator
groups stop times by actual journey and respects explicit dates; unresolved
cross-zone clock conventions are not converted into invented durations.

Official MTS, IVT and YCAT feed extracts passed MobilityData GTFS Validator 8.0.1
with zero ERROR notices and retained warnings. Only MTS and IVT raw subsets are
redistributed under explicit producer terms. YCAT facts, provenance/checksum and
validator report remain; its raw extract is withheld. No reconstructed Mexican
GTFS network or realtime feed is claimed. QGIS GUI and GDAL's KML driver were not
available.

The [Google Earth report](output/audits/GOOGLE_EARTH_REVIEW.md) records a
November 3 visual inspection of **19 overview captures across all seven
municipalities and external/island areas, plus one San Quintín terminal close
view**. All 20 captures precede the final point-visibility fix. Their KML SHA-256
is `012eed1ade6b6530db86d626fb20594a90a85fbc5b3c6b3896311eadbdd70699`.
The initial November 2 camera series remains older comparison evidence.

The San Quintín close view exposed five located coach-terminal references omitted
from the major-terminal predicate and hidden with dense stops. The final build
recognizes `intercity_terminal_reference`, `interstate_coach_terminal` and
`coach_airport_terminal` as major terminal types. Canonical facts, point
coordinates and all transport geometries remain identical. Final KML SHA-256
`7f669d86aaa871426cac88bf77aa2123636d5db6a1604bf16f152d0f06765894`
changes only the five terminal references’ default visibility. The 23.847-second
offline test includes this correction; the earlier captures do not verify its
native display.

The introductory/readme bubble was actually seen before the fix. Representative
native route/stop balloons, dense-stop hover and layer toggles were not verified.
Native AppleEvents failed even while the session was unlocked, so the overview
series opened camera-only KML files containing no added transport geometry.
Camera/progress API values are null, rather than verified exact camera poses or
imagery-streaming completion. Framing was assessed from the captured windows.
The session subsequently locked again
(`CGSSessionScreenIsLocked = true`); window capture and native API access were
unavailable, so the post-fix terminal GUI check was unperformed. No unlock was
attempted. These are actual inspection limits, not a reason to describe the
20 screenshots as a complete native interaction pass.

The November 3 [browser popup report](output/audits/POPUP_RENDERING.md) passes
15 cases at 480 px and 680 px widths, with zero horizontal overflow or clipped
cells, 117 date/clock checks and 68 passenger-fact checks passing. All eight
continuation cases were visually inspected, including eight detail previews and
two full previews. The seven initial cases received fresh programmatic checks
but were not visually re-inspected. Tested KML SHA-256:
`7f669d86aaa871426cac88bf77aa2123636d5db6a1604bf16f152d0f06765894`.
This verifies browser rendering rather than native Google Earth behavior.

The earlier review exposed missing Ensenada paths, hidden contemporary Tijuana
routes, dense stop-label clutter and oversized Places snippets, now addressed
in the build. Ordinary stop labels use a normal/highlight StyleMap, dense points
start off, and historical patterns remain off independently of contemporary
patterns sharing their route family. An accessibility-tree query crashed Google
Earth in its NSAccessibility stack; the app was reopened and recursive
accessibility enumeration was abandoned. Captured views alone are not
independent operating evidence.

Passenger scenarios are generated by `scripts/audit_local_scenarios.py`, with
stable-ID revisions from the southern scenario generator. The prior merged audit had
22 scenarios, including eleven southern revisions and six dated scenarios with
eleven exact coach or ASG examples; it had zero expansion reference errors. The November 3 audit preserves those 22 IDs and adds nine continuation cases,
for 31 cases with zero reference-validation errors. New cases cover southern
eligibility, COMUNDER 601 weekday distinctions, Costa de Oro arrival conflicts,
San Quintín terminal access, the Playas bus/taxi distinction, ordinary ABC
La Línea, whole Los Amarillos circuits and a COLEF endpoint template. All retain
`end_to_end_trip_ready=false`; no current school dates or admission are invented.
Use the current generated audit for its complete result. Scenarios preserve
source legs, dates, segment costs and unresolved end-to-end essentials; they are
not promised itineraries.

## Offline rebuild and final packaging

The **November 3 extracted-candidate offline test, after the terminal-visibility
correction, passed in 23.847 seconds**.
Canonical data reassembled from packaged checkpoints with an exact SHA-256
match. Build and validation completed with network blocked and no private
research cache. All four checked KML/GeoJSON hashes matched, and all 31 passenger
scenarios reproduced identical facts with zero reference errors. Rebuilt
validation reported zero errors and three known source-clock warnings. Existing
installed dependencies were used. GeoPackage equivalence is checked through
geometry/table identities, rather than timestamp-sensitive byte hashes.

[The actual offline report](output/offline_rebuild.json) records the tested
candidate and exact hashes:

- Candidate archive:
  `72a140f5c83ee900e68391f6e77ea977466cca7714d092bcc3229c9cff3ac030`.
- Canonical data:
  `fd27e546fca616b1a473cbb0e1d8739d697cac982f721c3d733e8755b13a88df`.
- KML:
  `7f669d86aaa871426cac88bf77aa2123636d5db6a1604bf16f152d0f06765894`.

This is the current continuation test. The earlier November 3 pass of 25.248
seconds preceded the visibility correction; the November 2 pass of 21.581 seconds
also applies only to its older artifact. Neither earlier test validates the final
KML visibility state. The final ZIP adds
refreshed documentation, native-viewer evidence and a camera helper, so its
archive hash can differ from the tested candidate while the core data and map
hashes remain unchanged. The camera helper changes viewpoint only and does not
alter transport geometry.

Final packaging uses `scripts/package_delivery.py`. Include the actual reports,
verify ZIP CRC and refresh the checksum manifest. Preserve the tested canonical
and map hashes when adding documentation or viewer proof. A changed core source,
normalization or map rendering requires the affected checks and offline test to
be repeated. Do not package raw caches, anonymous search/session IDs, browser
profiles, the virtual environment or source PBF/graphs.
