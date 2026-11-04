# Safety-map transit claim reconciliation

The review found two material omissions or errors: the ordinary **ABC La Línea–Rosarito–Ensenada corridor was missing**, and the **Azul y Blanco Playas Ruta 2 bus trace had been attached to a shared-taxi record**. Both are addressed in the review bundle, with source qualifications preserved.

The other main findings are:

- Southern Rosarito taxi identities were missing. Official 2020 itineraries also add historical street detail to the 14 existing Rosarito bus families; those records do not establish current operation.
- The actual La Línea terminal and a guide-linked Rosarito boarding reference were located. Boarding references A and C remain unlocated because the evidence does not establish an exact point.
- The Centro–Central Camionera minibus remains a useful lead, with its operator and route identity unresolved. It is not added as a duplicate route family.
- The older Rosarito Uber ban is superseded by the official 2025 launch. The claims that SITT is absent, that all city services take cash only, and that Valle de Guadalupe has no public bus cannot be applied across the inventory.
- The SVG’s computed road lines, estimated fares and subjective safety colors are not treated as verified operator routes, current tariffs or a transport safety dataset.

All **59 passenger and transit claims** are retained below, in the same order as `research/safety_map_review/claim_reconciliation.json`. The table uses plain-English results; that JSON retains the exact disposition codes, claim IDs, source IDs and canonical IDs. No source facts or data records were changed for this editorial revision.

Review completed November 3, 2026. The user-provided SVG labels itself October 2026 but gives no author, exact creation date or clickable bibliography. It contains 479 text nodes, many duplicated to create text halos. The SVG was rendered and visually inspected; duplicate text is counted once, while original text positions are preserved in `svg_text_inventory.json`.

Historical means that a statement is retained with its original source date. It does not establish a current timetable, fare or operating route.

## Playas services

| No. | SVG claim | Review result and evidence |
| --- | --- | --- |
| 1 | Shared van or taxi de ruta marked PLAYAS, from A | **Existing services; boarding assignment qualified.** The inventory already contains two Pasajero taxi identities. The yellow-and-white taxi service is distinct from the Azul y Blanco bus. The exact current operator and rank assignment remain unverified. |
| 2 | Azul y Blanco bus Ruta 2, from C | **Bus/taxi mismatch corrected.** An enRuta record classified as a bus had been attached to a Pasajero shared-taxi family. It now belongs to a separate bus record, preserving its original coordinates and source fare. Whether the Pasajero entry is misclassified or represents a distinct taxi service remains unresolved; this correction does not establish two independently operating services. |
| 3 | Calle 3 → Vía Internacional → Paseo Ensenada | **Use the published source geometry.** Community and Pasajero coordinates are retained with their own sources. The SVG says its road paths were computed and may differ from actual drivers. Its single illustrative line cannot establish both bus and taxi itineraries, or both directions. |
| 4 | Fare of 15–20 MXN | **Combined estimate remains unverified.** The SVG combines bus and taxi services whose fares and dates differ or are unknown. No common current fare is inferred. The separate community bus quote of 15 MXN is retained with its unknown effective date. |
| 5 | Departures every 10–15 minutes | **Combined estimate remains unverified.** The SVG does not establish this interval separately for the bus and taxi services. No common current frequency, service window or journey time is inferred from the combined description. |
| 6 | Service approximately 06:00–23:00 | **Combined estimate remains unverified.** The SVG does not establish these hours separately for the bus and taxi services. Conflicting or undated source information is retained as such, without creating a common current service window. |
| 7 | Journey of 30–45 minutes | **Combined estimate remains unverified.** The SVG does not establish this duration separately for the bus and taxi services. No common current journey time is inferred from the combined description. |
| 8 | Return vehicle marked CENTRO | **Retained as qualified destination advice.** CENTRO is consistent with the named return destination. That word alone does not establish the return street itinerary or current departures. |

## Centro–Rosarito services

