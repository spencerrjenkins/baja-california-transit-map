# Passenger scenarios and practical review

Cutoff **2026-11-01**. Ordinary-service examples use **Monday 2026-11-02**; the island return example separately uses November 5. These are evidence checks, not booked journeys. **All 14 scenarios remain partial** because at least one essential boarding, access, timing, fare or transfer fact is missing. Unknown fields are stated explicitly rather than filled with guessed routes or waiting times.

The actual canonical input hash and exact schedule/pattern/stop/source IDs are preserved in `PASSENGER_SCENARIOS.json`; a flat review copy is in `PASSENGER_SCENARIOS.csv`. Exact dated agency-feed examples validate the indicated transit leg only. They do not independently confirm a vehicle operated or that the border approach/connection is usable.

| Scenario | Result | Main unresolved requirement |
| --- | --- | --- |
| Mexicali → San Luis Río Colorado, Sonora | Partial | Current operation and dated availability; Actual terminal/bay both ends |
| Mexicali → San Felipe | Partial | Primary current operator confirmation; Dated outbound/return departures |
| Ensenada → San Quintín | Partial | Current calendar and actual departures; All intermediate southern boarding points |
| Tijuana/Ensenada → La Paz, Baja California Sur | Partial | Dated November bookings both ways; BC–BCS corridor and all jurisdictions/boarding |
| San Ysidro/PedEast → MTS Blue Line | Partial | Mexican-side approach service; Exact pedestrian path/exit/platform transfer time |
| PedWest → MTS 906/907 border-area loop pair | Partial | Legal detailed walking path and transfer duration; Selected 906/907 trip and downstream direction |
| Otay Mesa → downtown San Diego on MTS 225 | Partial | Mexican-side approach service; Exact legal walking path and total journey time |
| Tecate → MTS 894 rural connection toward El Cajon | Partial | Legal port-to-stop path and crossing allowance; Mexican approach transport |
| Calexico West → IVT 1 toward El Centro | Partial | Current temporary facility operation and legal walking path; Correct trip fare zone and transfer rule |
| Calexico East → IVT Border Express | Partial | Exact pedestrian entrance/exit and legal path to East Port stop; Border Express fare category |
| Los Algodones/Andrade → YCAT Blue 5 → Yuma | Partial | Legal border exit → stop path/accessibility; On-request trip-specific eligibility/pickup handling |
| San Diego airport/Santa Fe Depot → CBX → TIJ flight | Partial | Valid shuttle calendar and trip pairing; Exact boarding bays and terminal walking/check-in times |
| Ensenada/El Ciprés ↔ Isla de Cedros on ASG | Partial | Exact check-in desk/deadline; Baggage/assistance/cancellation terms |
| ASG Guerrero Negro airport gateway: does it establish a BCS connection? | Partial | Airport → city public transport; State-line corridor/transfer and travel time |

## Mexicali → San Luis Río Colorado, Sonora

**Result:** Partial; a complete usable itinerary is not certified.

**Boarding:** Mexicali coach terminal feature is located, but TUFESA publishes multiple BC offices and the actual selected-trip boarding terminal/bay is unconfirmed. San Luis Costa de Oro stop is unlocated.

**Direction:** Outbound city pair explicitly listed by seller; return direction has its own pattern record but needs dated operator confirmation.

**Timing:** No defensible current departure, duration or headway. Seller summaries conflict between retrievals; do not calculate duration by subtracting Baja and Sonora clock times.

**Cost:** Unknown for a specific date/departure; changing reseller summary prices are not adopted as current fares.

**Transfers:** Directness and complete onward through-coach terminus unresolved; no invented San Luis transfer or state-line geometry.

**Eligibility and accessibility:** Unrestricted passenger coach category; reservation and wheelchair boarding conditions unknown. Verify exact trip with operator.

**Missing essentials:** Current operation and dated availability; Actual terminal/bay both ends; State-line corridor and intermediate boarding; Class-specific fare, timetable, full through endpoint and return pattern; Accessibility.

