# Independent expanded-release review

Review date: 2026-11-02. Status: **pass_with_documented_limits**.

The review independently recomputed spatial differences against unsimplified roads, checked dated event edges against retained factual source records, and compared fare/date/operator normalization directly with those records. It did not treat existing validator passes as the review result.

| Check | Records | Result |
| --- | ---: | --- |
| independent_unsimplified_road_comparison | 215 | pass |
| dated_regional_edges_backed_by_exact_retained_market_events | 313 | pass |
| clickbus_fares_against_retained_integer_cent_fields | 3872 | pass |
| odm_fares_explicit_dates_and_actual_operator_against_retained_fields | 4240 | pass |
| arrival_dates_and_cross_zone_elapsed_withholding | 5768 | pass |
| seller_offer_schedule_identity_and_explicit_clocks | 3872 | pass |
| violeta_alias_originals_preserved_without_family_duplication | 2 | pass |
| historical_and_unresolved_existence_routes_have_uncertain_home | 116 | pass |

The 215 approximate coach paths remain within 15m in EPSG:3857 of their retained road inputs; the longest drawn edge is below2km. This verifies rendering fidelity to the road reference, not the exact route of every bus.

3872 ClickBus factual quote rows and 4240 ODM market records were checked against their preserved original fare fields. Explicit calendar dates and actual returned ODM operator identity were retained. Repeated reseller quotes are snapshots, not extra buses.

Source-currentness, undiscovered operators, exact terminal entrances, unverified timezone display conventions and current rural/local rosters remain substantive limits. The detailed JSON records all metrics, failures and limits.
