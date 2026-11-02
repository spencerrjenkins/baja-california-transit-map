# Municipal GIS research checkpoint — 2026-11-01

The bundle is an evidence-backed partial inventory. It does not establish an exhaustive or currently operating statewide roster.

`bundle.json` contains 73 route records, 63 patterns, 669 distinct point records, 785 pattern-stop associations, 73 schedule metadata records, 69 fare facts, 31 sources and 92 unresolved claims. Route records include historical evidence. These are not 73 certified active services.

Mexicali is represented by all named records in the public 2026 official WFS layers: 17 bus profiles (including 2 Violeta), 20 named shared-taxi profiles (15 source-operating and 5 source-inactive), and 5 valley routes. One empty taxi placeholder is explicitly excluded. The 2025/2022 reconciliation adds 2 valley profiles, 3 bus profiles and 4 older valley variants absent by name from 2026; they remain historical, with current status unresolved. Two COMUNDER profiles in the 2025 bus layer are retained in reconciliation for parent deduplication, not counted again.

The WFS native route CRS is EPSG:32611; requests explicitly return EPSG:4326. A pyproj sample check against original UTM coordinates agrees within 2.6e-9 degrees. Source geometries contain coarse 2–8km straight segments; those are retained, with no invented densification or reversed return shapes. A source vector is not a surveyed lane or independently observed service. Direction-specific stop inventories remain incomplete.

CSW metadata establishes publication dates: urban/taxi/suburban 2026 layers were published February 10, 2026; the source text credits IMOS (2026). Metadata explicitly says the original author did not specify a license. Attribute this source; do not label the compilation unrestricted/openly licensed. Original metadata and acquisition checksums are retained locally. Generic urban windows 05–23 versus 05–21 conflict. A numeric 30km/h field appears model-like; no in-vehicle travel time is derived from it. Rural 05–09 source wording is not silently changed to 21:00.

Mexicali urban reported fares after October 15 are MXN20 cash, MXN15.50 transport card, MXN7.75 preferred card. The October 16 report explicitly covers seniors/students/disability. Route-specific acceptance is unverified. These fares are not applied to rural routes, shared taxis, or free Violeta.

Ensenada has all 12 public RuteaMX catalog profiles and their attributed passenger facts/point records, plus 10 rural corridor descriptions from the 2024 official plan. The full proprietary route paths are withheld because no reusable license was established. No substitute guessed lines are supplied. An OSM Overpass query across the Ensenada region returned no matching route relations; this is not evidence of no transport service. RuteaMX schedules are undated, without direction/day calendars; the compiler labels them reported catalog data.

San Quintín and San Felipe have explicit unresolved local-route coverage, not invented services. The state sector PDF maps 497.72km and 22.02km respectively; these are coverage distances, not denominators or route counts. The San Quintín draft PMDU proposes a Camalú–Lázaro Cárdenas trunk and a southern San Quintín–Bahía de los Ángeles–Jesús María service (PDFp327/printed314); proposals are not active services. A public environmental assessment names Transportes Inter Ejidales del Valle de San Quintín and Transportes de Pasajeros San Quintín, but does not supply a current transport-authority roster. 2014 Núñez concession leads remain historical. San Felipe state map versus June2024 report of taxis/coaches and proposed local bus remains a conflict.

There are 14 explicit locality discovery/gap rows, including Camalú, Vicente Guerrero, San Quintín/Lázaro Cárdenas, El Rosario, Cataviña, Punta Prieta, Bahía de los Ángeles, Jesús María, Ojos Negros, Valle de la Trinidad, San Felipe, Puertecitos, San Luis Gonzaga, and Chapala junction. Intercity coach discoveries require cross-bundle reconciliation.

The Ensenada Grito notice was opened through public HTTP after a certificate-chain fetch issue. Page metadata says September6,2026, but the body says March6 while discussing September15–16. It is not ordinary night service. Its13 event route names are discovery leads, and the MXN50/22–01 window is not applied to normal November service.

`validation.json` reports unique-ID, source/operator/route/pattern/stop relationship and geographic-range checks passing. No Google Earth Pro or QGIS viewer test was performed by this sub-agent.

## Reproduction and rights

The final canonical bundle and build scripts are the useful checkpoint. `fetch_sources.py` reacquires public route/HTML/PDF sources, `fetch_metadata.py` follows official CSW metadata, and `build_bundle.py` rebuilds the factual bundle. Parent `.venv` has BeautifulSoup/pyproj; this folder's extra venv is only a local convenience. Raw PDFs, HTML, proprietary paths, credentials and .venv are not redistributable deliverables. Source-specific rights/attribution must accompany factual outputs. Do not bundle the entire research directory indiscriminately.
