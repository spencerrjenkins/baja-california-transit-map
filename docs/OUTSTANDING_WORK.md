# Outstanding work and completeness limits

An exhaustive claim is not justified. The dated 534-route report has not been reconciled to a current roster with compatible counting rules. Route inventory records include old services, branches, unresolved source identities and possible duplicates. The denominator for distinct active route families remains unknown.

The exact machine-readable registers are `tables/gaps_and_conflicts.csv`, `tables/inventory_leads.csv`, `tables/booking_queries.csv` and `tables/reconciliation.csv`. `audits/service_inventory.csv` accounts for retained routes; the municipality/mode/operator and boundary/operator/direction audits expose coverage gaps. Unknown or inaccessible cells are not confirmed absence of service.

## Expanded revision completed on November 2

The initial export was materially incomplete. The expanded revision restores the 121 published Pasajero line parts and all 12 located Rutea MX paths, corrects contemporary catalog layer placement, and makes dense stop labels appear on selection/hover. The Ensenada alignment audit checked 772 source associations: 770 within 30 metres and two within 78 metres; original coordinates were retained.

Additional research reads all 33 public Tijuana en Ruta detail records, reconciles the Ruta664 catalog, recovers official Ensenada street itineraries, and adds dated coach offers and approximate evidenced highway sections. Older concession lines remain historical; marketed offers do not become independent vehicle runs. These additions address omissions in the initial map, while the work below remains necessary for a defensible exhaustive claim. See research revision checkpoints and the machine-readable gap register for source-specific dispositions.

## Work required for stronger claims

1. **Establish the current statewide inventory.** Obtain the IMOS roster for all seven municipalities, with legal operator, concession and route IDs, active/inactive amendments, branches, directions and an explicit definition of what a route total counts. Reconcile the 534-route benchmark against its actual date and scope. Obtain digital derroteros in their original CRS and written reuse conditions. Do not create missing lines to reach a target count.

2. **Reconcile northern local networks.** Match Tijuana's shared taxi, calafia and bus catalog records to operators and permits, including night and short-turn variants. IMPLAN's legacy transport GIS host failed DNS resolution; a current vector endpoint is needed. Resolve SITT's conflicting general service windows and specific departure image, its duplicated Sunday noon label, unverified return departures and current feeder/station roster. Confirm whether T102 and A405 operate. See `gap_sitt_departure_conflict`, `gap_sitt_feeders` and `gap_implan_gis`.

3. **Complete Tecate and Rosarito branches.** Valle de las Palmas lists five route groups but its public map has two traces. El Hongo lists six groups, claims twelve routes and has two traces; the La Rumorosa trace's map number conflicts with the website. Confirm Cerro Azul's one-way pilot after its June/July trial and whether reverse service began. Reconcile Rosarito's older bus/taxi tables, the unnamed four-route Santa Anita–Centro Cívico group and proposed Santa Fe local service with current operation. Confirm Ruta 13's Parque Esperanto endpoint and Villa del Campo–Andalucía boarding points. See `gap_hongo_map_numbering`, `gap_tecate_cerro_azul_pilot`, `gap_rosarito_unnamed_four` and `gap_santafe_local_request`.

4. **Replace obsolete Suburbaja timing evidence.** Pandemic-era timetable images, including the toll-road table effective October 5, 2020, are historical evidence. Obtain current calendars and both-direction departures for toll-road, free-road, El Hongo and Ensenada services. The February 2026 airport graphic gives six clock departures but no service-day calendar, fare, running time or exact airport boarding bay. Confirm representative weekdays, weekends, holidays and a second upcoming week. Resolve Ensenada Central versus Calle Sexta terminal assignment. See `gap_suburbaja_historical_timetables` and `gap_suburbaja_airport_calendar`.