| No. | SVG claim | Review result and evidence |
| --- | --- | --- |
| 9 | Taxi or minibus marked ROSARITO | **Existing route enriched.** The existing Centro–Rosarito route is retained without adding a duplicate. The 2024 guide supplies qualified boarding information and reports departures based on passenger demand. |
| 10 | Base B: Madero between 3rd and 4th streets | **Boarding reference located.** The guide links an actual place marker at 32.533575, -117.0350693. Those place coordinates are used rather than the map camera position. The current street frontage and boarding bay remain unverified. |
| 11 | Alternative base on Constitución, between 2nd and 5th streets | **Tentative alternative retained.** The 2024 guide says its author believes this alternative exists. That is not confirmation of a current rank. No arbitrary point or platform is drawn. |
| 12 | Fundadores → free Highway 1 | **Source-specific variants retained.** The computed SVG path does not establish an exact vehicle itinerary. A 2020 municipal yellow-taxi itinerary uses La Gloria, Cuauhtémoc Sur and Agua Caliente. Multiple variants may exist, so each source keeps its own route description. |
| 13 | Fare of approximately 25–35 MXN, in cash | **Current fare remains unverified.** The 2024 guide tentatively quotes 22.50 MXN by day and 30 MXN at night. The SVG estimate does not replace those older reports with a verified current fare. Existing quotes retain their source and date qualifications. |
| 14 | Leaves when full | **Demand-based departure report added.** The 2024 guide explicitly reports this practice. It does not establish a fixed interval or a timetable with departures at set clock times. |
| 15 | Journey of approximately 45 minutes | **SVG estimate remains unverified.** The 2024 guide reports 40–50 minutes of travel, plus an unknown wait for the vehicle to fill. Its age and traffic caveat are retained; no private-car travel time is substituted. |
| 16 | Alighting on Benito Juárez; taxis continue along the main road | **Dated alighting report retained.** The guide supports this description of travel along the main road. It does not supply a complete stop list or establish permission to stop anywhere. |

## Rosarito–Puerto Nuevo–Cantamar–Primo Tapia

| No. | SVG claim | Review result and evidence |
| --- | --- | --- |
| 17 | Colectivos along the southern coastal corridor | **Taxi identities added; existing buses enriched.** The 2020 official roster lists a fixed Primo Tapia–Palacio Municipal taxi route. The August 16, 2024 report distinguishes the Constitución parte alta taxi route and calafias, while a 2025 municipal official discusses existing southern taxi services. Historical itineraries are added to the 14 existing bus families without duplicating them. |
| 18 | Intermediate boarding at Puerto Nuevo and Cantamar | **Exact stopping pattern unresolved.** The named corridor follows free Highway 1, but the inspected evidence does not show that every vehicle accepts boarding at every intermediate location. Town labels are not converted into formal stops. |
| 19 | Agree the fare before boarding | **Fare remains unknown.** The inspected sources do not establish an exact current fare for each segment. Advice to agree a fare does not establish a fixed legal tariff; an unknown fare is not recorded as zero. |

## ABC coastal coaches and Ensenada terminals