**Stable route IDs:** `ts_tufesa_reported_mexicali_slrc_plus`, `ts_tufesa_reported_mexicali_slrc_titanium`, `ts_tufesa_reported_mexicali_slrc_titanium_doble_piso`.

**Sources:** [Reservamos San Luis R.C. Costa de Oro route/class listings](https://www.reservamos.mx/central-autobuses/t-san-luis-rio-colorado-terminal-san-luis-r-c), [TUFESA coverage directory and public booking frontend](https://www.tufesa.com.mx/cobertura), [OpenStreetMap terminal features via one-time Nominatim queries](https://www.openstreetmap.org/copyright).

## Mexicali → San Felipe

**Result:** Partial; a complete usable itinerary is not certified.

**Boarding:** Central de Autobuses de Mexicali is located as a terminal feature; San Felipe terminal identity is retained without coordinates. A terminal opening-hours claim is not a departure timetable.

**Direction:** Reported outbound regional service; both operator/return patterns remain current operation unresolved.

**Timing:** Unknown current departure, operating days, frequency and in-vehicle duration.

**Cost:** Unknown current adult fare and payment method.

**Transfers:** No guaranteed bus or transfer is supplied. Actual road path and stopping places are unknown.

**Eligibility and accessibility:** Public coach eligibility; booking, luggage, check-in and wheelchair conditions unknown.

**Missing essentials:** Primary current operator confirmation; Dated outbound/return departures; Exact San Felipe boarding frontage; Fare and duration; Route shape and rural intermediate stops.

**Stable route IDs:** `ts_abc_reported_mexicali_san_felipe`, `ts_aguila_reported_mexicali_san_felipe`.

**Sources:** [Independent Mexicali central bus directory (claims checked July 2026)](https://mexicali.org/transporte/central-autobuses/), [ABC booking website](https://www.abc.com.mx/), [Autotransportes Águila booking website](https://autobusesaguila.com/).

## Ensenada → San Quintín

**Result:** Partial; a complete usable itinerary is not certified.

**Boarding:** Independent source names Riverol 1075, Ensenada; exact terminal point/bay is unverified. San Quintín ABC terminal is unlocated; never replaced with a town centroid.

**Direction:** Reported outbound city-pair; source stopping sequence and independent return evidence incomplete.

**Timing:** An undated secondary timetable exists, but no November operating calendar is confirmed. No current departure or running time is promised.

**Cost:** Unknown current fare/payment method.

**Transfers:** No transfer asserted; whether a selected coach continues beyond San Quintín and its full marketed endpoint remain unresolved.

**Eligibility and accessibility:** Public coach; accessibility, flag-down rules and seat reservation requirements unknown.

**Missing essentials:** Current calendar and actual departures; All intermediate southern boarding points; Exact boarding coordinates; Fares, accessibility and full through endpoint.

**Stable route IDs:** `ts_abc_reported_ensenada_san_quint_n`.

**Sources:** [Independent Ensenada terminal route/schedule directory](https://www.autobusesycamioneras.com/central-de-autobuses-ensenada.html), [ABC/Grupo Estrella Blanca public origin catalog](https://p625o1kova.execute-api.us-east-1.amazonaws.com/dev/api/v1/catalogs/origins?company=ALL&device=1).

## Tijuana/Ensenada → La Paz, Baja California Sur

**Result:** Partial; a complete usable itinerary is not certified.

**Boarding:** Tijuana central bus terminal feature is mapped. Ensenada Riverol 1075 address and La Paz Malecón terminal identity are retained as unlocated records; exact provider stop must be confirmed.

**Direction:** Outbound marketed segments retained. Return legs are independent unresolved patterns, not automatic reversals.

**Timing:** No November dated coach booking was established. The opened Busbud Águila page showed September 22 in content, so its clock times do not certify current service. Overnight arrival date/timezone and total duration unknown.

**Cost:** No current dynamic fare adopted.

**Transfers:** State-line road corridor, vehicle change/directness and full through terminus need confirmation. Los Cabos secondary wording does not prove Cabo San Lucas as the endpoint.

**Eligibility and accessibility:** Public coach; check-in, baggage and accessibility conditions unknown.

**Missing essentials:** Dated November bookings both ways; BC–BCS corridor and all jurisdictions/boarding; Actual complete through terminus; Vehicle changes and overnight/timezone elapsed time; Current fares.

**Stable route IDs:** `ts_aguila_reported_tijuana_la_paz`, `ts_abc_reported_ensenada_la_paz`, `ts_abc_reported_ensenada_cabo_san_lucas`.

**Sources:** [Busbud Águila Tijuana–La Paz marketed seat itinerary](https://www.busbud.com/es-us/autobus-tijuana-la-paz/r/9muc14-9s393w), [Independent Ensenada terminal route/schedule directory](https://www.autobusesycamioneras.com/central-de-autobuses-ensenada.html), [Autotransportes Águila booking website](https://autobusesaguila.com/), [ABC booking website](https://www.abc.com.mx/).

## San Ysidro/PedEast → MTS Blue Line

**Result:** Partial; a complete usable itinerary is not certified.

**Boarding:** Blue Line boards at its published San Ysidro Station platform point, separately from coach bus slips and international inspection. Confirm the northbound headsign UTC or America Plaza; stop/platform accessibility is field-specific in GTFS.

**Direction:** Mexico → US pedestrian entry is separate from a northbound US trolley ride. The return trolley has its own direction and stop pattern.

**Timing:** Illustrative Monday 2026-11-02: Blue UTC trip 19635488 leaves San Ysidro 08:04:00 and reaches UTC 09:27:00 (83 scheduled minutes, America/Los_Angeles). CBP posts PedEast/San Ysidro 24-hour northbound hours; no typical border wait is supplied. Owl 910 is a separate dated service, not assumed equivalent to daytime trolley.

**Cost:** MTS adult USD 3. PRONTO includes two-hour transfers; cash exact change on bus and a single-line/route ride without transfers. No Mexican leg fare or immigration/permit fee estimated.

**Transfers:** No through vehicle crosses into Mexico. Exact legal walking connection from inspection exit to platform is not certified or drawn; waiting and border inspection remain separate.

**Eligibility and accessibility:** Public MTS service; traveler must independently meet immigration/document requirements. Check current CBP page. No guaranteed connection.

**Missing essentials:** Mexican-side approach service; Exact pedestrian path/exit/platform transfer time; Date-specific border waiting; On-the-day operation/alerts.

**Stable route IDs:** `ts_mts_route_510`, `ts_mts_route_910`.

**Sources:** [MTS official GTFS generated 2026-10-27](https://www.sdmts.com/google_transit_files/google_transit.zip), [MTS fare chart](https://www.sdmts.com/fares/fare-chart), [CBP official Border Wait Times XML](https://bwt.cbp.gov/xml/bwt.xml).

**Exact example record IDs:** `ts_mts_trip_19635488`.

## PedWest → MTS 906/907 border-area loop pair

**Result:** Partial; a complete usable itinerary is not certified.

**Boarding:** Virginia Avenue Transit Center and direction-specific MTS stops are separate from PedEast and the Blue platform. Use the selected 906/907 stopping pattern; exact pedestrian facility path is not certified.

**Direction:** PedWest northbound entry and southbound return have distinct windows; do not treat the two loop routes as interchangeable.

**Timing:** CBP northbound PedWest hours 06:00–14:00; municipal 2026 bulletin gives southbound 15:00–23:00. A source Closed snapshot after-hours does not establish permanent suspension. Exact bus trip selection requires desired destination/time.

**Cost:** MTS adult USD 3 with PRONTO/cash conditions above; Mexican-side transport unknown.

**Transfers:** Pedestrian border crossing and US bus are separate. No straight-line transfer or guaranteed onward trolley connection.

**Eligibility and accessibility:** Public MTS; legal entry requirements separate. Confirm temporary crossing changes in the relevant direction.

**Missing essentials:** Legal detailed walking path and transfer duration; Selected 906/907 trip and downstream direction; Current crossing alerts and wait.

**Stable route IDs:** `ts_mts_route_906`, `ts_mts_route_907`.

**Sources:** [MTS official GTFS generated 2026-10-27](https://www.sdmts.com/google_transit_files/google_transit.zip), [MTS fare chart](https://www.sdmts.com/fares/fare-chart), [CBP official Border Wait Times XML](https://bwt.cbp.gov/xml/bwt.xml), [Tijuana municipal economic bulletin Vol 14, border connectivity 2026](https://sedeti.tijuana.gob.mx/docs/pdf/SIET/Vol14.pdf).

## Otay Mesa → downtown San Diego on MTS 225

**Result:** Partial; a complete usable itinerary is not certified.

**Boarding:** Use official Otay Mesa Transit Center stop point and selected headsign. The international pedestrian exit and the transit center are not merged into one stop.

**Direction:** Northbound pedestrian crossing, then wholly US bus 225 toward Downtown; 905/909 are separate useful US feeder alternatives, not assumed transfers.

**Timing:** Monday 2026-11-02 published 225 example: 08:09:00 Otay Mesa TC → 09:16:00 India St & CSt, 67 scheduled minutes, America/Los_Angeles. CBP posts 24-hour northbound passenger/pedestrian facility hours. Running time excludes border queue and walk.

**Cost:** MTS adult USD 3; PRONTO two-hour transfer policy, cash single ride/no transfer. No assumed Mexican fare.

**Transfers:** No MTS vehicle crosses into Mexico. Walking route and total interchange time unknown; no guaranteed interchange with 905/909.

**Eligibility and accessibility:** Public MTS; inspection/documents separate; wheelchair boarding depends on the specific stop/trip fields, not a generic fleet claim.

**Missing essentials:** Mexican-side approach service; Exact legal walking path and total journey time; Current border wait and service disruptions.

**Stable route IDs:** `ts_mts_route_225`, `ts_mts_route_905`, `ts_mts_route_909`.

**Sources:** [MTS official GTFS generated 2026-10-27](https://www.sdmts.com/google_transit_files/google_transit.zip), [MTS fare chart](https://www.sdmts.com/fares/fare-chart), [CBP official Border Wait Times XML](https://bwt.cbp.gov/xml/bwt.xml).

**Exact example record IDs:** `ts_mts_trip_19584255`.

## Tecate → MTS 894 rural connection toward El Cajon

**Result:** Partial; a complete usable itinerary is not certified.

**Boarding:** US boarding point Sr 188 & Tecate Mart (original stop 98117) is explicitly located in official GTFS. It is distinct from the port entrance. The stop records wheelchair_boarding=no; vehicle accessibility must be checked separately.

**Direction:** After a separate pedestrian crossing, use the published El Cajon-direction 894 trip. Do not reverse the Campo/Morena/Tecate branch shapes.

**Timing:** Illustrative Monday 2026-11-02: 11:21:00 Sr 188 & Tecate Mart → 12:48:00 Parkway Plaza TC, 87 scheduled minutes, America/Los_Angeles. Tecate northbound passenger/pedestrian hours 06:00–22:00. This sparse route is not converted to a made-up headway or expected half-headway wait.

**Cost:** MTS rural 894 adult USD 10; reduced USD 5 published in fare chart, eligibility proof required. No ordinary USD 3 fare assumption.

**Transfers:** Port → stop legal walking alignment/time unverified. No guaranteed bus departure after crossing; no invented connection from Baja local taxis/buses.

**Eligibility and accessibility:** Public rural MTS service. Specific boarding point is marked inaccessible in GTFS; do not infer accessible interchange from a vehicle alone.

**Missing essentials:** Legal port-to-stop path and crossing allowance; Mexican approach transport; On-the-day rural operating conditions.

**Stable route IDs:** `ts_mts_route_894`.

**Sources:** [MTS official GTFS generated 2026-10-27](https://www.sdmts.com/google_transit_files/google_transit.zip), [MTS fare chart](https://www.sdmts.com/fares/fare-chart), [CBP official Border Wait Times XML](https://bwt.cbp.gov/xml/bwt.xml).

**Exact example record IDs:** `ts_mts_trip_19591507`.

## Calexico West → IVT 1 toward El Centro

**Result:** Partial; a complete usable itinerary is not certified.

**Boarding:** US IVT boarding Paulin Avenue/3rd Street is located independently. CBP announced a temporary pedestrian facility at First Street/Heffernan Avenue from February 2026; verify actual exit and legal route. Do not use the no-loading frontage as a bus boarding point.

**Direction:** Mexicali → US pedestrian entry, then IVT 1 toward El Centro;21/31/32 are separately inventoried alternatives with their own dates/directions.

**Timing:** Monday 2026-11-02 example: IVT 1 trip 010103 serves Paulin/3rd at 08:20:00 and State/7th at 09:20:00 (60 scheduled minutes). Northbound crossing hours 24 hours. Geometry is uncertain for source short workings but actual stop times are retained.

**Cost:** IVT published local USD 1 / regional USD 1.25; the correct selected-trip zone category and total fare are not assigned here. ADA/discount fares have separate conditions.

**Transfers:** No guaranteed connection or surveyed walking path between temporary facility and IVT stop. Mexican approach fare unknown.

**Eligibility and accessibility:** Public fixed route; discounted senior/disability/Medicare rules require eligibility. Individual stop/vehicle accessibility unknown where unsupported.

**Missing essentials:** Current temporary facility operation and legal walking path; Correct trip fare zone and transfer rule; Border queue and total trip time; Mexican approach transport.

**Stable route IDs:** `ts_ivt_route_1`, `ts_ivt_route_5`, `ts_ivt_route_7`, `ts_ivt_route_8`.

**Sources:** [IVT official GTFS version 2026-08-27](https://schedule.ivtransit.com/gtfs/data.zip), [IVT fare chart](https://www.ivtransit.com/rider-information/fares), [CBP official Border Wait Times XML](https://bwt.cbp.gov/xml/bwt.xml), [CBP temporary Calexico West pedestrian facility notice (2026-01-31)](https://content.govdelivery.com/accounts/USDHSCBP/bulletins/4076030).

**Exact example record IDs:** `ts_ivt_trip_010103`.

## Calexico East → IVT Border Express

**Result:** Partial; a complete usable itinerary is not certified.

**Boarding:** Board at the actual GTFS East Port stop, not at an assumed highway shoulder or the Mexican port. The immigration facility and stop remain separate records.

**Direction:** Separate northbound pedestrian entry, then the specific East Port → Imperial Valley College trip. Some Border Express trips only loopto Calexico/return or terminate Paulin; headsign alone is insufficient.

**Timing:** Monday 2026-11-02 published example 240104: East Port 09:30:00 → Imperial Valley College 10:30:00 (60 scheduled minutes). Northbound facility hours 06:00–22:00. Full source loop does not establish this trip's exact traveled geometry; its directional line is suppressed.

**Cost:** Exact Border Express fare not established; general IVT fare table cannot automatically assign a new route category.

**Transfers:** No legal pedestrian facility → stop path or transfer time certified. No bus crosses the international boundary. Border waits not included in scheduled running time.

**Eligibility and accessibility:** Public service as advertised; accessibility, luggage and exact curb/bay unknown.

**Missing essentials:** Exact pedestrian entrance/exit and legal path to East Port stop; Border Express fare category; Trip-specific geometry and route variant; Border queue and actual operating conditions.

**Stable route IDs:** `ts_ivt_route_15`.

**Sources:** [IVT official GTFS version 2026-08-27](https://schedule.ivtransit.com/gtfs/data.zip), [IVT fare chart](https://www.ivtransit.com/rider-information/fares), [CBP official Border Wait Times XML](https://bwt.cbp.gov/xml/bwt.xml).

**Exact example record IDs:** `ts_ivt_trip_240104`.

## Los Algodones/Andrade → YCAT Blue 5 → Yuma

**Result:** Partial; a complete usable itinerary is not certified.

**Boarding:** Use published SR 186@Andrade Port of Entry (source stop 509), separately from border inspection. Choose the Andrade-served pattern, not the flex pattern that omits Andrade unless on-request conditions are met.

**Direction:** After a separate Mexico → US pedestrian crossing, ride the published Quechan Shuttle loop segment onward to Downtown Yuma. This is a US bus and does not cross into Mexico.

**Timing:** Monday 2026-11-02 example Blue 5 P_T 01: Andrade 09:58:00 → 2nd & Gila 10:17:00 in agency America/Phoenix time (19 scheduled minutes). The published Andrade departure corresponds to 08:58 California/Baja Pacific Standard Time on this date. Northbound port hours 06:00–22:00 are local California time; do not mix these clocks. Actual calendar exceptions include holidays; no weekday extrapolation.

**Cost:** YCAT one-way USD 2; day-pass USD 5 in producer feed. On-request fare/conditions require confirmation; no Mexican fare assigned.

**Transfers:** Port-to-stop legal walking path and queue allowance unverified. On-request pickup requires at least 30 minutes notice to YCAT(928)783-2235; ask driver after boarding for on-request drop-off. Do not assume every Blue 5 trip serves Andrade.

**Eligibility and accessibility:** Public service. The selected GTFS stop/trip records accessible boarding/vehicle, but the intervening border/sidewalk access has not been certified.

**Missing essentials:** Legal border exit → stop path/accessibility; On-request trip-specific eligibility/pickup handling; Dated border waiting and service alerts.

**Stable route IDs:** `ts_ycat_route_21`.

**Sources:** [YCAT producer GTFS version 20260319](https://rapid.nationalrtap.org/GTFSFileManagement/UserUploadFiles/11462/ycatfeed1.zip), [YCAT Blue 5 operating notes](https://www.yumaycat.gov/blue-5), [CBP official Border Wait Times XML](https://bwt.cbp.gov/xml/bwt.xml).

**Exact example record IDs:** `ts_ycat_trip_Blue 5 P_T01`.

## San Diego airport/Santa Fe Depot → CBX → TIJ flight

**Result:** Partial; a complete usable itinerary is not certified.

**Boarding:** Published Mexicoach addresses: SAN pickup 3355 Admiral Boland Way; Santa Fe Depot 1050 Kettner Blvd; CBX 2745 Otay Pacific Drive, San Diego. Geocoded frontage is approximate; exact bays unknown.

**Direction:** Wholly US shuttle toward CBX, followed by a separate paid southbound pedestrian bridge crossing into TIJ. Return TIJ → US bridge access has a different flight-related window.

**Timing:** Operator lists clock times for each stop, including SAN toward CBX 08:35,10:35,…20:35. Rows are not indexed into independently verified dated journeys and can conflict; no 25-minute shuttle duration or guaranteed flight connection is inferred. Bridge access to Mexico is within 24 hours before flight departure; to US within 2 hours after landing and before leaving baggage claim.

**Cost:** Shuttle fare unknown. CBX bridge ticket and airfare are separate; internal hidden JS price fields are not a fare source.

**Transfers:** Shuttle → bridge → airport are separate movements; no universal minimum check-in/wait allowance or guaranteed through ticket. US buses do not cross into Mexico.

**Eligibility and accessibility:** Bridge restricted to eligible TIJ airline passengers with boarding pass, separate CBX ticket and official travel documents. The US shuttle is not automatically restricted by the same rules; confirm operator ticket terms.

**Missing essentials:** Valid shuttle calendar and trip pairing; Exact boarding bays and terminal walking/check-in times; Shuttle/bridge current prices; Traveler-specific documentation and flight eligibility.

**Stable route IDs:** `ts_mexicoach_cbx_san_diego`.

**Sources:** [CBX shuttle provider tab timetables](https://www.crossborderxpress.com/en/cbx-shuttle/), [CBX current public frontend route table data](https://www.crossborderxpress.com/26b3237d43f6fa36d784b868087c481896cd6c73-f336ebc5b92fb748ec37.js), [CBX bridge access requirements](https://www.crossborderxpress.com/en/requirements/), [US Census public address-range geocoder (current benchmark)](https://geocoding.geo.census.gov/geocoder/Geocoding_Services_API.html), [CBP official Border Wait Times XML](https://bwt.cbp.gov/xml/bwt.xml).

## Ensenada/El Ciprés ↔ Isla de Cedros on ASG

**Result:** Partial; a complete usable itinerary is not certified.

**Boarding:** Use distinct Ensenada/El Ciprés and Isla Cedros airport records, not town centroids or Guerrero Negro city. Exact ASG check-in desk, baggage acceptance and airport-to-town transport remain unknown.

**Direction:** Separate dated outbound ENS → ICD and inbound ICD → ENS offers exist; no unsourced Tijuana boarding inferred from the longer flight label TIJ–ENS–ICD–GRN.

**Timing:** Published search offers: November 2 ENS 09:00:00 → ICD 10:40:00 (100 minutes, America/Tijuana; flight 635); independent November 5 return ICD 08:30:00 → ENS 10:10:00 (100 minutes). Snapshot seat inventory 8 outbound/5 return, not a reservation or flight operation observation.

**Cost:** Snapshot adult one-way quotes: outbound MXN 3750; return MXN 3750, including displayed taxes. Prices and seats can change; baggage/check-in/cancellation terms unverified.

**Transfers:** Air connections are schematic airport-to-airport lines, not flight tracks. No guaranteed ground transfer onto Cedros town or onward boat service. Shared flight journey IDs prevent counting same-aircraft market segments as independent flights.

**Eligibility and accessibility:** Public seat booking shown available at query time; check operator eligibility, assistance, identification and check-in rules. Wheelchair vehicle/terminal accessibility unknown.

**Missing essentials:** Exact check-in desk/deadline; Baggage/assistance/cancellation terms; Island airport ↔ settlement ground service; Current seat/price confirmation; Other island-air/boat operators and complete roster.

**Stable route IDs:** `core_asg_ensenada_cedros_guerrero`.

**Sources:** [ASG public dated flight search, November 1–28](https://www.asg.com.mx/api/api.php).

**Exact example record IDs:** `asg_flight_6809_2026-11-02_ENS_ICD`, `asg_flight_6838_2026-11-05_ICD_ENS`.

## ASG Guerrero Negro airport gateway: does it establish a BCS connection?

**Result:** Partial; a complete usable itinerary is not certified.

**Boarding:** Guerrero Negro airport is physically within Baja California in the current reference data. Guerrero Negro city is in Baja California Sur; do not silently equate airport and city.

**Direction:** ASG offers ENS/ICD/GRN segments, but an onward state-line ground movement is not established.

**Timing:** Date-specific ASG offer clocks are preserved. GRN timezone convention is unresolved, so elapsed time is deliberately null where a naive subtraction would be misleading. Zero online seats means no online inventory, not proof the flight does not operate.

**Cost:** Only actual query-specific nonzero fares are retained. No airport → city ground fare known.

**Transfers:** No public airport → Guerrero Negro city transfer, boat connection or BCS state-line path is assumed.

**Eligibility and accessibility:** Airport flight booking rules separate from onward ground service; accessibility/check-in unknown.

**Missing essentials:** Airport → city public transport; State-line corridor/transfer and travel time; GRN published timezone convention; Complete onward fare/boarding and dated availability.

**Stable route IDs:** `core_asg_ensenada_cedros_guerrero`.

**Sources:** [ASG public dated flight search, November 1–28](https://www.asg.com.mx/api/api.php).

## Source-feed distribution check

MTS and IVT explicitly permit use/reproduction/redistribution in their current developer/data agreements, subject to retained ownership, warranty and no-logo terms. YCAT feed redistribution permission was not established; **exclude the raw YCAT input-feed extract from the delivered ZIP**, while retaining its producer URL, checksum, validation report, retrieval instructions and attributed normalized factual records with the unresolved-rights note. The validator can be rerun locally after fetching the producer archive. Do not declare the whole compilation freely licensed.

[MTS agreement](https://www.sdmts.com/business-center/app-developers/terms-and-conditions), [IVT agreement](https://www.ivtransit.com/policies/gtfs-data).