5. **Finish rural, southern and valley discovery.** Priorities include the Mexicali agricultural valley, Ciudad Morelos, Los Algodones, Guadalupe Victoria, Ojos Negros, Valle de la Trinidad, Camalú, Vicente Guerrero, San Quintín/Lázaro Cárdenas, El Rosario, Cataviña, Punta Prieta, Bahía de los Ángeles, Jesús María, southern state-line approaches and San Felipe's coastal settlements. Verify flexible flag-down and departures-when-full services without inventing fixed stops or headways. A blank online trip-planner result does not establish that a locality is unserved.

6. **Complete coach and air booking verification.** Execute remaining recorded queries in both directions for weekdays, Saturday, Sunday, a second upcoming week and announced seasonal changes. Classify sold out, not yet on sale, unavailable online and not operating separately. Identify the actual operator behind resellers and brands. Preserve full advertised endpoints, external portions, traversed jurisdictions, stopping patterns, service classes, local boarding restrictions and same-vehicle versus transfer conditions. Unrelated multi-transfer booking suggestions are not direct routes.

7. **Resolve eligibility services and source conflicts.** Confirm COMUNDER school dates, missing 404/405 evening patterns and source time/coordinate errors. Obtain the current Violeta roster, eligibility rules, frequency bands and stop accessibility. Reconcile overlapping publications before counting separate route families. Investigate qualifying disability, older-adult and community services without treating closed employee or school contracts as public transport. Correct source errors only with evidence, retaining the original values and interpretation.

8. **Complete island, regional air and maritime access.** Resolve ASG Guerrero Negro's clock convention, any “TIJ” flight-name versus boarding ambiguity, check-in deadlines, baggage, offered fares and island ground connections. Guerrero Negro airport is physically in Baja California; the nearby town is in Baja California Sur. Check small-aircraft scheduled seats, seat-based air taxis and whole-aircraft charter separately. Verify whether any boat operator actually sells individual passenger carriage to Baja California/island endpoints; private or freight vessels do not qualify merely because they travel there.

9. **Close remaining modal investigations.** Resolve passenger boats, public bike/scooter systems, tourist rail and other publicly bookable excursions by municipality. A listing, administrative permit, freight track or reactivation proposal is not an operating passenger service. Confirm any train with dated offered departures and current boarding information. Keep closed tours distinct from useful point-to-point service and unresolved status distinct from statewide absence.

10. **Verify every border facility and interchange.** Recheck direction-specific access and hours at San Ysidro/Puerta México, pedestrian facilities, Otay Mesa, Tecate, Calexico West/East, Los Algodones/Andrade and CBX, plus any newly operational crossing. Locate actual entrances, stops and legal walking paths; do not merge across fences, freeways or security barriers. Verify CBX flight/ticket windows and separate bus tickets. Record actual through-vehicle, compulsory change-of-vehicle and pedestrian transfers separately. Timestamp captured waits and never use one snapshot as a typical processing time.

11. **Improve passenger-information and rights coverage.** Obtain dated fares, payment/concession rules, low-frequency departures, actual running times, luggage/bicycle rules and separate vehicle/stop accessibility. Dated field observations would strengthen current-operation and reliability claims; none were collected here. Clarify reuse conditions for sources with unspecified terms, or reconstruct geometry independently from permitted sources with documented control points. Preserve authoritative source inputs and run the full build and validation after changes.

## Prepared data request — not sent

Request the following from IMOS, municipalities, operators and relevant airport/port authorities:

- Current route roster and counting definition; route/concession IDs, legal operator, marketed brand, aliases, status, branch and direction.
- Digital derroteros and original CRS; full geographic extent, source versions, stop/platform inventories, legal entrances and public boarding restrictions.
- Calendars, exceptions, first/last endpoint departures, all low-frequency departures, headway bands and school/seasonal conditions.
- Running times, border/check-in components, fares and currencies, payment/reload options, concessions and eligibility.
- Vehicle and individual stop accessibility, assistance/registration requirements, baggage/bicycle rules and service alerts.
- Last update/verification dates and permission or terms for factual and bulk geometry reuse.

No messages, records requests, travel bookings, purchases or paid data acquisitions were made. The delivered inventory and scripts support continued public research; the records above identify the work required for a stronger completeness claim.