| No. | SVG claim | Review result and evidence |
| --- | --- | --- |
| 20 | ABC Tijuana La Línea–Rosarito–Ensenada | **Missing corridor added.** The earlier inventory omitted the ordinary coastal coach service from the border terminal. Existing ABC airport and mainland services do not cover that omission. The 2024 and 2025 guides describe travel in both directions, with a Rosarito call. |
| 21 | D: Terminal La Línea at Plaza Viva | **Terminal lead located.** Cached OSM node 4313439264 agrees with the guide and seller address context. This facility is separate from the main Central terminal. The exact door and boarding bay remain unverified. |
| 22 | Vía Internacional → coastal toll Highway 1D | **Supported road section handled separately.** Only the section supported by the sourced corridor is eligible for road reconstruction. Unknown urban approaches to the terminals remain undrawn. No computed SVG line is copied as a vehicle trace; the separate ABC geometry patch preserves that limit. |
| 23 | Roughly hourly, 07:00–21:00 | **Historical guide windows retained.** The May 2025 guide gives outbound departures hourly from 07:05 to 21:05, and return departures from 07:30 to 20:30. These are historical reported windows, not a dated 2026 operator timetable. |
| 24 | Approximately 30 minutes to Rosarito | **Older duration report retained with its date.** The 2024 guide reports 30 minutes. This is not a newly measured 2026 coach journey, and it excludes separate border and terminal waiting time. |
| 25 | Approximately 65 MXN to Rosarito | **Historical quote; current fare unverified.** The 2024 guide distinguishes a 65 MXN outbound quote from a 210 MXN return quote. The current tariff, segment and service class remain unverified. A symmetric 65 MXN fare is not inferred. |
| 26 | Approximately two hours to Ensenada | **Source-qualified duration added.** The May 2025 guide reports a bus journey of 2–2.5 hours. The range retains its source date and is separate from current reliability, waiting time and border processing. |
| 27 | Approximately 215 MXN to Ensenada | **Historical fare quote added.** The May 2025 guide quote of 215 MXN is retained as historical, with its publication date. It is not a current 2026 quote or a fare shared by every brand. |
| 28 | Buy tickets at the counter | **Reported ticketing options qualified.** The guide describes purchase before boarding at the station or online, with cash and card payment. Current fees and any restrictions on foreign cards remain unresolved. |
| 29 | ABC, Elite and Aguacaliente Ensenada coaches from E | **Existing brands retained; terminal details unresolved.** Dated Elite and Aguacaliente records are retained elsewhere in the inventory. The main Central terminal point alone does not establish every ABC La Línea departure or every brand and service class operating at either terminal. |

## Tecate and Suburbaja

| No. | SVG claim | Review result and evidence |
| --- | --- | --- |
| 30 | Suburbaja Centro–Tecate from B | **Existing service retained; boarding conflict unresolved.** Existing free-road and toll-road identities are retained. The SVG assigns both Suburbaja and Rosarito vans to B, but the exact current Suburbaja terminal and street frontage require independent confirmation. |
| 31 | Agua Caliente → Díaz Ordaz → El Refugio → Highway 2 | **Use source-specific geometry.** Operator and community traces retain their own route variants. The computed SVG line cannot settle the exact current turns. |
| 32 | Approximately hourly | **SVG estimate not promoted to a current timetable.** The SVG supplies no current operator timetable. The separate northern review considers 2026 service interruptions and unavailable timetable images. Older pandemic-era schedules are not treated as current service. |
| 33 | Service from 05:00 to 21:00 | **SVG estimate not promoted to current hours.** The SVG supplies no current operator timetable. The separate northern review considers 2026 service interruptions and unavailable timetable images. Older pandemic-era schedules are not treated as current service. |
| 34 | Journey of 1.5–2 hours | **SVG estimate not promoted to a current duration.** The SVG supplies no current operator verification for this estimate. The separate northern review considers the available 2026 evidence; older pandemic-era schedules do not establish current journey times. |
| 35 | Faster ABC, Elite and ACN coaches from E via the toll road | **Existing services require route-specific road evidence.** Dated coach records exist. A toll-road or free-road variant must match the particular operator and offer. Neither a toll-road routing for every carrier nor a guaranteed one-hour journey is inferred. |

## Central Camionera access and A–E boarding references

