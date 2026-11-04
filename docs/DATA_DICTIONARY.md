# Data dictionary and evidence model

`data/canonical.json` is the lossless canonical record. CSVs use UTF-8, a comma delimiter and quoted text. Arrays and objects are JSON-encoded inside CSV cells. An empty CSV cell corresponds to a missing/null value; it does not mean zero or “no service.” The GeoPackage retains normalized attribute tables alongside its spatial layers.

## Identities and relationships

Each table uses a stable internal `id`. Original IDs, aliases, source versions and source attributes remain separate fields. A route record identifies a service family or a retained source identity; it is not necessarily an independently reconciled active route. An unresolved operator group is not a verified legal company.

| Parent key | Referencing fields |
| --- | --- |
| `operators.id` | `routes.operator_id` |
| `routes.id` | `route_patterns.route_id`, route-level fare and evidence references |
| `route_patterns.id` | `pattern_stops.pattern_id`, `departures_or_frequency_bands.pattern_id`, `stop_times.pattern_id`, `travel_time_estimates.pattern_id` |
| `stops.id` | `pattern_stops.stop_id`, applicable timepoint and transfer references |
| `service_calendars.id` | Calendar references on trips, timing rows and exceptions |
| `crossings.id` | Explicit crossing references where the facility is established |
| `sources.id` | `source_ids` arrays and field-level evidence references |

Optional references may be null. Shared names or nearby coordinates do not justify merging platforms, terminals, opposite directions or locations separated by a barrier. Do not create a reverse pattern by reversing a line unless source evidence supports that direction.

## Tables

| Table | Meaning and interpretation |
| --- | --- |
| `operators` | Operating organizations, marketed brands and explicitly unresolved identity groups. |
| `routes` | Names, source IDs, aliases, mode, operator, geography, service status, eligibility and passenger notes. |
| `route_patterns` | Direction, branch, stopping pattern or source trace; geometry and its quality are separate from service status. A source out-and-return trace may remain one unsplit circuit. |
| `stops` | Named boarding places, terminals, platforms, landmarks, localities and airport/reference points. `location_type` and `location_precision` distinguish them; unlocated records remain null. |
| `pattern_stops` | A pattern's relationship to a stop. `stop_sequence` is retained only when supported; a GIS association alone does not establish order or boarding permission. |
| `service_calendars` | Source applicability, dates and weekday flags. Null weekday flags mean unknown. A single-date booking offer is not weekly recurrence. |
| `calendar_exceptions` | Exact-date additions/removals. Imported GTFS exception values retain their source meaning: 1 adds service and 2 removes it. |
| `departures_or_frequency_bands` | Exact dated departures, trip templates, service windows, published headways and attributed reports. Interpret `evidence_type`, calendar/date, time zone and status together. Rows are not a daily departure total. |
| `stop_times` | Supported timepoints and original source clocks, including COMUNDER's published stop/time records. A source time regression is a conflict; it is not silently converted to an overnight trip. |
| `published_stop_time_lists` | Location-specific clock lists whose through-trip alignment may be unknown, such as some CBX tables. Do not pair adjacent location lists into invented journeys. |
| `travel_time_estimates` | Duration in minutes, scope, method and provenance. Published scheduled elapsed times are not observations of reliability. Estimates require documented inputs and assumptions. |
| `fares` | Amount or range, currency, passenger category, payment rules, date applicability and evidence. An undated fare is not a current quotation; a booking price with no seats may not be purchasable. |
| `transfers` | Evidenced interchange relationships and any supported walking/eligibility conditions. An empty table means no defensible record was established, not that no transfers exist. |
| `crossings` | Ports and access facilities, direction-specific conditions/hours and restricted bridge eligibility. A linked live-wait page is not an average wait. |
| `sources` | URL, title, retrieval status/date, publication or effective date when known, locator, rights, checksum and interpretation. Retrieval date does not update old operating information. |
| `field_evidence` | One-to-many support for a substantive field or coherent field group, retaining source IDs and interpretation. Generated links are an index to already cited evidence, not additional independent confirmation. |
| `gaps_and_conflicts` | Affected entity/scope, unresolved claim, conflicting facts, missing information, source accessibility and required next action. |
| `booking_queries` | Exact origin/destination/date queries, execution status, response classification and checksums. Planned but unexecuted queries remain outstanding work. |
| `reconciliation` | Alias mappings, source comparisons and inclusion/merge decisions. Resellers or repeated publications do not create extra departures. |
| `source_route_records` | Lossless original source route records retained after alias reconciliation. These preserve original operators and attributes; they do not add canonical routes. `operating_operator_id` and `authority_operator_id` distinguish the vehicle operator from a marketed public program where evidence allows. |
| `inventory_leads` | Discovered services/operators requiring identification, verification or mapping. |
| `exclusions` | Meaningful out-of-scope services, closed/private operations and malformed source records, with reasons and evidence. |
| `border_wait_snapshots` | Captured waits only when an actual timestamp/direction is recorded. A snapshot is neither a typical wait nor a transfer guarantee. |
| `source_coverage_observations` / `discovery_log` | Research observations, checked leads and source status. Derived coverage matrices are in `audits/`. |

