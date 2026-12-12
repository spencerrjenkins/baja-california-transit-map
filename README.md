# Baja California passenger transport mapping

> **New (December 11, 2026): Tijuana Metropolitan Transit Gap Study.** A pre-registered,
> bounded-supply accessibility study of Tijuana, Playas de Rosarito and Tecate.
> It covers hidden employer transport, the undocumented network, terrain, equity,
> algorithmic expansion candidates and their Monte Carlo 30-year costs. It comes with
> a paper for a U.S. planning audience and an offline desktop atlas for macOS, Linux
> and Windows. Start at [study/README.md](study/README.md), or open the
> [live web atlas](https://spencerrjenkins.github.io/baja-california-transit-map/).

The November 3 continuation corrects the Playas Ruta 2 bus/taxi mismatch, adds
the missing ABC La Línea–Rosarito–Ensenada corridor, recovers historical Rosarito
street itineraries and expands northern, eligible and southern services.
**Research cutoff: November 3, 2026**, America/Los_Angeles. The original
**November 1–28 audit** is retained; the continuation targets **November 3–30**
with incomplete coverage, including exact supplemental November 29 queries.
**The inventory is not exhaustive.** The active-route denominator, rural and
informal coverage, full external itineraries and many passenger fields remain
unresolved. Use the generated summary for current counts.

- [Download the delivery ZIP](output/Baja_California_Transporte_Publico.zip)
- [Open the KMZ](output/Baja_California_Transporte_Publico.kmz)
- [Coverage, dates and usage](output/README.md)
- [Exact outstanding work](output/audits/OUTSTANDING_WORK.md)
- [Safety-map review: all 59 claims](output/audits/SAFETY_MAP_CLAIM_RECONCILIATION.md)
- [Safety-map findings and evidence limits](research/safety_map_review/CHECKPOINT.md)
- [Northern continuation checkpoint](research/continuation_north/CHECKPOINT.md)
- [Southern continuation checkpoint](research/continuation_south/CHECKPOINT.md)
- [Core eligibility and facility checkpoint](research/continuation_core/CHECKPOINT.md)
- [Airport-ground provider checkpoint](research/continuation_airport_ground/CHECKPOINT.md)
- [Research and integration checkpoint](RESEARCH_CHECKPOINT.md)
- [Validation](output/validation.md)
- [Actual Google Earth review and limits](output/audits/GOOGLE_EARTH_REVIEW.md)
- [Passenger scenario audits](output/audits/PASSENGER_SCENARIOS.md)
- [Offline rebuild report](output/offline_rebuild.json)
- [Inventory and coverage counts](output/summary.json)
- [Canonical structured data](data/canonical.json)

The continuation retains Los Amarillos’ twelve Tecate families with two published
circuits, a digitized Ruta 13 map, and COLEF’s five eligible institutional/student
families with ten geometries and eleven timetable rows. The 32 partial historical
Rosarito patterns enrich existing bus and taxi identities; they are not 32 new
current route families. COMUNDER eligibility is qualified for all 44 records;
the inspected Bajabus award covers package 1 only. Route 601’s Friday/Sunday
17:15 operator clocks remain distinct from the tender’s 17:00 specification.

Two Costa de Oro markets yield twelve dated listings from a bounded pass of 111
seller queries. Invalid or implausible arrival and duration values are withheld
from normalized passenger times. Exact queried dates, publisher failures,
remaining parameters and potentially cached availability remain explicit. A
listing, pattern or source record is not a count of independent operating buses.

The airport-ground pass adds seven source-listed provider identities. TaxiGAP’s
73 grouped tariff facts preserve 184 source destination rows and 706 amount cells;
printed dollar symbols do not establish currency, billing unit or a current
quote. Airport reference coordinates are not loading curbs, and directory hours
are not departures. Provider relationships and precise boarding remain qualified.

The earlier November 2 work restored 121 Pasajero line parts and all twelve
located Rutea MX paths, reviewed the Ruta664 and Tijuana en Ruta catalogs, and
executed 1,571 distinct dated coach searches. Its 215 approximate coach direction
geometries retain supported itineraries and explicit missing extents. Historical
concessions, current published offers and source-conflicting claims remain
separate throughout the combined inventory.

Use Python 3.11+ and the supplied dependency lock. The offline build reads the
canonical JSON and retained reference geography:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.lock.txt
.venv/bin/python scripts/build.py
.venv/bin/python scripts/validate_delivery.py
```

`scripts/assemble.py` reconciles durable bundles and explicit revisions,
including the packaged checkpoint copies. The release contains KML/KMZ,
GeoPackage, GeoJSON, normalized CSVs, evidence and gap registers, passenger
audits, previews, scripts and source-specific rights. Raw source HTML, PDFs,
images and browser data are excluded. Attributed coordinates retain their
source-specific rights.

The November 3 integrated validation passed with zero errors, three retained
source-clock warnings and 27 passing validator self-tests. All 15 browser-popup
cases pass; those checks are distinct from native Google Earth. The current
extracted-package offline rebuild passed in 23.847 seconds, reproducing canonical
data, four checked KML/GeoJSON hashes and all 31 scenario facts without network or
private research cache. Native review inspected 19 continuation overview captures
and one San Quintín terminal close view before the final visibility correction
for five coach-terminal references. All transport geometry matches the final
map; the export now enables those terminal markers by default. The introductory
readme bubble was seen, but representative route/stop balloons, dense-stop hover
and layer toggles were not verified. The Mac locked again before post-fix GUI
verification, which remains unperformed. Read the linked report for exact
artifact versions and camera limitations.