| No. | SVG claim | Review result and evidence |
| --- | --- | --- |
| 36 | Centro C → Central Camionera minibus | **Service lead retained; identity unresolved.** The 2025 guide describes a local minibus from Constitución between 2nd and 3rd streets but names no operator. It may overlap the historical full Ruta 2 corridor or another local route. No additional service family or computed road line is invented. |
| 37 | Vía Rápida from Constitución | **Road choice remains unverified.** The guide supplies a boarding lead, not the streets actually traveled. The computed SVG path is insufficient to establish a fixed Vía Rápida itinerary. |
| 38 | Minibus fare of approximately 20 MXN | **Tentative estimate; current fare unverified.** The SVG and guide estimate lacks a dated operator or offer verification. It is not imported as a fixed current fare. |
| 39 | Minibus journey of 20–30 minutes | **Tentative estimate; running time unverified.** The SVG and guide estimate lacks a dated operator or offer verification. It is not imported as a measured current running time. |
| 40 | Uber fare of approximately 200 MXN | **Tentative estimate; current quote unverified.** The SVG and guide estimate is not a dated ride quote. It is not imported as a fixed current fare. |
| 41 | A: Playas vans at Calle 3 and Miguel F. Martínez | **Named rank lead retained without coordinates.** An independent directory corroborates the street intersection. The exact point, side of the street, frontage and current service assignment remain unresolved, so no station point is invented. |
| 42 | B: Madero between 3rd and 4th streets also serves Suburbaja | **Operator assignment remains unverified.** The Rosarito guide’s B marker cannot automatically locate Suburbaja. Specific Suburbaja sources and the separate northern review govern its actual terminal. |
| 43 | C: Playas bus and Central van on Constitución between 2nd and 3rd streets | **Block reference retained without coordinates.** The public guide confirms a generic minibus toward the main terminal. The exact Ruta 2 base, frontage and current assignment remain unverified. The block is not converted into a city-centre point or a fabricated platform. |
| 44 | E: main Central Camionera | **Existing terminal enriched.** The existing terminal reference now includes the source-qualified local minibus access lead. It remains a terminal reference, rather than a bus bay or nearby SITT station. |

## App dispatch in Rosarito

| No. | SVG claim | Review result and evidence |
| --- | --- | --- |
| 45 | Uber available in Rosarito since 2025 | **Updated using launch and operator sources.** The official April 10, 2025 launch and current Uber Rosarito page supersede the older guide’s ban claim. They do not guarantee that a vehicle will be available or define a verified service polygon. |
| 46 | DiDi available in Rosarito since 2025 | **Updated as a reported activation.** An April 2, 2025 report attributes activation to IMOS. Current coverage from a primary company source and live vehicle availability were not verified. |

## Payment, fares, omissions and map interpretation

