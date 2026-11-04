# Airport ground transport continuation

Research date: **2026-11-03**. Only public read access was used. No message, phone call, account, reservation, cart, purchase, hold or selected-date availability request was made.

The stable bundle is `bundle.json`, SHA256 `7259844a1e20d507e56dc7ec3871f2e18159f4ac59ab1531120ca82ebca4ee4f`. It adds 24 sources, seven operator identities, seven supplementary on-demand provider records, seven patterns without geometry, seven associations to existing airport references, 73 grouped undated fares, 16 original directory records, five supplementary inventory entries, ten unresolved passenger/identity conflicts, two bounded source-coverage records and four reconciliations. It creates **no new stop, road line, zone polygon, departure, calendar or transfer-time estimate**. These are source-listed provider identities, not seven independently verified fleets or current concessions.

All three GAP Tijuana directory pages and both Mexicali pages were read and cached. The directory has 13 TIJ entries and three MXL entries. Every entry has a disposition in `directory_reconciliation.json` and the source-record table. Eight TIJ coach/ticket counters and one MXL ABC counter are preserved as counter evidence, with known operator references where defensible. AMC BUS and Limousine Express share the same phone and linked operator website; the two listings do not create two new route families. The Mexican-side TIJ counter does not establish a CBX boarding point. El Ticketon, La rápida conexión, International and the MXL ABC counter have precise remaining identity/service questions in supplementary inventory.

The seven missing provider identities are:

| Airport | Published provider | Public access and limitations |
| --- | --- | --- |
| TIJ | TaxiGAP / Grupo Turístico de la Frontera | Primary operator describes four public ticket modules opposite Door 5 and the flag, plus an exterior attendant booth. Public taxi/transfer booking is advertised. Exact booth and loading-curb coordinates remain unknown. |
| TIJ | Transportistas Terrestres de Aeropuertos | Primary site names **Módulo A28**, airport passenger transfer and public phone contacts. No payment policy is inferred from generic invoice-form choices. |
| TIJ | Servicios Auxiliares de Autotransportación | Public airport directory lists Ambulatorio access and the same phone as TTA. Relationship/possible duplicate listing, service model and loading place remain unresolved. |
| TIJ | Transportes terrestres | Public airport directory lists Ambulatorio and a phone. Exact legal entity, vehicle/shared/private model and rank remain unknown. |
| TIJ | Transportes Tijuana | Public airport directory lists Ambulatorio and a phone. No fixed route, corporate suffix or destination network is invented. |
| MXL | Transvacaciones | Current accessible directory listing plus an explicit January 3, 2018 airport-authority taxi award. The historical five-year award does not prove a current permit. |
| MXL | Más Vacaciones | Same bounded directory/2018 award evidence. The listed 322-area phone is retained rather than silently replaced with a guessed local contact. |

The only spatial references reused are `core_airport_TIJ` and `core_airport_MXL`. Their coordinates identify the existing aerodrome reference, **not a taxi rank, counter, Módulo A28, Door 5, terminal entrance or loading curb**. Every association has null stop sequence and an explicit reference-only role. No vendor gets a colocated duplicate point. All provider records belong in the default-off supplementary on-demand layer.

GAP's printed 24-hour TIJ and 06:00–24:00 MXL business listings remain original counter/business hours. They do not become service-day calendars, vehicle-availability guarantees or departures. Actual reservation rules, current prices, wheelchair vehicles/boarding, payment, luggage and precise loading instructions remain unknown unless specifically described above. TaxiGAP advertises TIJ–San Diego transfer and names destinations in Baja California and San Luis Río Colorado, Sonora; no border gateway, through-vehicle status, vehicle change, processing time or fixed international path is asserted.

TaxiGAP's linked fare page supplied ten images: eight zones, hotels and out-of-town destinations. Each image was downloaded, OCRed and **visually inspected row by row**. `taxigap_tariff_facts.json` retains **184 destination rows and 706 numeric vehicle-column amounts**. Identical amount/class/capacity combinations are grouped into 73 canonical fare records without losing any original row linkage. Destinations remain tariff labels, including source spelling; they are not new stops, polygons or route families. Examples of visually verified exceptions are Col. Aeropuerto sedan $300, Zona 4 sedan $570, Hotel Avid's final column $1,500 versus Holiday Inn's $1,600, and Valle de Guadalupe Panel/Vagoneta $3,800.

Those images print only `$`; **ISO currency, effective date and billing unit are not stated**. Numeric amounts and original dollar text are retained with currency/effective/service dates null. No current quotation or free fare is claimed. The source's adjacent capacity intervals overlap at 6 and 10 people; they are preserved rather than silently corrected. Taxigap homepage vehicle-capacity examples do not resolve tariff-class capacity or prove shared-seat sale. The source images, logos, website code and OCR remain verification cache, excluded from the delivery.

The separate Más Taxis primary site documents a public inbound-MXL whole-vehicle reservation offering. Its legal relationship to Más Vacaciones or Transvacaciones is unverified, so it is a supplementary inventory entry rather than an eighth provider-route. Its zone page shows $390/$760 while product pages show $800 MXN; the Zona 1 product's selector names Zona 4 and some other tabs are unfinished. No current normalized fare or zone polygon is assigned. Machine-readable zero-price metadata is not evidence of free transport. Only public page GETs were used.

For Ensenada, San Felipe and Guerrero Negro, bounded official/operator searches and existing core evidence did not establish an additional named publicly bookable airport-ground provider. This is a research limit, not a claim that taxis or airport access do not exist. Existing local, coach, airport and island records were not duplicated.

Reproduce offline from the retained cache with:

```sh
.venv/bin/python research/continuation_airport_ground/scripts/compile_bundle.py
.venv/bin/python research/continuation_airport_ground/scripts/audit_bundle.py
```

The local audit passes **38 checks with zero errors**. It checks source/FK relationships, all 16 directory dispositions, airport-reference precision, no invented geometry/timetables, all 706 expanded price cells, null currency/dates, visually checked exception amounts and identity qualifications. The southern-network agent also independently checked the compiled facts, all grouped-cell expansion, FKs and source-qualification logic; no material issue remained. Full release build/validation and actual current operation remain separate root tasks.
