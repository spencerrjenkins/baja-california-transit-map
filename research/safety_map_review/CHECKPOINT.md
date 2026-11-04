# Safety-map and Rosarito review checkpoint

This review corrected the Azul y Blanco Playas Ruta 2 bus/taxi mismatch and added the missing ordinary ABC La Línea–Rosarito–Ensenada corridor. It also recovered historical Rosarito street itineraries, added four taxi identities and EibyTaxi dispatch, and checked every one of the safety map’s **59 passenger and transit claims**.

The main remaining limits are current operating evidence and exact boarding details. The 2020 Rosarito itineraries establish historical routes; they do not establish a 2026 timetable. The ABC guide’s fares and service windows remain historical. Boarding references A and C, the operator of the Centro–Central minibus, several terminal approaches and some intermediate stopping patterns remain unresolved.

The substantive delta is frozen in `research/safety_map_review/bundle.json`. This checkpoint and `CLAIM_RECONCILIATION.md` were edited for readability only. The bundle’s SHA-256 is:

```text
5be444bd5669f27422b223e948a5156151e4f89e1518e02a8368bd381c1292da
```

Review completed November 3, 2026, in America/Los_Angeles. Most public research was retrieved November 2; the additional ABC guide and directory reads were November 3. The source ledger preserves each retrieval date. The user’s SVG labels itself October 2026 but supplies no author, exact creation date or clickable bibliography.

The entire master prompt was read. This review covered passenger transport and used public research only. No contact, booking, ride request, paid acquisition or field visit occurred. This work did not edit canonical data or original source checkpoints; integration is a separate step.

## What the bundle adds and corrects

`bundle.json` contains new rows and explicit `updates` patches. Its seven new route or service records have different evidence statuses. They are not seven newly verified operating services.

| Record | Change | Evidence limit |
| --- | --- | --- |
| Azul y Blanco Playas–Centro bus Ruta 2 | Reassigns the existing enRuta bus pattern from the Pasajero shared-taxi family to a bus record. Every original coordinate and the source fare are preserved. | Whether Pasajero TBACPL is misclassified or represents a distinct taxi remains unresolved. The longer official 2017 Álamos–Central Camionera–Buena Vista–Línea–Centro–Playas corridor is retained separately as historical information. |
| ABC La Línea–Rosarito–Ensenada | Adds the omitted ordinary coastal coach corridor and both guide-described directions. | Current dated offers, complete stopping pattern, urban terminal approaches and current fares remain unverified. The 2025 guide’s windows and fare remain historical. |
| Primo Tapia–Palacio Municipal taxi | Adds a taxi identity found in the official 2020 response and distinguished in the August 16, 2024 report. | Current operation, operator’s legal or permit identity, exact boarding frontage and fare remain qualified. Its historical street names did not yield a safe geometry reconstruction. |
| Primo Tapia–Constitución parte alta taxi | Adds the separate taxi service identified by the August 16, 2024 report. | Current calendar, legal identity, exact itinerary, boarding frontage and fare remain unresolved. |
| CTM Delegación 15 Ejido Mazatlán–Plan Libertador taxi | Adds a historical fixed-route taxi identity from the official 2020 response. | Historical inventory evidence does not establish current operation. It is not assumed to be the same operator as another CTM group. |
| CTM Delegación 15 Morelos–Rampa Quetzalcóatl taxi | Adds the second historical CTM local taxi identity. | The same current-operation and operator-identity limits apply. |
| EibyTaxi dispatch | Adds one dispatch-service record; the publisher lists Tijuana, Rosarito and Ensenada. | No fixed route or service polygon is invented. Terms distinguish the platform from individual taxistas. Fixed-price marketing conflicts with a demand-increase clause, so no fixed fare is asserted. |

The Ruta 2 correction moves the source pattern, fare, original source record, reconciliation record and source gap together. Raw route attributes remain available in the original source checkpoint. Six other enRuta bus-versus-taxi records receive explicit mode or identity gaps, rather than being automatically split because the catalog category says Autobús. Their review is in `enruta_mode_audit.json`.

### ABC geometry integration

The ABC route ID is `smr_abc_tijuana_linea_rosarito_ensenada`. Its two patterns are `smr_abc_coastal_outbound` and `smr_abc_coastal_inbound`; their geometry is unknown in this bundle.

Apply `research/continuation_north/abc_corridor_updates.json` **after** this bundle. That separate patch reconstructs only the supported MEX 1D road section in each direction. The urban terminal approaches and the Rosarito boarding spur remain undrawn. It must not be interpreted as a complete, verified coach trace.

## What the SVG review established

The SVG contains 479 text nodes, 305 paths and 66 circles. It was rendered with MuPDF and visually inspected. Repeated halo text is counted once in `svg_text_inventory.json`, which preserves the original text positions. The rendered image remains a research artifact and does not establish transport operation.

`claim_reconciliation.json` and `CLAIM_RECONCILIATION.md` account for all 59 claims about services, boarding, payment, timings, fares, access and absence. Coverage includes every A–E boarding reference, both Playas vehicle types, the southern coastal services, ABC, Suburbaja, faster Tecate coaches, the Central minibus lead, Uber, DiDi and the broader statements about cash, SITT and Valle de Guadalupe.

The important corrections and qualifications are:

- **SITT remains in the inventory.** The SVG’s decision to omit it because of a small fleet does not establish that the sourced trunk service is absent.
- **Valle de Guadalupe cannot receive a blanket “no public bus” label.** The inventory already contains the sourced Vigía Ensenada–Francisco Zarco–El Porvenir corridor. Winery access beyond it, a usable current calendar and journey practicality remain unresolved.
- **Computed SVG paths are not operator traces.** The source itself says routes were computed on roads and may differ from actual drivers. Its safety colors and attraction symbols also do not establish transit services, legal boarding restrictions or crime statistics.
- **The older Rosarito Uber ban is superseded.** The official April 10, 2025 launch and current operator page support the update. DiDi activation remains a dated report, without a live availability check or current primary company coverage verification.
- **La Línea was a genuine missing facility.** Cached OSM node 4313439264 is at **32.5389959, -117.0296364**, consistent with the guide and seller address context. It is distinct from the main Central terminal; the exact door and bay remain unverified.
- **The Rosarito boarding marker uses place coordinates.** The guide-linked Madero/Amado Nervo marker is at **32.533575, -117.0350693**. The map’s camera coordinates were not used. The point lies 1.89 metres from the existing Pasajero Rosarito path when measured in EPSG:32611; no point was snapped. A and C remain unlocated where the sources establish only an intersection or block.
- **The Centro–Central minibus remains an unresolved service lead.** The guide does not name its operator. It may overlap an existing route, so no extra service family or Vía Rápida path is invented. The main terminal’s access notes preserve the lead.

## Historical Rosarito itineraries recovered

The principal source is the [official 2020 public transport response](https://www.rosarito.gob.mx/transparencia/archivo/2020-08/11-de-marzo-2020%2C-00322520%2C-recorridos-de-transporte-publico-colectivo.pdf). All 21 scanned pages were downloaded and processed with OCR. Pages 5, 11 and 18 were also checked visually against the scans.

The transport directorate’s oficio 095-TM/VIII/20 is dated April 15, 2020. The original request is dated March 11, and the release cover letter June 12. These dates identify a historical roster; none establishes a 2026 roster.

`rosarito_itineraries.json` transcribes 17 named itineraries: all eight Amaro and six V Municipio bus families, matched to existing stable IDs by their full names, plus three fixed-route taxi identities. The 2020 route numbering differs from the later 2023 plan, so matching by route number alone would create duplicates. Both published directions are retained. A reversed street sequence is used only where the source explicitly says the return follows the same streets.

The yellow and green intermunicipal details on pages 19–21 were read but still require exact branch reconciliation. That work remains outstanding; the bundle does not claim to have normalized every itinerary in the source.

### Reconstruction method and limits

`reconstruct_rosarito.py` uses licensed OSM road geometry to draw the middle road in consecutive triplets of source-named streets, between intersections with shared OSM nodes. Unmatched names, unnamed gaps and unknown terminal approaches are not filled by a generic router. Disconnected sections remain disconnected.

The result is **32 historical patterns containing mapped street sections, with 4,111 original vertices**, for the 14 existing bus families and two CTM local taxi identities. These are partial source-supported reconstructions, not 32 complete verified current routes. The Primo Tapia–Palacio Municipal street sequence did not support a safe intersection chain, so its geometry remains unknown.

One current-road U-turn detour was rejected: 18.23 km of road for endpoints only 1.26 km apart. The historical text does not establish that detour.

All 32 reconstructed patterns are marked historical and are hidden by default. The source’s 05:00–23:00 bus windows, 10-minute interval and published recorrido values remain historical. V Municipio source Ruta 3 has a 06:00 start. Where the source does not establish whether a recorrido value describes a one-way trip or a full cycle, that uncertainty is retained. No 2026 recurrence is generated from these figures.

`rosarito_reconstruction.json` retains the source street sequences, exact node and way IDs, directed paths, unmatched names, disconnected sections and rejected detour. `rosarito_reconstruction_summary.json` gives the metrics for each pattern.

## Current authority and data gap checked

Four public 2026 transparency replies were downloaded, fully processed with OCR and read: [63184](https://www.rosarito.gob.mx/ix-transparencia/archivo/63184), [63186](https://www.rosarito.gob.mx/ix-transparencia/archivo/63186), [63187](https://www.rosarito.gob.mx/ix-transparencia/archivo/63187) and [63188](https://www.rosarito.gob.mx/ix-transparencia/archivo/63188). Pages 5–6 of the first reply were also inspected visually.

The February 3, 2026 oficio MML/039 states that the municipal mobility department lacks current route, timetable and concession information after responsibility transferred to IMOS. The attached legal and administrative pages do not contain a route roster. This establishes an authority and data-availability gap, rather than an absence of service.

This project sent no request. Original requester pages, contacts and scan images remain in the research cache and are excluded from delivery.

## Reproduction and validation

The following commands document the research workflow from the repository root:

```sh
.venv/bin/python research/safety_map_review/reconstruct_rosarito.py
.venv/bin/python research/safety_map_review/compile_rosarito.py
.venv/bin/python research/safety_map_review/compile_safety_review.py
.venv/bin/python research/safety_map_review/audit_svg_claims.py
```

Fresh reconstruction requires the documented 2020 PDF and OCR text, plus the licensed OSM road reference. Ordinary offline canonical assembly can consume the stable normalized bundle directly; it does not require raw scans, web HTML, SVG artwork or the PBF file.

The compiler reads an existing canonical checkpoint for stable IDs. Repeatedly running it against an already integrated canonical version can append explanatory notes again. Use the preserved pre-integration checkpoint when reproducing the research, or consume the frozen bundle directly. The later editorial polish of these two Markdown documents is manual and is not part of the data compiler.

`validation.json` records a check of new IDs, existing update targets, sources, foreign references, finite and plausible Rosarito coordinates, and exact source counts against a copy of canonical data. It passed with **zero errors**, without modifying canonical data. The complete build, schema, GIS, offline and actual-viewer checks remain separate integration checks. Reconstructed road fidelity alone does not establish that a vehicle operated there.