| No. | SVG claim | Review result and evidence |
| --- | --- | --- |
| 47 | All vans and city buses accept only cash in pesos | **Blanket rule rejected.** Payment rules differ by service, including cards on trunk and corridor services and other eligible products. The cash-only statement is not applied across the network. |
| 48 | Say “Bajan” or “Aquí, por favor” to alight | **Language advice retained as advice.** These phrases do not establish permission to alight anywhere. Stopping restrictions remain specific to each route. |
| 49 | Read the destination on the windshield | **Qualified identification advice.** Destination signs can help identify named shared routes. The advice does not establish that every operator lacks route numbers. |
| 50 | Azul y Blanco increased its fare to 20 MXN in August 2026 | **Date and scope corrected.** The October 19, 2026 ZETA report describes 20 MXN on selected long routes since July 2026 and a general 18 MXN fare since January 2025. It attributes authorized 12–16 MXN classes to IMOS. No universal legal 20 MXN fare or exact Ruta 2 price is certified. |
| 51 | SITT has few buses, so it is not shown | **Existing sourced service retained.** The SVG’s selective omission does not establish the absence of service. The sourced trunk family remains in the inventory; fleet, frequency and source conflicts are reviewed separately. |
| 52 | Walk from the border to D or the Arch in daylight, using the signed direct route | **Access narrative; walking path unverified.** The guide gives dated pedestrian directions. No legally verified walking geometry or promised 5–8- or 15-minute transfer is imported. Barrier and crossing conditions remain unverified, and a safety color is not an operating condition. |
| 53 | Never alight beside the road between towns | **Safety advice does not establish a legal restriction.** The SVG recommendation is not converted into a public transport boarding or alighting ban. Independently sourced intermediate calls and flag-down reports retain their own qualifications. |
| 54 | Last ABC buses depart at approximately 21:00 | **Historical, terminal-specific claim.** The May 2025 guide gives 21:05 outbound and 20:30 return; other terminals and service classes may differ. No universal current last departure of 21:00 is inferred. |
| 55 | Valle de Guadalupe has no practical bus; a tour is the only option | **Blanket absence claim rejected.** The inventory already contains the sourced Vigía Ensenada–Francisco Zarco–El Porvenir public corridor. Winery access beyond that corridor, a usable current calendar and journey practicality remain unresolved. The blanket claim that there is no public bus is unsupported. |
| 56 | CBX airport bridge shown as a border crossing | **Existing restricted bridge retained.** CBX remains separately recorded with its flight and ticket eligibility requirements. The SVG symbol does not establish an unrestricted pedestrian crossing. |
| 57 | La Bufadora shown on the regional tourist map | **Attraction marker is not a transit route.** The SVG marks a point of interest without verifying a boat, shuttle or bus service. Public access can be investigated separately; the marker alone does not justify adding a route. |
| 58 | Postal-code safety colors, red zones and crime advice | **No factual safety overlay added.** These are subjective visitor ratings rather than a verified crime-rate dataset. Source credits and mapped areas do not establish transport security, so no risk colors are attached to route geometry. |
| 59 | 39 numbered attractions and a winery “tour only” marker | **Tourist markers are not fixed transit services.** The markers do not establish public transport stops or offered point-to-point services. No tour provider, date or public-seat offer is supplied. |

## Related finding and source records

Following the app-dispatch leads also identified **EibyTaxi**, whose primary publisher city list names Tijuana, Ensenada and Rosarito. Its terms distinguish the platform from the taxistas who carry passengers. This is one additional dispatch-service record, without an invented fixed route, service polygon or fare. It is a related discovery rather than a 60th claim from the SVG.

The complete claim-to-source links are in `research/safety_map_review/claim_reconciliation.json`; reconstruction methods, remaining gaps and integration instructions are in `research/safety_map_review/CHECKPOINT.md`. Original SVG artwork, subjective safety ratings and third-party page images are excluded from canonical route geometry.

