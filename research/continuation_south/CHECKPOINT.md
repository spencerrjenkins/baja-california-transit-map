# Southern continuation checkpoint — 2026-11-03

This checkpoint adds supported service information and a concrete stop/line correction. It does **not** establish a complete current rural roster or field-observed operation. Earlier November 2 retrieval dates are preserved; new requests retain November 3. The original November 1–28 audit remains distinct from the six sampled dates, including supplemental November 29.

The offline compiler produces `bundle.json`. It makes explicit patches against existing IDs, leaving the old bundles and authoritative geometry intact. Parent assembly must load `continuation_core` before this bundle because five shared `cc_src_comunder_*` IDs belong to the core checkpoint. This bundle does not overwrite the core route 27 source list or notes.

## New supported records

| Record | What the source supports | Material limits |
| --- | --- | --- |
| San Quintín Amilpa Route 03 | A July 2025 CEJUM announcement explicitly names Flores Magón–Nueva Era–Ejido Nuevo Mexicali, Transportes Fernando Amilpa S. de R.L. de C.V., passage by CEJUM and eligible free travel. | Ordinary public bus fare, precise stops, streets, frequency and current 2026 operation unknown. The existing 2019 concession lead is linked to one retained route. Legal San Quintín operator is kept separate from the generic Mexicali operator group. |
| Taxis del Pacífico → CEJUM | February 2026 announcement names free transport from Parque Lázaro Cárdenas to CEJUM for women needing violence-related services. Follow-up passengers show current appointment carnet; first visit does not require one. White taxis/red stripe/operator name. | Restricted benefit, not open free transport. Pickup frontage, dispatch, hours, wait time, return arrangement and accessibility unknown. Taxi layer and eligibility membership retained; no bus classification invented. |
| Costa de Oro Tijuana → Oaxaca | Public ordinary seller returns a 13:00 listing on November 3, 7, 8, 9, 16 and 29, Económico, MXN 3,616. Used carrier-specific terminal references supplied. | Seller same-day 15:00 / 120 minutes is impossible. All normalized arrival/date/day-offset/duration fields withheld. Departure is a published source clock, not independently validated operation. |
| Costa de Oro Tijuana → Puebla | Same six source dates, 13:00 and MXN 3,616, separate actual destination terminal. | Seller next-day 10:00 / 1,260 minutes is implausible; timezone convention unresolved. Arrival/duration withheld. The two markets are not asserted to be two unique full buses. |

The Costa de Oro quote uses `pricing.total_with_markup`, validated against the normal public listing showing **MXN 3,616**. Base 3,200 and markup 416 remain separate. Final checkout was not inspected. Original offer IDs, timestamps, duration fields and source result-created dates remain in attributed `source_route_records` and the sanitized `costa_offer_facts.json`. No trip/seat was selected. Result-created dates range back months, including March 27 for a November 29 Oaxaca listing, so availability 44 is a possibly cached listing snapshot, not live capacity.

The provider supplies no actual intermediate itinerary: `path=null`, `has_route_details=false`, zero-stop flags and `has_connections=false` do not establish nonstop operation, highway choice or a full through run. Three terminal objects actually used by positive offers are retained; unused response geography is excluded. Oaxaca/Puebla office coordinates from the carrier corroborate the seller references within 10 m. The carrier's erroneous Guadalajara point in Mazatlán is rejected.

## Stop/line correction and San Felipe calendar

Existing `ts_terminal_san_quint_n` now has the ABC directory reference point **30.52276271, -115.9304047**, address Carretera Transpeninsular 196, Nuevo Baja California, Lázaro Cárdenas. Directory record age and nearby OSM terminal corroboration do not certify present departures or a platform.

The existing approximate Ensenada–San Quintín lines ended about **4.805 km** north of this reference. Two **separate, explicitly approximate MEX1 terminal-approach segments** add 5.652 km outbound and 5.640 km inbound, independently following directed road topology. They retain 57/62 original OSM vertices, join the old road limit at identical original nodes and have maximum edges 559.760/449.782 m. The terminal point is not snapped; the final **89.498 m** of unsupported frontage is left undrawn. Old highway geometry hashes remain unchanged. This is no additional service or observed vehicle track.