Additional source-specific columns retain their literal meaning and original attributes. `audits/column_catalog.csv` lists actual delivered table columns and non-null counts. A source-specific field is not discarded merely because other operators do not supply an equivalent field.

## Geometry, coordinates and units

All delivered spatial coordinates use **WGS84, longitude then latitude**, in decimal degrees. Source CRS and transformations remain documented. Projected source eastings/northings must not be interpreted as KML longitude/latitude.

| `geometry_class` | Meaning |
| --- | --- |
| `source_vector` | Preserved source linework; no independent claim of current operation or surveyed accuracy. |
| `digitized` | Traced from a map/image with a documented method and control information. |
| `text_reconstructed` | Reconstructed from an evidenced written itinerary. |
| `approximate_corridor` | Supported broad corridor, with positional uncertainty explicit. |
| `schematic_connection` | A connection diagram, not a traveled road, flight path or navigated boat track. |
| `unknown` | No defensible line geometry; retain the record and any independently located points. |

An airport reference point, an approximate published address/map center, a station-footprint representative point and an actual platform have different precision labels. Displayed decimal places do not establish positional accuracy. Unknown stop coordinates are never filled with a city's centroid.

GeoPackage spatial layers are `route_geometries`, `located_stop_points` and `statistical_geography`. Normalized tables preserve unlocated records as well. A source MultiLineString may deliberately retain discontinuities rather than bridge them with unsupported segments.

Headways and durations use minutes. Distance fields ending in `_m` or `_meters` use metres; other source units remain explicit. Fares retain their currency, normally ISO 4217 codes such as MXN or USD. Zero is valid only when sourced, such as an explicitly free eligible service.

When a primary tariff prints only a currency symbol, `currency` remains null. `currency_symbol_original`, `amount_original` and explicit fare/source currency qualifications preserve the printed fact without assigning an ISO code. The validator accepts this case only with matching original numeric text and traceable, dated source provenance; unexplained missing or unsupported currencies still fail. TaxiGAP's `destination_labels_original` are tariff labels, not boarding stops or service-area polygons. Its unspecified billing unit, effective date and overlapping source capacity ranges remain qualified; amounts must not be assumed per passenger or current quotations.

## Evidence, status and time

The principal timing evidence types are `published_timetable`, `published_frequency`, `observed`, `reported`, `estimated` and `unknown`. No field observations were collected for this delivery. Additional source codes, such as `booking_quote`, `published_roster` or `historical_timetable`, retain their specific meaning. A published timetable does not establish observed reliability.

Operational status, source age, geometry confidence, timing confidence, eligibility and reuse rights are independent dimensions. “Historically documented,” “source inaccessible,” “unresolved,” “no service found after a recorded search” and “confirmed not operating” must remain distinct. Unknown accessibility is not either accessible or inaccessible. Vehicle accessibility does not establish accessibility at every served stop.

Dates use ISO `YYYY-MM-DD` after normalization; original date strings remain where useful. Clocks normally use `HH:MM:SS`. Official GTFS values beyond `24:00:00` retain their service-day meaning and must not be reduced modulo 24 before dates are applied. Calendar exceptions and date-specific IANA time-zone offsets control elapsed-time calculations.

Baja California, Sonora, Arizona and Baja California Sur must not be assigned one hard-coded UTC offset. The November 1, 2026 clock change is relevant to this research window. Ambiguous ASG Guerrero Negro clock conventions leave affected elapsed durations null. Waiting, terminal layover, check-in, walking, border processing and in-vehicle time are separate quantities unless an explicit source says otherwise.

Historical Suburbaja timetable rows are identified by `historical_only_do_not_use_for_current_travel`. Source conflicts and missing service-day conditions remain visible. “Departs when full” is not converted into a guaranteed frequency, and office opening hours are not endpoint departures.

The continuation preserves `arrival_time` separately from `departure_time` when the source labels the distinction, including COLEF's **Llegada** and **Salida** tables. A published arrival is not an assumed departure. A weekday flag with unknown term bounds establishes the published weekday wording, not guaranteed operation on a particular date.

`source_route_records` also retains dated procurement configurations. `procurement_package`, `procurement_planned_end_date`, `contracted_provider_id` and `contracted_provider_reference` describe the specific award or specification. They do not replace a current operating company or timetable. The COMUNDER award covers package 1 only; procurement prices are not passenger fares. Reused route numbers with changed endpoints remain source-specific configurations.

Mapped taxi/base references retain `source_timestamp`, `source_version`, `source_tags` and their actual source coordinates. A recent country snapshot does not make an old feature a recent survey. Stop-level `canonical_layer` selects the point's single visualization home: 10 for optional rank/base references and 13 for unresolved classification conflicts. These points do not create fixed routes or invented service areas. `point_inventory_count` in the coverage audit counts unassigned source facilities separately from route records and operator totals.