The principal publications used for the corrections are the [2024 Rosarito guide](https://wheretheroadforks.com/how-to-travel-from-tijuana-to-rosarito/), [2025 Ensenada guide](https://wheretheroadforks.com/how-to-travel-by-bus-from-tijuana-to-ensenada/), [official 2020 Rosarito transport response](https://www.rosarito.gob.mx/transparencia/archivo/2020-08/11-de-marzo-2020%2C-00322520%2C-recorridos-de-transporte-publico-colectivo.pdf), [August 16, 2024 Primo Tapia report](https://ecosderosarito.com/insuficiente-el-transporte-publico-a-primo-tapia-2/), [official Uber launch notice](https://www.rosarito.gob.mx/10mo/nota/COMROS-2025-172) and [October 19, 2026 Azul y Blanco fare report](https://zetatijuana.com/2026/10/azul-y-blanco-continua-violando-normativa-con-incremento-de-18-y-20-pesos-sin-autorizacion/).

<!-- Exact claim dispositions, unchanged from claim_reconciliation.json:
1. smr_claim_playas_van | already_retained_identity_boarding_qualified
2. smr_claim_playas_bus2 | corrected_material_mode_reconciliation
3. smr_claim_playas_road | source_specific_geometry_not_svg_route
4. smr_claim_playas_fare | unverified_svg_compound_estimate_not_promoted
5. smr_claim_playas_headway | unverified_svg_compound_estimate_not_promoted
6. smr_claim_playas_window | unverified_svg_compound_estimate_not_promoted
7. smr_claim_playas_duration | unverified_svg_compound_estimate_not_promoted
8. smr_claim_playas_return | retained_as_qualified_destination_advice
9. smr_claim_ros_minibus | existing_family_enriched
10. smr_claim_ros_madero | new_located_reference
11. smr_claim_ros_constitucion | qualified_tentative_alternative
12. smr_claim_ros_road | qualified_source_route_variant
13. smr_claim_ros_fare | unverified_current_estimate
14. smr_claim_ros_fill | added_qualified_demand_dispatch
15. smr_claim_ros_duration | unverified_svg_estimate
16. smr_claim_ros_spine | qualified_reported_flagdown
17. smr_claim_southern_colectivo | new_taxi_identities_and_existing_bus_enrichment
18. smr_claim_southern_stops | exact_stopping_pattern_unresolved
19. smr_claim_southern_fare | fare_unknown
20. smr_claim_abc_corridor | new_missing_corridor_family
21. smr_claim_abc_linea | located_existing_terminal_lead
22. smr_claim_abc_tollroad | source_supported_approximate_corridor_separate_patch
23. smr_claim_abc_frequency | historical_guide_windows_preserved
24. smr_claim_abc_ros_time | old_report_not_current_measurement
25. smr_claim_abc_ros_fare | historical_guide_quote_not_current
26. smr_claim_abc_ens_duration | added_source_qualified_reported_duration
27. smr_claim_abc_ens_fare | historical_source_quote_added
28. smr_claim_abc_ticket | qualified_reported_ticketing
29. smr_claim_central_coach_brands | existing_brands_terminal_specificity_unresolved
30. smr_claim_suburbaja_service | existing_service_source_conflict_retained
31. smr_claim_suburbaja_roads | existing_source_specific_geometry
32. smr_claim_suburbaja_hourly | unverified_svg_estimate_not_promoted
33. smr_claim_suburbaja_window | unverified_svg_estimate_not_promoted
34. smr_claim_suburbaja_duration | unverified_svg_estimate_not_promoted
35. smr_claim_tecate_coaches | existing_coach_services_need_pattern_specific_roads
36. smr_claim_central_minibus | qualified_unresolved_identity_retained
37. smr_claim_central_path | unverified_svg_road_choice
38. smr_claim_central_fare | tentative_source_estimate_not_current_quote
39. smr_claim_central_time | tentative_source_estimate_not_current_quote
40. smr_claim_central_uber_fare | tentative_source_estimate_not_current_quote
41. smr_claim_boarding_a | unlocated_named_rank_lead
42. smr_claim_boarding_b_suburbaja | operator_assignment_unverified
43. smr_claim_boarding_c | unlocated_block_reference
44. smr_claim_boarding_e | already_mapped_terminal_enriched
45. smr_claim_uber_rosarito | updated_with_primary_launch_and_operator_sources
46. smr_claim_didi_rosarito | updated_as_reported_activation
47. smr_claim_all_cash_only | overbroad_not_applied_network_wide
48. smr_claim_bajan_phrase | language_advice_not_service_evidence
49. smr_claim_windshield_destination | qualified_service_identification_advice
50. smr_claim_azul_fare_august | date_and_scope_overbroad
51. smr_claim_sitt_omitted | existing_valid_service_retained
52. smr_claim_border_walk | narrative_access_no_verified_path
53. smr_claim_stay_bus_between_towns | subjective_safety_advice_not_legal_restriction
54. smr_claim_last_abc_21 | historical_terminal_specific_claim
55. smr_claim_guadalupe_no_bus | overbroad_absence_claim_rejected
56. smr_claim_cbx_border | existing_restricted_bridge_retained
57. smr_claim_bufadora_marker | attraction_not_invented_transit_route
58. smr_claim_safety_polygons | outside_transit_network_no_factual_safety_overlay
59. smr_claim_tourist_sights | not_fixed_transit_routes
-->
