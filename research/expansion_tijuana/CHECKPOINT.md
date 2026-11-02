# Tijuana expansion and Cedros source review

Research checked on November 2, 2026. This is a completed research checkpoint for assembly; it is not an exhaustive operating roster or field observation.

## Integration

`bundle.json` contains new rows plus explicit `updates` keyed by table name. Existing IDs remain stable. `patterns`, `schedules`, `gaps` and `coverage` use the same aliases as the original bundles. Apply updates before route reconciliation. Do not change the four original research bundles.

The bundle contains 43 additional route inventory records: 33 currently listed community-map records whose operation is unconfirmed, 7 historical/currentness-unresolved records, 1 superseded red/black taxi configuration, and 2 Cedros bus-relation claims whose existence and public access remain unresolved. These are not 43 verified new operating services.

New rows: 17 sources, 9 operator or unresolved-livery groups, 70 patterns, 68 stops, 3 schedule bands, 7 fare facts, 7 gaps, 3 coverage observations, 2 route reconciliations, 91 source route records, 142 inventory leads and 1 exclusion. Updates affect 112 routes, 109 patterns, 136 sources, 1 gap, 4 schedules and 3 stops.

## Material additions

- Restored 121 Pasajero LineStrings across 104 of 135 catalog records; 31 records have no published line. Every horizontal coordinate is preserved. The earlier blanket omission based on a generic copyright footer is removed. Attribution and reserved source rights remain; no blanket open licence is asserted.
- Reviewed all 85 Ruta 664 lines against existing families. Repeated source geometry is preserved in source records without another drawn copy. 55 additional source-specific paths are mapped, including new calafia, UNTIMA, Verde y Crema, Blanco y Amarillo and other catalog corridors. Undated old fare labels are not promoted to current prices. Some older feeders and obsolete configurations stay off by default.
- Recovered the fourth author-shared Violeta trace, Centro–Natura. 70 source boarding points are retained as facts: 68 new points plus 2 unambiguous existing-point matches. Opposite sides remain separate. Two other near-coordinate name conflicts are explicitly unresolved.
- Added exact Violeta weekday/weekend and Natura endpoint windows from the full descriptions, with no invented clock-face departures. Official free-fare eligibility is sourced. The 2025 Otay launch closing time conflicts with the October 2026 catalog; both ages and the conflict are retained.
- Explicitly reconcile `tj_avclp` to `core_violeta_tijuana 1` and `tj_avcna` to `core_violeta_tijuana 2`. The latter preserves changed Natura extents as source-specific variants. This avoids counting five/six Tijuana Violeta families when the official 2025 report identifies four.
- Preserve Suburbaja's published continuation through Tecate to El Hongo, and the Rosarito taxi continuation through 5 y 10 to UABC/ITT. The three explicitly reported Suburbaja segment fares retain their endpoints and unknown effective dates.
- Transcribed the official 2017 tariff table's 129 numbered entries as historical leads. Annex 2 repeats the same roster for older-vehicle tariffs and is not another 129 routes. Route 125 reads `5TA DE CEDROS`, a Tijuana neighborhood reference; it is not Isla de Cedros. This historical roster cannot establish current completeness.

## Cedros qualifications

The full-Mexico OSM spatial screen found relations 3211507 (`Ruta Secundaria`) and 3215158 (`Pueblo -Morro`, ref 002) on Isla de Cedros, within the INEGI Ensenada polygon. Their exact member-way geometry is included as separate segments. No connector, reversal, invented stop or airport-terminal turn is added.

They remain **off in the uncertain layer**. OSM relation edit dates are 2014 and 2021. An opened SEMAR port profile describes airport/town public ground transport, but its file metadata dates to 2013 and it does not identify either bus relation. An opened and visually read 2021 ESSA contract describes employee-only trips between Cedros town and industrial Morro Redondo. That contract is excluded from the public network; its work-shift times and contract payments are not exported as public schedules or fares. Whether either OSM line is that closed service, a different public service, or an older configuration remains unresolved. There are 0 independently verified current public Cedros bus services in this checkpoint.

Two other OSM fragments do not create new route families: Valle Dorado in Mexicali is only a possible identity match to official route `mg_route_rutas_masivo26_17`; the short Tijuana relation 16929761 has no route name/operator/endpoints. Exact fragments are retained in source records and leads.

## EnRuta review handed to root

`enruta_review.json` reviews all 33 Tijuana en Ruta records against other source geometry; all EnRuta shapes were excluded from comparison to prevent self-corroboration. Root confirmed these repairs:

- Index 12: community El Hongo Ruta 2 reaches La Rumorosa; match operator `tec_hongo_3`, preserving the number conflict. It does not serve Jacumé.
- Index 24: Carrusel–Villa del Sol trace matches `tj_tbdncav` (Carrusel–Villa Fontana), not 5 y 10–Valle del Sol.
- Index 28: Negro/Rojo Terrazas de la Presa is the same source geometry as `tj_tnr 5 c`, with an endpoint-name conflict.
- Index 27: Negro/Rojo Presa nearly duplicates Jardines de la Mesa–Villa Fontana. It is an eastern-city trace, not the superseded Centro–Presa trunk. Root retains it as a conflicting source pattern of `tj_tnjvf`, off by default.
- Carrusel–Macroplaza–Monarca–UTT is the one clear additional family among the three initially unmatched records.

Other material flags: source 401 Camalú–UABC San Quintín disagrees with current operator 401; Verde/Crema Casas Beta and Cañada traces omit the Centro continuation; Calfia Natura cannot be given an exact viaPinos identity from common endpoints alone; map presentation colors do not certify vehicle liveries.

## Validation and remaining work

`validation.json` reports 0 extraction/reference errors. 179 mapped pattern geometries match source horizontal coordinate sequences exactly. 126 located catalog stop associations were checked against linked source paths in EPSG:32611; 125 are within 150 m. The remaining point, `pasajero_stop_968`, is 348. 5 m away. Its route describes a Centro base change after 21:00; the exact point/time relationship is unverified. The stop and route now state that condition. Neither point nor line was snapped, and no walking connector was invented.

These checks do not certify operation, boarding side, accessibility, legal pedestrian access, calendars or public eligibility. Current operator rosters, route-level operating notices, all directional timetables, and boarding verification remain substantial gaps. Root handles final canonical assembly, KML/GIS validation and the actual Google Earth review.

## Reproduction

With the private source caches available:

```sh
.venv/bin/python research/expansion_tijuana/build_expansion.py
.venv/bin/python research/expansion_tijuana/audit_expansion.py
```

The root release rebuild uses the completed bundle checkpoint and canonical data; it does not require private HTML, author map files, PDF scans, OCR page images, the full Mexico PBF or the temporary node index. Do not package `cache/`. Retrieval manifests, source URLs and checksums support research updates. The roster transcription is preserved in `roster_2017_inventory.json` and `roster_2017_names.txt`.

Useful audit artifacts are `ruta664_reconciliation.json`, `source_geometry_quality.json`, `tijuana_stop_alignment.json`, `violeta_boarding_inventory.json`, `enruta_review.json`, `osm_relations_review.json`, `osm_new_relation_records.json`, and `osm_new_relation_ways.geojson`.
