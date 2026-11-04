# Northern continuation checkpoint

Stable bundle: `bundle.json`. Research sources were retrieved **November 2,
2026**; final compilation/audit completed November 3. No field observation,
contact, booking, hold, purchase or paid acquisition occurred. Raw public
HTML/KML/raster images are internal caches and are not delivery assets.

## Material additions

**Los Amarillos, Tecate:** the primary site
<https://losamarillos.com.mx/> explicitly enumerates twelve route groups. Its
legal footer names **Transportes Urbanos y Suburbanos de Tecate, S.A.** This
operator was absent from the preceding canonical inventory; it is distinct from
Ensenada Amarillo y Blanco and Rosarito taxi gremios. Twelve families are now
retained, including the sparse “Express” entry whose endpoints remain unknown.
Neighborhood/landmark lists retain their original order separately, without
asserting direction-specific formal stop order or inventing coordinates.

The homepage-linked public map supplies exactly **two circuits**, with **675
original vertices**, and four address/endpoint-reference points. Ruta1 is about
8.05km and Ruta2 about15.31km for the entire supplied trace, not a one-way
running distance or trip duration. No direction splitting, reversal, snapping
or missing geometry was manufactured. The other ten route families remain in
the map outline/tables with unknown route geometry. Source effective dates,
current operation, calendars, frequency, fares and accessibility remain unknown.
The undated prepay page describes preparation/aspirations, not verified present
card acceptance or interoperator interoperability.

**Ruta13 Tecate, Villa del Campo–Andalucía:** the primary raster map is now
digitized as one24.03km MultiLineString containing its trunk and two divergent
downtown branches. Their directional assignment is unverified. The source
proves a published corridor illustration, not operation of each turn today.
Two digitized endpoint-marker references are mapped with explicit boarding-bay
uncertainty; the INEGI statistical overlay places Villa del Campo in Tijuana and
Andalucía in Tecate. No neighborhood centroid or inferred platform is used.

`georeference_audit.json` retains the affine parameters, rural training scope,
three held-out junction spot checks and geography overlay. The rural source
trace was registered against the same named OSM MEX2 road in EPSG3857. Median
reference-fit residual is2.96m and maximum17.25m, but these are **not bus-path
accuracy figures**. Held-out Calle Paseo del Campo, the Villa del Campo/MEX2
access junction and Calle Guadalajara/Paseo Morelos checks differ by27.35m,
6.33m and24.51m in that projection. Manual identification, map generalization,
urban lane alignment and actual operating turns remain unverified. The
conservative250m display allowance is not a measured confidence bound. Original
colored line parts are transformed without snapping; creative raster/basemap
artwork is not redistributed. OSM attribution/ODbL and primary source rights are
separate. Pixel coordinates and resulting factual coordinates are retained in
`tecate_digitization_pixels.json`; road-reference comparison is in
`tecate_digitized_alignment.json`.

**Cerro Azul pilot:** a June15 launch report supplies the previously missing
05:45–approximately20:40 service window and two-hour frequency. These are retained
as historical reported pilot facts, with no recurring current calendar or
generated clock-face departures. Its El Encanto–Cerro Azul–Cafetalera–Encinos
description and return wording differ from the June18 one-way account already
retained. The source-specific pattern is separate within the existing pilot
family; November continuation and exact return pattern are unresolved.

**Suburbaja:** the opened public post mirror contains nine dated day-schedule
announcements July22–August1,2026. All nine timetable image URLs now return404;
no unreadable departure clocks are fabricated. `suburbaja_image_retrieval_audit.json`
records each disposition. An opened February23 emergency-day report describes a
toll suspension and14of17 retained free-road trips that day. It is not a
permanent present suspension or normal current frequency. The existing timing
gap is updated with these newer but insufficient leads.

El Hongo and Valle de las Palmas sites/maps were reopened: each public map still
contains only two circuits, despite their longer text rosters. No extra map
layers were recovered. Their existing route identities are not duplicated.

## Bundle and validation

New rows: **7 sources,1 operator,12 route families,16 patterns,60 stop/reference
records (6 located),86 associations,1 historical schedule record,13 gaps and2
coverage observations**. Three new patterns carry geometry: two exact source
vectors and the primary-map digitization. Explicit updates:2 routes,1 source and
1 existing gap. No current fare or timetable was invented.

`validation.json` records fourteen checks, zero errors: stable-ID collision and
update-target checks, references, exact vector parity, coordinate ranges,
geometry lengths/spacing and historical timing/inaccessible-image safeguards.
Source-vector max edges are179.58m and187.60m; digitized max edge1,389.44m.

```sh
.venv/bin/python research/continuation_north/scripts/compile_bundle.py
.venv/bin/python research/continuation_north/scripts/audit_bundle.py
```

Source compilation requires the documented public caches or source reacquisition.
Canonical assembly only needs the frozen bundle. Source retrieval URLs/statuses
and checksums are in `retrieval_manifest.json`; public coordinate facts are in
`amarillos_map_facts.json`. The master release should preserve the qualification
of geometry, currentness, clocks, payment and boarding separately.
