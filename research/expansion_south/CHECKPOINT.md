# Southern expansion checkpoint

Research checked through **November 2, 2026** (America/Los_Angeles). This is an expansion bundle, not a claim of an exhaustive current operating network.

`bundle.json` uses normal new rows plus an explicit `updates` object for existing stable IDs. Original source bundles are unchanged. New row totals:51 historical Ensenada route families,58 patterns,4 sources,12 inventory leads. Existing rows revised:12 Ensenada source patterns,613 source-mapped stop/endpoint points,12 catalog sources,12 superseded geometry-withholding gaps,2 operator legal-name facts,19 route revisions including repeated enrichment patches.

## Actual map improvements

- All12 discovered Rutea MX Ensenada map paths now retain their4,983 exact source coordinates. This includes11ordinary catalog routes and1Violeta pattern. Copyright/attribution remain source-specific; raw app/website assets are excluded.
- Audit of772 existing source stop-pattern associations:770 are within30m of their recovered source path; the other2are within78m. No source coordinates were snapped or altered. Source-mapped boarding locations and route endpoints are explicitly distinguished from physically verified stations, platforms or terminal buildings.613source points remain deduplicated by exact source coordinate.
- An official68-page2018 Ensenada municipal concession resolution contains37Rojo/Blanco and20Amarillo/Blanco detailed named street itineraries. Six families match existing Rutea records by distinctive name and operator;51 are additional historical families. This57-entry source roster differs from the same document's aggregate56-route count, retained as a conflict.
- **53of57historical source itineraries** have defensible partial road geometry. The reconstruction maps only each explicitly named middle road between actual shared-node intersections with the preceding/following named roads, respects current OSM one-way topology, joins adjacent pieces only at identical nodes, omits ambiguous/unmatched/unnamed parts, and creates no stops or connecting chords. About275.9source-pattern km include shared roads and out/return repetition; this is not unique road/network length. Source2018currentness is separate from the geometry's road alignment. No2018required service hours or headways have been promoted to a2026timetable.
- Vigía's Ensenada–ElPorvenir viaFranciscoZarco identity is corroborated by the2024official plan and current public winery-association bus-access guidance. The named Highway3section has259exact OSM vertices over25.72km. Only this verified corridor section is mapped: Ensenada urban approach, town loops, Porvenir last mile, current stops, opposite direction, clocks and fares remain unknown. Cutoff coordinates are explicitly geometry limits, not passenger stops.

## Additional discovery and reconciliation

- The2019FernandoAmilpa five-year concession report names10SanQuintíncorridors, all retained as exact historical leads with their missing fields. The2019renewal cannot prove2026operation. Agricultural personnel/school contracts are not counted as unrestricted public routes.
- The2022state map names SanFelipe R01LosArcos–Centro–Malecón–CentraldeAutobuses andR02Central–Port–Airport. AJune2024operating report says local urban buses had not yet been implemented. Both map identities remain unresolved planning/historical leads; no active local bus route is fabricated.
- Wikiroutes has only2Ensenada catalog records, Maneadero42393andSauzal42401, last editedApril2020. Both actual maps were loaded by the normal public “Mostrar mapa” button. They duplicate existing Vigía corridor identities and are not counted as new families. No deliberate response obfuscation was decoded.
- Public SIGME and IMIP cadastral visor now require credentials. The old CUE2009map link returns500. No login or access control was bypassed.

## Reproduction

Use the completed checkpoint directly for offline assembly. To repeat original extraction, retain source access/retrieval dates and respect source rights:

1. `extract_ensenada.py`, then `refine_ensenada_stops.py`, then `audit_alignment.py` recover and check the Ensenada public factual map paths/points.
2. The public official resolution mirror is `http://transparencia.ensenada.gob.mx/doc/file25488s226d87.pdf`. Its older HTTPS host certificate fails verification; the intentionally public HTTP document was retrieved without credentials or certificate bypass. Cached source: `cache/ensenada_gazette2018_2.pdf`; pypdf extraction preserves page locators.
3. `reconstruct_concessions.py` reads the official named itineraries and OSM road reference subset to create source-qualified partial geometry. Road reference comes from the full GeofabrikMexico2026-10-31snapshot acquired by the root task. Source IDs and coordinates retain OSM attribution/ODbL1.0.
4. `build_additional.py`, `build_rural.py`, `build_bundle.py` compile the durable expansion bundle. `build_rural.py` additionally reads the public winery visitor-guide cache; it does not generate bus times from road distances.

`reconstruction_qc.png` is a local programmatic comparison of six matching catalog families, not a GoogleEarth test or an observation of buses. Actual GoogleEarth inspection is handled by the parent task.

Raw source caches, source screenshots and software assets are research inputs and are not blanket-licensed for redistribution. OSM-derived road geometry is separately attributed/ODbL; source route facts retain their respective rights. No compilation-wide open license is asserted.