For existing COMUNDER 601, original operator stop-time strings explicitly say **Friday 17:15 from UABC Central Mexicali to Oxxo Los Arcos San Felipe**, and **Sunday 17:15 reverse**. Two weekday-only calendars normalize that existing text; school-term boundaries, holidays and actual operation remain unknown. February 2026 tender part 7/page 17 specifies **17:00** for the same flows. Both clocks remain source-specific alternatives. The tender's planned December 18 end is not an actual service calendar. The Friday source geometry points opposite its ordered timepoints; it is preserved with the conflict exposed, not silently reversed.

## Search ledger and remaining leads

111 of 132 planned Reservamos parameters were executed: **12 positive listings, 97 empty results, one HTTP query error and one HTTP 429 publisher stop**. Collection stopped on Mexicali → Puebla, November 8; **21 parameters were unexecuted**. No request followed that stop. Scripts now preserve the cached stop when resumed. Empty responses are not service absence.

Normal ABC homepage displayed a WAF block. A distinct November 3 check of the ordinary Águila homepage returned HTTP 200 and the public origin catalog but also displayed “Request not allowed due to WAF block”; origin/destination input controls were absent. This path stopped before interaction or search. No cached carrier backend replay or access-control circumvention was used. Busbud San Felipe–Mexicali timed out; another southern query returned 507, and one web-tool request returned 403. These are failed queries, not cancellations. A 12Go query resolved La Paz, **Bolivia**; it was rejected for BCS analysis.

Six leads retain historical/secondary evidence without asserting new active services: Costa de Oro San Quintín–Tijuana, Oaxaca–San Quintín, historical southern network extent, conflicting San Quintín terminal positions, Vagos Tours and Transportes Turísticos San Francisco. Historical 2023/older published clocks are kept out of current schedule rows. Older Costa de Oro directory and seller San Quintín terminal coordinates differ by about 4.5 km; neither is promoted to a verified current boarding point.

Agricultural recruitment buses at Parque Lázaro Cárdenas/Mercado Alejandra are tied to hiring; public independent seat purchase is not established. Worker wages are not fares. El Rosario, Cataviña, Punta Prieta, Bahía de los Ángeles, Jesús María and San Felipe coastal last-mile services remain material operational-research gaps. Planning proposals and general tourist-boat access do not resolve them.

CEJUM addresses are documented, but exact CEJUM/park coordinates remain unlocated. The official RETYS embedded San Quintín map points to Tijuana and repeats for other offices; it is rejected rather than used as a pin. Office opening hours are not transport hours.

## Counts, validation and reproduction

The stable bundle contains **21 sources, three operators, four routes, six patterns, eight new stop references (three located), eight calendars, 12 dated listing schedules, 14 fares, 111 booking-query records, six inventory leads, nine gaps, three exclusions and 14 source-route records**. Two of six patterns have approximate geometry; four new services have none. Existing updates: one route's specific conflict fields, two patterns, one ABC terminal, two schedules, four stop-time calendar links and one inventory lead.

Run offline from the repository root:

```sh
.venv/bin/python research/continuation_south/scripts/compile_bundle.py
.venv/bin/python research/continuation_south/scripts/validate_bundle.py
```

`validation.json` reports 314 checks covering IDs, foreign keys, executed query counts and stop order, exact positive service-date matches, amount semantics, raw timing preservation and normalized arrival withholding, source-explicit weekdays, unchanged source geometry and original strings, terminal offsets, restricted zero fares and absence of request/session secrets. `sq_terminal_approach_audit.json` retains original geometry hashes and road references. `INDEPENDENT_REVIEW.md` records a separate agent’s successful read-only normalization/relationship comparison of the exact bundle SHA. An offline rebuild with private-cache reads blocked reproduced identical bytes. Recomputing those approaches requires the already-local licensed road graph; it is not needed for ordinary offline bundle compilation.

Useful sanitized delivery checkpoints: `bundle.json`, `CHECKPOINT.md`, `validation.json`, `costa_offer_facts.json`, `seller_query_index.json`, `seller_place_query_index.json`, `costa_display_check.json`, `aguila_access_check.json`, `sq_approach_patterns.json`, `sq_terminal_approach_audit.json` `PASSENGER_SCENARIOS.json`, `PASSENGER_SCENARIOS.md`, `INDEPENDENT_REVIEW.md` and `scripts/`.

**Do not distribute `cache/`.** It contains raw anonymous response/session headers, rejected map HTML with a public API key, source website assets, screenshots and original documents. No private cache is necessary to compile the retained factual bundle once `costa_offer_facts.json` exists. Source-specific rights remain with the sources; only attributed facts and licensed OSM geometry are included in delivery.
