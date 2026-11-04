# Expanded passenger scenario audit

Research cutoff: **2026-11-03**. Requested illustrative service date: **2026-11-03**. These are source-question checks, not promised itineraries. Dated offers apply only to their actual dates; every row retains essential gaps.

Canonical SHA256: `fd27e546fca616b1a473cbb0e1d8739d697cac982f721c3d733e8755b13a88df`. Reference validation errors: **0**.

## Ensenada: find Popular Juarez boarding points and their restored route line

**Boarding:** The source path is now present with 544 exact catalog coordinates. Popular Juarez — inicio/fin de recorrido (catálogo) [mg_ens_point_c96fc173cbbd]; located independent_catalog_point_unverified. Popular Juarez — punto 22 [mg_ens_point_b699fce2fee5]; located independent_catalog_point_unverified. Popular Juarez — inicio/fin de recorrido (catálogo) [mg_ens_point_ae739c6dcac2]; located independent_catalog_point_unverified. A mapped office/facility point does not establish a boarding entrance, bay, accessible path or legal walk. Catalog markers describe mapped boarding/end locations; they are not independently verified physical stations. The 772-association Ensenada audit found 770 within 30 m and 2 within 78 m, without moving source points.

**Direction:** Published source stop order is retained, but the path can combine directions or a circuit. Do not interpret the point sequence or reverse one polyline as a verified directional trip.

**Timing:** Undated catalog frequency record: first 05:00, last 21:40, reported 14-minute frequency. Weekday/weekend/holiday applicability and direction are unknown; no clock-face departures are invented for 2026-11-03.

**Cost:** Undated source quotes adult MXN 15.50 and student MXN 7.75; current validity, concession proof and payment method unverified.

**Transfers:** No transfer, legal walking link or minimum connection time is established from source point proximity.

**Eligibility/access:** Ordinary public category; exact curb, boarding sign and vehicle/stop wheelchair access unknown.

**Routes:** `mg_route_ens_popular_juarez`.
**Patterns:** `mg_route_ens_popular_juarez_catalog`.
**Stops:** `mg_ens_point_c96fc173cbbd`, `mg_ens_point_b699fce2fee5`, `mg_ens_point_ae739c6dcac2`.
**Schedule/frequency rows:** `mg_route_ens_popular_juarez_catalog_frequency`.
**Fares:** `mg_route_ens_popular_juarez_fare_adult`, `mg_route_ens_popular_juarez_fare_student`.

**Remaining essential gaps:** Current service-date applicability and operating reliability; Direction-specific boarding side and whether source endpoints are actual terminals; Current payment/concession rules and accessibility.

**Sources:** [RuteaMX Popular Juarez](https://ruteamx.app/rutas/popular-juarez), [XXII Ayuntamiento Ensenada: 2018 transport concession renewal, full named urban itineraries](http://transparencia.ensenada.gob.mx/doc/file25488s226d87.pdf).

**Finding:** The prior orphan-marker presentation is corrected: this catalog has both line and associated points. These geographic facts do not establish a travel-ready dated itinerary. End-to-end ready: **no**.

## Tijuana periphery: 5 y 10 → Natura por Pinos

**Boarding:** The restored Pasajero line gives the named 5 y 10–Natura por Pinos corridor and orange/white bus livery. The linked 5 y 10, Clínica 27 and Natura landmark records are retained; their coordinates/curb positions remain unlocated rather than invented.

**Direction:** Pasajero supplies the named outward corridor; a separate Tijuana en Ruta trace is supplemental and starts off. Coordinate order alone does not verify reverse divergence or terminal street sides.

**Timing:** No defensible dated departures, headway bands or running time are stored for this route. A path is not a timetable.

**Cost:** Supplemental Tijuana en Ruta source quotes adult MXN 17 and preferential MXN 8. These belong to that community source/pattern; effective date, exact segment, eligibility and payment are unverified and are not promoted to an official Pasajero/operator fare.

**Transfers:** No guaranteed interchange or walking connection from another 5 y 10 service is supplied.

**Eligibility/access:** Reported ordinary public bus corridor; operator corporate identity and vehicle/stop wheelchair access unresolved.

**Routes:** `tj_anb5pn`.
**Patterns:** `tj_anb5pn_catalog_pattern`, `enruta_pattern_c2f83929-d5fb-4e72-9640-1636c0ed5cf9`.
**Stops:** `pasajero_stop_475`, `pasajero_stop_47`, `pasajero_stop_542`.
**Schedule/frequency rows:** No sourced record selected.
**Fares:** `enruta_fare_c2f83929-d5fb-4e72-9640-1636c0ed5cf9_normal_price`, `enruta_fare_c2f83929-d5fb-4e72-9640-1636c0ed5cf9_preferential_price`.

**Remaining essential gaps:** Current operating calendar and direction-specific boarding points; Exact current operator and terminal frontage; Current fare applicability, payment and concession proof; Running time, night/weekend differences and accessibility.

**Sources:** [5 y 10 - Natura por Pinos | Pasajero](https://www.pasajeroapp.com/rutas/ANB5PN), [Tijuana en Ruta — CALFIA 5y10 - Natura](https://tijuanaenruta.com/es/rutas/calfia-5y10-natura-c2f83929-d5fb-4e72-9640-1636c0ed5cf9), [El Centro - Tecate por Carretera Libre (Suburbaja) | Pasajero](https://www.pasajeroapp.com/rutas/AGACT), [5 y 10 - Homex (Ke Casas) por Pacifico | Pasajero](https://www.pasajeroapp.com/rutas/ANB5KE), [5 y 10 - Villa del Alamo | Pasajero](https://www.pasajeroapp.com/rutas/ANB5VA), [El Centro - La Presa | Pasajero](https://www.pasajeroapp.com/rutas/ANCLP), [5 y 10 - Homex (Ke Casas) por Pacifico | Pasajero](https://www.pasajeroapp.com/rutas/AUNN5HX), [El Centro - Camino Verde / La Cañada | Pasajero](https://www.pasajeroapp.com/rutas/AVCCCA), [El Centro - Casas Beta | Pasajero](https://www.pasajeroapp.com/rutas/AVCCCB), [El Centro - La Morita | Pasajero](https://www.pasajeroapp.com/rutas/AVCCMO), [El Centro - UABC Otay / ITT Tomas Aquino | Pasajero](https://www.pasajeroapp.com/rutas/AVCIT), [El Centro - La Presa | Pasajero](https://www.pasajeroapp.com/rutas/AVCLP), [La Presa - UABC Otay / ITT Tomas Aquino | Pasajero](https://www.pasajeroapp.com/rutas/AVLIT), [5 y 10 - Altiplano | Pasajero](https://www.pasajeroapp.com/rutas/CCR5AL), [5 y 10 - El Florido por el Cucapah | Pasajero](https://www.pasajeroapp.com/rutas/CCR5AN), [5 y 10 - Azteca / Cerro Colorado | Pasajero](https://www.pasajeroapp.com/rutas/CCR5CC), [5 y 10 - El Lago | Pasajero](https://www.pasajeroapp.com/rutas/CCR5EL), [5 y 10 - El Murua / Otay Módulos (Este) | Pasajero](https://www.pasajeroapp.com/rutas/CCR5OM), [5 y 10 - El Pípila / Real de San Francisco | Pasajero](https://www.pasajeroapp.com/rutas/CCR5SF), [5 y 10 - Terrazas del Valle | Pasajero](https://www.pasajeroapp.com/rutas/CCR5TV), [5 y 10 - Villas de BC | Pasajero](https://www.pasajeroapp.com/rutas/CCR5VB), [5 y 10 - Valle Verde | Pasajero](https://www.pasajeroapp.com/rutas/CCR5VV), [5 y 10 - Camino Verde / La Cañada | Pasajero](https://www.pasajeroapp.com/rutas/TABFR5L), [5 y 10 - Otay Módulos (Este) / 10 de Mayo | Pasajero](https://www.pasajeroapp.com/rutas/TBD5MA), [5 y 10 - Otay Módulos (Este) / Nido de las Águilas | Pasajero](https://www.pasajeroapp.com/rutas/TBD5NA), [5 y 10 - UABC Otay (Oeste) / ITT Tomas Aquino | Pasajero](https://www.pasajeroapp.com/rutas/TBD5OO), [Carrusel - El Soler | Pasajero](https://www.pasajeroapp.com/rutas/TBFAACS), [5 y 10 - Fracc. El Niño / Margaritas | Pasajero](https://www.pasajeroapp.com/rutas/TBFR5N), [5 y 10 - Hacienda Agua Caliente / La Remosa | Pasajero](https://www.pasajeroapp.com/rutas/TBNN5HA), [5 y 10 - Homex (Ke Casas) por Pinos | Pasajero](https://www.pasajeroapp.com/rutas/TBNN5HX), [5 y 10 - Natura por Insurgentes | Pasajero](https://www.pasajeroapp.com/rutas/TBNN5NA), [5 y 10 - Santa Fe | Pasajero](https://www.pasajeroapp.com/rutas/TBNN5SF), [5 y 10 - Valle de San Pedro | Pasajero](https://www.pasajeroapp.com/rutas/TBNN5VS), [5 y 10 - Playas de Tijuana | Pasajero](https://www.pasajeroapp.com/rutas/TBOA5PL), [5 y 10 - Las Cumbres / Salvatierra | Pasajero](https://www.pasajeroapp.com/rutas/TBV5C), [5 y 10 - Porticos del Lago / Jardin Dorado | Pasajero](https://www.pasajeroapp.com/rutas/TCG5JD), [5 y 10 - Natura | Pasajero](https://www.pasajeroapp.com/rutas/TCG5NA), [5 y 10 - Fracc. El Nino / Margaritas | Pasajero](https://www.pasajeroapp.com/rutas/TCG5NI), [5 y 10 - Natura por Insurgentes | Pasajero](https://www.pasajeroapp.com/rutas/TN5NA), [El Centro - Pinos | Pasajero](https://www.pasajeroapp.com/rutas/TNCLP), [5 y 10 - Colinas de la Presa | Pasajero](https://www.pasajeroapp.com/rutas/TNR5C), [5 y 10 - Refugio / Laurel 2 por La Presa | Pasajero](https://www.pasajeroapp.com/rutas/TNR5L), [El Centro - Durango / 5 y 10 | Pasajero](https://www.pasajeroapp.com/rutas/TNRCD), [5 y 10 - Valle del Sol | Pasajero](https://www.pasajeroapp.com/rutas/TVC5VS), [El Centro - Presidentes | Pasajero](https://www.pasajeroapp.com/rutas/TVCCPR), [5 y 10 - Rosarito | Pasajero](https://www.pasajeroapp.com/rutas/TVFB5R1), [Clinica 27 - Presidentes | Pasajero](https://www.pasajeroapp.com/rutas/CCRCPR), [Carrusel - Fracc. El Niño (Por Los Pinos) | Pasajero](https://www.pasajeroapp.com/rutas/TAACNI1), [Siglo XXI - Villa Urrutia | Pasajero](https://www.pasajeroapp.com/rutas/TAFBSVU), [El Centro - Lomas Verdes | Pasajero](https://www.pasajeroapp.com/rutas/TVBCLV), [Carrusel - Natura | Pasajero](https://www.pasajeroapp.com/rutas/TBDNCAN), [El Centro - Natura | Pasajero](https://www.pasajeroapp.com/rutas/TBDNCEN).

**Finding:** Known source facts can be read from the delivered map/tables; the listed essential gaps prevent an independently verified complete itinerary. End-to-end ready: **no**.

## Dated TUFESA: Tijuana Insurgentes ↔ Ensenada

**Boarding:** Sucursal Tufesa Insurgentes [ei_terminal_t_tijuana_tufesa_insurgentes]: Dirección: Avenida Insurgentes #16779, Col. Zona Río Tercera   Teléfono: 01 664 104 0196; located seller_published_terminal_point. Ensenada [ei_terminal_t_ensenada_555246a3_430c_4b66_8273_315ee866aab4]: V98G+6M Ensenada, Baja California, México; located seller_published_terminal_point. A mapped office/facility point does not establish a boarding entrance, bay, accessible path or legal walk.

**Direction:** Outbound and return are independently selected published offers. They are examples, not a proposed round trip or a guaranteed connection.

**Timing:** 2026-11-03: Tijuana 09:05:00 → Ensenada 10:55:00 on 2026-11-03; published/normalized elapsed 110 minutes; departure timezone America/Tijuana; arrival timezone America/Tijuana. 2026-11-03: Ensenada 04:30:00 → Tijuana 06:45:00 on 2026-11-03; published/normalized elapsed 135 minutes; departure timezone America/Tijuana; arrival timezone America/Tijuana. The dated publication is a retrieval-time snapshot; source offers establish only their actual dates, not daily operation or reliability. Seat availability remains subject to the exact source booking-status field.

**Cost:** 2026-11-03 09:05:00: exact matched one-way fare field 300 MXN; seller API total including returned markup 345 MXN. 2026-11-03 04:30:00: exact matched one-way fare field 300 MXN; seller API total including returned markup 345 MXN. These are retrieval-time source quotes; final checkout, additional fees, availability and payment conditions require reconfirmation.

**Transfers:** Use only the source-supported journey. A no-connections seller flag is not proof of non-stop operation, all intermediate boarding points, or the full vehicle run beyond the searched endpoints. No arbitrary transfer chain is inserted.

**Eligibility/access:** Public adult coach offer; current seat inventory, check-in, baggage, cancellation and assistance terms require operator confirmation. Wheelchair boarding remains unknown.

| Source offer | Departure | Arrival | Pattern | Matched fare IDs |
| --- | --- | --- | --- | --- |
| `ei_journey_ef040303b18bf28f` | 2026-11-03 09:05:00 | 2026-11-03 10:55:00 | `ei_tufesa_ensenada_tijuana_plus_inbound_32a22ea3d7` | `ei_journey_ef040303b18bf28f_adult_fare` |
| `ei_journey_9728cc919149feb3` | 2026-11-03 04:30:00 | 2026-11-03 06:45:00 | `ei_tufesa_ensenada_tijuana_plus_outbound_33b44fbb39` | `ei_journey_9728cc919149feb3_adult_fare` |

**Routes:** `ei_tufesa_ensenada_tijuana_plus`.
**Patterns:** `ei_tufesa_ensenada_tijuana_plus_inbound_32a22ea3d7`, `ei_tufesa_ensenada_tijuana_plus_outbound_33b44fbb39`.
**Stops:** `ei_terminal_t_tijuana_tufesa_insurgentes`, `ei_terminal_t_ensenada_555246a3_430c_4b66_8273_315ee866aab4`.
**Schedule/frequency rows:** `ei_journey_ef040303b18bf28f`, `ei_journey_9728cc919149feb3`.
**Fares:** `ei_journey_ef040303b18bf28f_adult_fare`, `ei_journey_9728cc919149feb3_adult_fare`.

**Remaining essential gaps:** Live availability and final payable fare; Exact boarding entrance/platform and legal accessible access; Complete intermediate stopping pattern and any operator-mandated vehicle-change rules; Operational reliability and disruptions; No source-traveled geometry for this exact terminal pair; do not substitute a schematic road chord.

**Sources:** [Reservamos anonymous public dated coach searches, November 2026](https://viaje.reservamos.mx/), [TUFESA official terminal addresses, facilities and boarding/sales restrictions](https://www.tufesa.com.mx/cobertura), [OpenStreetMap Mexico road and terminal reference, Geofabrik snapshot2026-10-31](https://download.geofabrik.de/north-america/mexico.html), [Baja California official tourism: roads, coaches and carrier directory](https://www.bajacalifornia.travel/es/planifica-tu-viaje/info/transporte-carretera).

**Finding:** Known source facts can be read from the delivered map/tables; the listed essential gaps prevent an independently verified complete itinerary. End-to-end ready: **no**.

## Dated TUFESA: Mexicali ↔ San Luis Río Colorado, Sonora

**Boarding:** Mexicali Centro Civico [ei_terminal_t_mexicali_4b9eb81c_c5d4_4c51_a030_9443fcc8d7ea]: JGPJ+9M Mexicali, Baja California, México; located seller_published_terminal_point. Terminal, San Luis Rio Colorado, SON [ei_cb_stop_tufesa_11fc27cfe37cb485]; located provider_terminal_point_reconciled_by_exact_dated_trip_events. Sucursal Tufesa [ei_terminal_t_san_luis_rio_colorado_rio_colorado_tufesa]: Dirección: Avenida Álvaro Obregón s/n (esquina Calle 6ta), Col. Comercial CP 83449  Teléfono: 01 653 534 5832; located seller_published_terminal_point. A mapped office/facility point does not establish a boarding entrance, bay, accessible path or legal walk.

**Direction:** Outbound and return are independently selected published offers. They are examples, not a proposed round trip or a guaranteed connection.

**Timing:** 2026-11-03: Mexicali 00:05:00 → San Luis Río Colorado 02:40:00 on 2026-11-03; elapsed time withheld because the source clock convention is unverified or incomplete; destination geographic zone America/Hermosillo does not establish the displayed arrival-clock convention. 2026-11-03: San Luis Río Colorado 03:40:00 → Mexicali 04:05:00 on 2026-11-03; elapsed time withheld because the source clock convention is unverified or incomplete; departure timezone America/Hermosillo; destination geographic zone America/Tijuana does not establish the displayed arrival-clock convention. The dated publication is a retrieval-time snapshot; source offers establish only their actual dates, not daily operation or reliability. Seat availability remains subject to the exact source booking-status field. Baja California and Sonora geographic timezones differ in November. Cross-zone source display-clock convention is unverified; short provider-duration values must not be read as actual elapsed time.

**Cost:** 2026-11-03 00:05:00: exact matched one-way fare field 177 MXN. 2026-11-03 03:40:00: exact matched one-way fare field 177 MXN; seller API total including returned markup 203.55 MXN. These are retrieval-time source quotes; final checkout, additional fees, availability and payment conditions require reconfirmation.

**Transfers:** Use only the source-supported journey. A no-connections seller flag is not proof of non-stop operation, all intermediate boarding points, or the full vehicle run beyond the searched endpoints. No arbitrary transfer chain is inserted.

**Eligibility/access:** Public adult coach offer; current seat inventory, check-in, baggage, cancellation and assistance terms require operator confirmation. Wheelchair boarding remains unknown.

| Source offer | Departure | Arrival | Pattern | Matched fare IDs |
| --- | --- | --- | --- | --- |
| `ei_cb_offer_232aad04c72f3764` | 2026-11-03 00:05:00 | 2026-11-03 02:40:00 | `ts_tufesa_reported_mexicali_slrc_plus_outbound_tufesa_plus` | `ei_cb_fare_e95feaa783af4f79` |
| `ei_journey_278c8a7e36916e4f` | 2026-11-03 03:40:00 | 2026-11-03 04:05:00 | `ts_tufesa_reported_mexicali_slrc_plus_inbound_e6ac1945a2` | `ei_journey_278c8a7e36916e4f_adult_fare` |

**Routes:** `ts_tufesa_reported_mexicali_slrc_plus`.
**Patterns:** `ts_tufesa_reported_mexicali_slrc_plus_outbound_tufesa_plus`, `ts_tufesa_reported_mexicali_slrc_plus_inbound_e6ac1945a2`.
**Stops:** `ei_terminal_t_mexicali_4b9eb81c_c5d4_4c51_a030_9443fcc8d7ea`, `ei_cb_stop_tufesa_11fc27cfe37cb485`, `ei_terminal_t_san_luis_rio_colorado_rio_colorado_tufesa`.
**Schedule/frequency rows:** `ei_cb_offer_232aad04c72f3764`, `ei_journey_278c8a7e36916e4f`.
**Fares:** `ei_cb_fare_e95feaa783af4f79`, `ei_journey_278c8a7e36916e4f_adult_fare`.

**Remaining essential gaps:** Live availability and final payable fare; Exact boarding entrance/platform and legal accessible access; Complete intermediate stopping pattern and any operator-mandated vehicle-change rules; Operational reliability and disruptions.

**Sources:** [Reservamos San Luis R.C. Costa de Oro route/class listings](https://www.reservamos.mx/central-autobuses/t-san-luis-rio-colorado-terminal-san-luis-r-c), [Reservamos anonymous public dated coach searches, November 2026](https://viaje.reservamos.mx/), [TUFESA official terminal addresses, facilities and boarding/sales restrictions](https://www.tufesa.com.mx/cobertura), [ClickBus ordinary public dated initial trip listings](https://www.clickbus.com.mx/trips), [OpenStreetMap Mexico road and terminal reference, Geofabrik snapshot2026-10-31](https://download.geofabrik.de/north-america/mexico.html), [Baja California official tourism: roads, coaches and carrier directory](https://www.bajacalifornia.travel/es/planifica-tu-viaje/info/transporte-carretera).

**Finding:** Known source facts can be read from the delivered map/tables; the listed essential gaps prevent an independently verified complete itinerary. End-to-end ready: **no**.

## Ómnibus de México: Tijuana ↔ Uruapan, full advertised mainland endpoint

**Boarding:** Tijuana B.c. [booking code TIJ] [ei_odm_stop_TIJ]: CLZD. LAZARO CARDENAS #15751, Col. CHAPULTEPEC ALAMAR, CP 22110; located operator_published_office_point_not_verified_boarding. Uruapan Michoacan [booking code UPN] [ei_odm_stop_UPN]: Carretera Nacional Uruapan-Patzcuaro s/n , Col. Lomas del valle, CP 60110; located operator_published_office_point_not_verified_boarding. A mapped office/facility point does not establish a boarding entrance, bay, accessible path or legal walk.

**Direction:** Outbound and return are independently selected published offers. They are examples, not a proposed round trip or a guaranteed connection. Route identity continues throughSonora, Sinaloa, Nayarit, Jalisco and Michoacán; linked major points do not constitute a complete stop roster.

**Timing:** 2026-11-03: Tijuana 15:00:00 → Uruapan 11:15:00 on 2026-11-05; elapsed time withheld because the source clock convention is unverified or incomplete; departure timezone America/Tijuana; destination geographic zone America/Mexico_City does not establish the displayed arrival-clock convention. 2026-11-03: Uruapan 15:30:00 → Tijuana 06:20:00 on 2026-11-05; elapsed time withheld because the source clock convention is unverified or incomplete; departure timezone America/Mexico_City; destination geographic zone America/Tijuana does not establish the displayed arrival-clock convention. The dated publication is a retrieval-time snapshot; source offers establish only their actual dates, not daily operation or reliability. Seat availability remains subject to the exact source booking-status field.

**Cost:** 2026-11-03 15:00:00: exact matched one-way fare field 3678 MXN. 2026-11-03 15:30:00: exact matched one-way fare field 3678 MXN. These are retrieval-time source quotes; final checkout, additional fees, availability and payment conditions require reconfirmation.

**Transfers:** The operator source joins major city offers only when carrier/template share the same dated terminal event. The selected full TIJ–UPN or UPN–TIJ extent is explicitly queried; it is not a sum of arbitrary multi-transfer offers. Source Viaje=Escalas is retained and does not certify no stops or no vehicle change.

**Eligibility/access:** Public adult coach offer; current seat inventory, check-in, baggage, cancellation and assistance terms require operator confirmation. Wheelchair boarding remains unknown.

| Source offer | Departure | Arrival | Pattern | Matched fare IDs |
| --- | --- | --- | --- | --- |
| `ei_odm_run_6dffd4513393d57d` | 2026-11-03 15:00:00 | 2026-11-05 11:15:00 | `ei_odm_route_tijuana_uruapan_outbound` | `ei_odm_offer_f541c9864991a32e_fare` |
| `ei_odm_run_b5e403030978dc43` | 2026-11-03 15:30:00 | 2026-11-05 06:20:00 | `ei_odm_route_tijuana_uruapan_inbound` | `ei_odm_offer_4e179d0964812d8d_fare` |

**Routes:** `ei_odm_route_tijuana_uruapan`.
**Patterns:** `ei_odm_route_tijuana_uruapan_outbound`, `ei_odm_route_tijuana_uruapan_inbound`.
**Stops:** `ei_odm_stop_TIJ`, `ei_odm_stop_UPN`.
**Schedule/frequency rows:** `ei_odm_run_6dffd4513393d57d`, `ei_odm_run_b5e403030978dc43`.
**Fares:** `ei_odm_offer_f541c9864991a32e_fare`, `ei_odm_offer_4e179d0964812d8d_fare`.

**Remaining essential gaps:** Live availability and final payable fare; Exact boarding entrance/platform and legal accessible access; Complete intermediate stopping pattern and any operator-mandated vehicle-change rules; Operational reliability and disruptions; Cross-zone source clock convention; no elapsed duration inferred from geographic zones.

**Sources:** [TAP/Ómnibus de México ordinary public dated schedule and fare results](https://tap.com.mx/), [Ómnibus de México official points-of-sale map and factual coordinates](https://www.odm.com.mx/cobertura-odm.php), [Ómnibus de México published passenger rules](https://www.odm.com.mx/preguntas-frecuentes), [OpenStreetMap Mexico road and terminal reference, Geofabrik snapshot2026-10-31](https://download.geofabrik.de/north-america/mexico.html).

**Finding:** Known source facts can be read from the delivered map/tables; the listed essential gaps prevent an independently verified complete itinerary. End-to-end ready: **no**.

## Ómnibus de México: Tijuana ↔ Ciudad de México, full identity with partial map extent

**Boarding:** Tijuana B.c. [booking code TIJ] [ei_odm_stop_TIJ]: CLZD. LAZARO CARDENAS #15751, Col. CHAPULTEPEC ALAMAR, CP 22110; located operator_published_office_point_not_verified_boarding. Mexico Cdmx [booking code MEX] [ei_odm_stop_MEX]; unlocated reference; no city-centroid substitute. A mapped office/facility point does not establish a boarding entrance, bay, accessible path or legal walk.

**Direction:** Outbound and return are independently selected published offers. They are examples, not a proposed round trip or a guaranteed connection.

**Timing:** 2026-11-03: Tijuana 08:00:00 → Ciudad de México 05:45:00 on 2026-11-05; elapsed time withheld because the source clock convention is unverified or incomplete; departure timezone America/Tijuana; destination geographic zone America/Mexico_City does not establish the displayed arrival-clock convention. 2026-11-03: Ciudad de México 08:00:00 → Tijuana 01:20:00 on 2026-11-05; elapsed time withheld because the source clock convention is unverified or incomplete; departure timezone America/Mexico_City; destination geographic zone America/Tijuana does not establish the displayed arrival-clock convention. The dated publication is a retrieval-time snapshot; source offers establish only their actual dates, not daily operation or reliability. Seat availability remains subject to the exact source booking-status field.

**Cost:** 2026-11-03 08:00:00: exact matched one-way fare field 3633 MXN. 2026-11-03 08:00:00: exact matched one-way fare field 3633 MXN. These are retrieval-time source quotes; final checkout, additional fees, availability and payment conditions require reconfirmation.

**Transfers:** Full advertised endpoint remainsCiudad de México, with dated source offers. The map has only the reconstructedTijuana–Guadalajara portion; Guadalajara–Ciudad de México and the exactMexico City boarding terminal remain unresolved. Do not truncate the service identity at the end of the drawn line or invent the missing road continuation.

**Eligibility/access:** Public adult coach offer; current seat inventory, check-in, baggage, cancellation and assistance terms require operator confirmation. Wheelchair boarding remains unknown.

| Source offer | Departure | Arrival | Pattern | Matched fare IDs |
| --- | --- | --- | --- | --- |
| `ei_odm_run_5ecda4dc41ab6975` | 2026-11-03 08:00:00 | 2026-11-05 05:45:00 | `ei_odm_route_tijuana_ciudad_de_mexico_outbound` | `ei_odm_offer_6325f0ecd9a0bf9b_fare` |
| `ei_odm_run_9a435c00f17942f8` | 2026-11-03 08:00:00 | 2026-11-05 01:20:00 | `ei_odm_route_tijuana_ciudad_de_mexico_inbound` | `ei_odm_offer_2cafc643aa0ab40e_fare` |

**Routes:** `ei_odm_route_tijuana_ciudad_de_mexico`.
**Patterns:** `ei_odm_route_tijuana_ciudad_de_mexico_outbound`, `ei_odm_route_tijuana_ciudad_de_mexico_inbound`.
**Stops:** `ei_odm_stop_TIJ`, `ei_odm_stop_MEX`.
**Schedule/frequency rows:** `ei_odm_run_5ecda4dc41ab6975`, `ei_odm_run_9a435c00f17942f8`.
**Fares:** `ei_odm_offer_6325f0ecd9a0bf9b_fare`, `ei_odm_offer_2cafc643aa0ab40e_fare`.

**Remaining essential gaps:** Live availability and final payable fare; Exact boarding entrance/platform and legal accessible access; Complete intermediate stopping pattern and any operator-mandated vehicle-change rules; Operational reliability and disruptions; Guadalajara–Ciudad de México traveled geometry and exact Mexico City terminal; Cross-zone source display-clock convention and elapsed duration.

**Sources:** [TAP/Ómnibus de México ordinary public dated schedule and fare results](https://tap.com.mx/), [Ómnibus de México official points-of-sale map and factual coordinates](https://www.odm.com.mx/cobertura-odm.php), [Ómnibus de México published passenger rules](https://www.odm.com.mx/preguntas-frecuentes), [OpenStreetMap Mexico road and terminal reference, Geofabrik snapshot2026-10-31](https://download.geofabrik.de/north-america/mexico.html).

**Finding:** Known source facts can be read from the delivered map/tables; the listed essential gaps prevent an independently verified complete itinerary. End-to-end ready: **no**.

## Mexicali ↔ San Felipe: source-backed corridor and dated-offer check

**Boarding:** Reported terminal identities and any actual source coordinates are retained. No unknown terminal is replaced with a town centroid; confirm the exact provider, frontage and bay.

**Direction:** Both reported direction patterns are retained where sourced. Their approximate road reconstructions are not independent operating observations.

**Timing:** No usable dated departure for this city pair is present in the current canonical subset. Approximate highway geometry and historical directory information do not establish current clocks, days or frequency.

**Cost:** No exact dated adult fare is linked to this corridor in the current subset. Unknown is not zero.

**Transfers:** Approximate highway corridor only; service-specific toll/free choices, intermediate boarding, full through terminus and vehicle changes remain unverified. No connection or route is inferred from a road alone.

**Eligibility/access:** Reported public coach category; current operation, booking/check-in, luggage and accessibility require operator confirmation.

**Routes:** `ts_abc_reported_mexicali_san_felipe`, `ts_aguila_reported_mexicali_san_felipe`.
**Patterns:** `ts_abc_reported_mexicali_san_felipe_outbound`, `ts_abc_reported_mexicali_san_felipe_inbound`, `ts_aguila_reported_mexicali_san_felipe_outbound`, `ts_aguila_reported_mexicali_san_felipe_inbound`.
**Stops:** `ts_terminal_mexicali`, `ts_terminal_san_felipe`.
**Schedule/frequency rows:** No sourced record selected.
**Fares:** No sourced record selected.

**Remaining essential gaps:** Current dated outbound/return operation and seat availability; Current exact terminal/boarding frontage and intermediate stops; Dated fare/payment and in-vehicle duration; Exact service-specific traveled geometry and any vehicle changes.

**Sources:** [Independent Mexicali central bus directory (claims checked July 2026)](https://mexicali.org/transporte/central-autobuses/), [OpenStreetMap Mexico road and terminal reference, Geofabrik snapshot2026-10-31](https://download.geofabrik.de/north-america/mexico.html), [Baja California official tourism: roads, coaches and carrier directory](https://www.bajacalifornia.travel/es/planifica-tu-viaje/info/transporte-carretera), [SanFelipe.info public guide: ABC service, terminal and disputed resumed Ensenada link](https://sanfelipe.info/getting-here/travel-by-bus-to-san-felipe/), [ABC/Grupo Estrella Blanca public origin catalog](https://p625o1kova.execute-api.us-east-1.amazonaws.com/dev/api/v1/catalogs/origins?company=ALL&device=1), [OpenStreetMap terminal features via one-time Nominatim queries](https://www.openstreetmap.org/copyright).

**Finding:** The corridor is now geographically represented as approximate source-constrained highway linework, while current dated travel facts remain unknown. This row refreshes automatically if new qualifying offers are assembled. End-to-end ready: **no**.

## Ensenada ↔ San Quintín: southern-community corridor and dated-offer check

**Boarding:** Reported terminal identities and any actual source coordinates are retained. No unknown terminal is replaced with a town centroid; confirm the exact provider, frontage and bay.

**Direction:** Both reported direction patterns are retained where sourced. Their approximate road reconstructions are not independent operating observations.

**Timing:** No usable dated departure for this city pair is present in the current canonical subset. Approximate highway geometry and historical directory information do not establish current clocks, days or frequency.

**Cost:** No exact dated adult fare is linked to this corridor in the current subset. Unknown is not zero.

**Transfers:** Approximate highway corridor only; service-specific toll/free choices, intermediate boarding, full through terminus and vehicle changes remain unverified. No connection or route is inferred from a road alone.

**Eligibility/access:** Reported public coach category; current operation, booking/check-in, luggage and accessibility require operator confirmation.

**Routes:** `ts_abc_reported_ensenada_san_quint_n`.
**Patterns:** `ts_abc_reported_ensenada_san_quint_n_outbound`, `ts_abc_reported_ensenada_san_quint_n_inbound`, `cs_abc_sq_terminal_approach_outbound`, `cs_abc_sq_terminal_approach_inbound`.
**Stops:** `ts_terminal_ensenada`, `ts_terminal_san_quint_n`.
**Schedule/frequency rows:** No sourced record selected.
**Fares:** No sourced record selected.

**Remaining essential gaps:** Current dated outbound/return operation and seat availability; Current exact terminal/boarding frontage and intermediate stops; Dated fare/payment and in-vehicle duration; Exact service-specific traveled geometry and any vehicle changes.

**Sources:** [Independent Ensenada terminal route/schedule directory](https://www.autobusesycamioneras.com/central-de-autobuses-ensenada.html), [OpenStreetMap Mexico road and terminal reference, Geofabrik snapshot2026-10-31](https://download.geofabrik.de/north-america/mexico.html), [Baja California official tourism: roads, coaches and carrier directory](https://www.bajacalifornia.travel/es/planifica-tu-viaje/info/transporte-carretera), [Wikivoyage Baja Peninsula: ABC/Águila Hwy1/1D corridor and mainland carriers](https://en.wikivoyage.org/wiki/Baja_Peninsula#By_bus_2), [DENUE-derived ABC terminal listing: Lázaro Cárdenas / San Quintín](https://mexicoo.mx/terminal-de-autobuses-abc-6768385).

**Finding:** The corridor is now geographically represented as approximate source-constrained highway linework, while current dated travel facts remain unknown. This row refreshes automatically if new qualifying offers are assembled. End-to-end ready: **no**.

## Tijuana/Ensenada ↔ La Paz, Baja California Sur

**Boarding:** Reported terminal identities and any actual source coordinates are retained. No unknown terminal is replaced with a town centroid; confirm the exact provider, frontage and bay.

**Direction:** Both reported direction patterns are retained where sourced. Their approximate road reconstructions are not independent operating observations.

**Timing:** No usable dated departure for this city pair is present in the current canonical subset. Approximate highway geometry and historical directory information do not establish current clocks, days or frequency.

**Cost:** No exact dated adult fare is linked to this corridor in the current subset. Unknown is not zero.

**Transfers:** Approximate highway corridor only; service-specific toll/free choices, intermediate boarding, full through terminus and vehicle changes remain unverified. No connection or route is inferred from a road alone.

**Eligibility/access:** Reported public coach category; current operation, booking/check-in, luggage and accessibility require operator confirmation.

**Routes:** `ts_aguila_reported_tijuana_la_paz`, `ts_abc_reported_ensenada_la_paz`, `ts_abc_reported_ensenada_cabo_san_lucas`.
**Patterns:** `ts_abc_reported_ensenada_la_paz_outbound`, `ts_abc_reported_ensenada_la_paz_inbound`, `ts_abc_reported_ensenada_cabo_san_lucas_outbound`, `ts_abc_reported_ensenada_cabo_san_lucas_inbound`, `ts_aguila_reported_tijuana_la_paz_outbound`, `ts_aguila_reported_tijuana_la_paz_inbound`.
**Stops:** `ts_terminal_tijuana`, `ts_terminal_la_paz`, `ts_terminal_ensenada`, `ts_terminal_cabo_san_lucas`.
**Schedule/frequency rows:** No sourced record selected.
**Fares:** No sourced record selected.

**Remaining essential gaps:** Current dated outbound/return operation and seat availability; Current exact terminal/boarding frontage and intermediate stops; Dated fare/payment and in-vehicle duration; Exact service-specific traveled geometry and any vehicle changes; BC–BCS exact state-line stopping and last-mile boarding; Source departure/arrival clock convention across Baja California/BCS zones; no naive duration subtraction.

**Sources:** [Busbud Águila Tijuana–La Paz marketed seat itinerary](https://www.busbud.com/es-us/autobus-tijuana-la-paz/r/9muc14-9s393w), [OpenStreetMap Mexico road and terminal reference, Geofabrik snapshot2026-10-31](https://download.geofabrik.de/north-america/mexico.html), [Baja California official tourism: roads, coaches and carrier directory](https://www.bajacalifornia.travel/es/planifica-tu-viaje/info/transporte-carretera), [Wikivoyage Baja Peninsula: ABC/Águila Hwy1/1D corridor and mainland carriers](https://en.wikivoyage.org/wiki/Baja_Peninsula#By_bus_2), [Independent Ensenada terminal route/schedule directory](https://www.autobusesycamioneras.com/central-de-autobuses-ensenada.html), [ABC/Grupo Estrella Blanca public origin catalog](https://p625o1kova.execute-api.us-east-1.amazonaws.com/dev/api/v1/catalogs/origins?company=ALL&device=1), [OpenStreetMap terminal features via one-time Nominatim queries](https://www.openstreetmap.org/copyright), [Where The Road Forks — ABC La Línea–Ensenada and local terminal access](https://wheretheroadforks.com/how-to-travel-by-bus-from-tijuana-to-ensenada/), [Independent Mexicali central bus directory (claims checked July 2026)](https://mexicali.org/transporte/central-autobuses/).

**Finding:** The corridor is now geographically represented as approximate source-constrained highway linework, while current dated travel facts remain unknown. This row refreshes automatically if new qualifying offers are assembled. End-to-end ready: **no**.

## Ensenada/El Ciprés ↔ Isla de Cedros: dated ASG seats and unresolved island ground access

**Boarding:** Ensenada International Airport / El Ciprés Air Base [core_airport_ENS]; located airport_reference_point. Isla Cedros Airport [core_airport_ICD]; located airport_reference_point. A mapped office/facility point does not establish a boarding entrance, bay, accessible path or legal walk. Exact ASG check-in desk, deadline and airport-to-settlement boarding are unverified.

**Direction:** Outbound and return are separate available-at-query dated seat offers. They are not a proposed same-day connection. A TIJ prefix in a source flight label does not establish public Tijuana boarding.

**Timing:** 2026-11-05: Ensenada International Airport / El Ciprés Air Base 11:00:00 → Isla Cedros Airport 12:40:00; published/normalized elapsed 100.0 minutes; departure timezone America/Tijuana. 2026-11-05: Isla Cedros Airport 08:30:00 → Ensenada International Airport / El Ciprés Air Base 10:10:00; published/normalized elapsed 100.0 minutes; departure timezone America/Tijuana. Seat counts are retrieval-time snapshots; no flight-operation observation is claimed.

**Cost:** 2026-11-05 11:00:00: exact matched one-way fare field 3750 MXN. 2026-11-05 08:30:00: exact matched one-way fare field 3750 MXN. These are retrieval-time source quotes; final checkout, additional fees, availability and payment conditions require reconfirmation.

**Transfers:** Flight lines are schematic airport connections, not flight tracks. Cedros OSM Pueblo–Morro 002 and Ruta Secundaria have mapped community-source road fragments, but public eligibility/operator/currentness are unresolved; they do not establish an airport transfer. No boat or guaranteed onward island journey is supplied.

**Eligibility/access:** Public individual ASG seat offers were listed; reconfirm seat availability, identification, baggage, assistance and check-in terms. Island employee transport must not be assumed unrestricted public transport.

| Source offer | Departure | Arrival | Pattern | Matched fare IDs |
| --- | --- | --- | --- | --- |
| `asg_flight_6839_2026-11-05_ENS_ICD` | 2026-11-05 11:00:00 | date not separately supplied 12:40:00 | `core_asg_ensenada_cedros_guerrero_ENS_ICD` | `asg_flight_6839_2026-11-05_ENS_ICD_fare` |
| `asg_flight_6838_2026-11-05_ICD_ENS` | 2026-11-05 08:30:00 | date not separately supplied 10:10:00 | `core_asg_ensenada_cedros_guerrero_ICD_ENS` | `asg_flight_6838_2026-11-05_ICD_ENS_fare` |

**Routes:** `core_asg_ensenada_cedros_guerrero`, `tjx_cedros_osm_3211507`, `tjx_cedros_osm_3215158`.
**Patterns:** `tjx_cedros_osm_3211507_source_members`, `tjx_cedros_osm_3215158_source_members`, `core_asg_ensenada_cedros_guerrero_ENS_ICD`, `core_asg_ensenada_cedros_guerrero_ICD_ENS`.
**Stops:** `core_airport_ENS`, `core_airport_ICD`.
**Schedule/frequency rows:** `asg_flight_6839_2026-11-05_ENS_ICD`, `asg_flight_6838_2026-11-05_ICD_ENS`.
**Fares:** `asg_flight_6839_2026-11-05_ENS_ICD_fare`, `asg_flight_6838_2026-11-05_ICD_ENS_fare`.

**Remaining essential gaps:** Current ASG seat/fare confirmation and check-in requirements; Airport–settlement public ground service, fare and eligibility; Whether community-mapped island bus fragments are publicly usable/current; Vehicle/terminal wheelchair access and any boat connection.

**Sources:** [ASG public dated flight search —168queries, sixODdirections,Nov1–28](https://www.asg.com.mx/api/api.php), [OpenStreetMap bus relation — Ruta Secundaria](https://www.openstreetmap.org/relation/3211507), [SEMAR port profile — historic Cedros airport/town ground transport](https://digaohm.semar.gob.mx/cuestionarios/cnarioIslacedros.pdf), [ESSA2021 contract — employee transportation Cedros town/MorroRedondo](https://www.sindicato-salinero.org.mx/images/images-original/TRANSPORTE%20DE%20PERSONAL%20I.C.%282%29.pdf), [OpenStreetMap bus relation — Pueblo -Morro](https://www.openstreetmap.org/relation/3215158), [OurAirports public-domain airport reference points](https://ourairports.com/data/).

**Finding:** Known source facts can be read from the delivered map/tables; the listed essential gaps prevent an independently verified complete itinerary. End-to-end ready: **no**.

## Guerrero Negro airport gateway: flight evidence does not establish a BCS ground connection

**Boarding:** Guerrero Negro airport is physically in Baja California in the reference geography; Guerrero Negro town is in Baja California Sur. They are not interchangeable boarding locations.

**Direction:** A dated ASG airport segment is separate from an unverified onward ground crossing into the town/state.

**Timing:** 2026-11-06: Ensenada International Airport / El Ciprés Air Base 09:00:00 → Guerrero Negro Airport 10:40:00; elapsed time withheld because the source clock convention is unverified or incomplete.

**Cost:** 2026-11-06 09:00:00: exact matched one-way fare field 4481 MXN. These are retrieval-time source quotes; final checkout, additional fees, availability and payment conditions require reconfirmation.

**Transfers:** No public airport–town bus, taxi fare, boat connection, walking route or guaranteed state-line ground transfer has been established.

**Eligibility/access:** Airline seat booking/check-in and onward ground eligibility are separate. Airport and vehicle assistance/accessibility unknown.

| Source offer | Departure | Arrival | Pattern | Matched fare IDs |
| --- | --- | --- | --- | --- |
| `asg_flight_6807_2026-11-06_ENS_GRN` | 2026-11-06 09:00:00 | date not separately supplied 10:40:00 | `core_asg_ensenada_cedros_guerrero_ENS_ICD_GRN` | `asg_flight_6807_2026-11-06_ENS_GRN_fare` |

**Routes:** `core_asg_ensenada_cedros_guerrero`.
**Patterns:** `core_asg_ensenada_cedros_guerrero_ENS_ICD_GRN`.
**Stops:** `core_airport_GRN`, `core_airport_ENS`.
**Schedule/frequency rows:** `asg_flight_6807_2026-11-06_ENS_GRN`.
**Fares:** `asg_flight_6807_2026-11-06_ENS_GRN_fare`.

**Remaining essential gaps:** GRN source displayed clock convention and elapsed time; Public airport–town operator, route, boarding, calendar and price; State-line ground transfer and exact accessibility.

**Sources:** [ASG public dated flight search —168queries, sixODdirections,Nov1–28](https://www.asg.com.mx/api/api.php), [OurAirports public-domain airport reference points](https://ourairports.com/data/).

**Finding:** Known source facts can be read from the delivered map/tables; the listed essential gaps prevent an independently verified complete itinerary. End-to-end ready: **no**.
