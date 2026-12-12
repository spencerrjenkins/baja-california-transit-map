# Cost-Parameter Library for Tijuana Public-Transit Expansion Appraisal (2026 prices)

*Prepared December 2026. All sources accessed December 2026. Companion machine-readable file: `cost_parameters.json` (same ids, same values).*

## 1. Conventions

| Item | Convention used |
|---|---|
| Currency year | 2026 MXN. Nominal values are converted with the INEGI INPC (base 2nd half of July 2018 = 100). |
| Deflator | Factor to 2026 = INPC(2026 average) / INPC(year average). INPC 2026 average = **145.621** (mean of Jan–Nov 2026; December not yet published; Nov 2026 = 148.176, annual inflation 3.88%) [1, 2]. |
| Taxes | Capital and vehicle costs are **excluding 16% IVA** where the source allowed separating it. If a source quoted "con IVA", the value was divided by 1.16. |
| Exchange rate | **18.0 MXN/USD** central for 2026 (SHCP revised 2026 average estimate; H1-2026 FIX average 17.5; FIX on 30 Nov 2026 19.7268) [3, 4]. 2025 average FIX 19.1996 [5]. Historical conversions: 2013 = 12.77 and 2020 = 21.49 MXN/USD (CEFP table based on Banxico FIX; the 2020 value matches Banxico's 21.4856) [6]. |
| Derived values | Arithmetic is shown inline as "a / b = c x factor = d". |
| Ranges | Low / central / high are judgment-based ranges around documented observations. The basis column says which number is documented and which is an assumption. |

### 1.1 INPC annual averages and conversion factors to 2026

These are means of the monthly INPC values (base 2Q-Jul-2018 = 100) [1, 2]. 2026 = Jan–Nov.

| Year | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INPC avg | 82.036 | 85.333 | 87.655 | 90.128 | 95.573 | 100.255 | 103.901 | 107.430 | 113.542 | 122.508 | 129.280 | 135.385 | 140.542 | 145.621 |
| Factor to 2026 | 1.7751 | 1.7065 | 1.6613 | 1.6157 | 1.5237 | 1.4525 | 1.4015 | 1.3555 | 1.2825 | 1.1887 | 1.1264 | 1.0756 | 1.0361 | 1.0000 |

## 2. Summary of parameters (all ids as in JSON)

The USD column uses the same scale as the MXN unit (e.g., USD million per km) at 18.0 MXN/USD.

| id | unit | low | central | high | USD low / central / high | distribution |
|---|---|---|---|---|---|---|
| `brt_capex_per_km` | MXN million (2026 prices, excl. IVA) per corridor-km | 55 | 100 | 160 | 3.06 / 5.56 / 8.89 | lognormal |
| `brt_busway_capex_per_km` | MXN million (2026 prices, excl. IVA) per km | 36 | 66 | 106 | 2 / 3.67 / 5.89 | lognormal |
| `brt_station_unit_cost` | MXN million (2026 prices, excl. IVA) per station | 3.0 | 6.0 | 25.0 | 0.167 / 0.333 / 1.39 | lognormal |
| `terminal_capex` | MXN million (2026 prices, excl. IVA) per terminal | 40 | 90 | 180 | 2.22 / 5 / 10 | lognormal |
| `brt_design_supervision_share` | fraction | 0.05 | 0.072 | 0.1 |  | triangular |
| `fare_its_capex_per_vehicle` | MXN million (2026 prices, excl. IVA) per vehicle | 0.8 | 1.6 | 3.4 | 0.0444 / 0.0889 / 0.189 | triangular |
| `bus_lane_paint_per_km` | MXN million (2026 prices, excl. IVA) per km | 0.7 | 1.5 | 5.5 | 0.0389 / 0.0833 / 0.306 | lognormal |
| `bus_lane_enforcement_per_year` | MXN million per year (2026) | 20 | 45 | 165 | 1.11 / 2.5 / 9.17 | lognormal |
| `shelter_unit_cost` | MXN million per shelter | 0.12 | 0.21 | 0.3 | 0.00667 / 0.0117 / 0.0167 | triangular |
| `cable_capex_per_km` | MXN million (2026 prices, excl. IVA) per km | 250 | 330 | 450 | 13.9 / 18.3 / 25 | lognormal |
| `cable_capex_all_in_per_km` | MXN million (2026 prices, excl. IVA) per km | 354 | 431 | 590 | 19.7 / 23.9 / 32.8 | lognormal |
| `cable_capex_per_station` | MXN million (2026 prices, excl. IVA) per station | 100 | 164 | 250 | 5.56 / 9.11 / 13.9 | lognormal |
| `cable_opex_per_km_year` | MXN million per km per year (2026) | 8 | 15 | 30 | 0.444 / 0.833 / 1.67 | lognormal |
| `rail_upgrade_capex_per_km` | MXN million (2026 prices, excl. IVA) per route-km | 80 | 150 | 300 | 4.44 / 8.33 / 16.7 | lognormal |
| `lrt_capex_per_km` | MXN million (2026 prices, excl. IVA) per km | 250 | 400 | 600 | 13.9 / 22.2 / 33.3 | lognormal |
| `bus12m_price` | MXN million per vehicle (2026, excl. IVA) | 3.5 | 5.0 | 6.5 | 0.194 / 0.278 / 0.361 | triangular |
| `bus18m_price` | MXN million per vehicle (2026, excl. IVA) | 8.5 | 10.3 | 12.5 | 0.472 / 0.572 / 0.694 | triangular |
| `minibus_price` | MXN million per vehicle (2026, excl. IVA) | 1.8 | 2.6 | 4.8 | 0.1 / 0.144 / 0.267 | triangular |
| `van_price` | MXN million per vehicle (2026, excl. IVA) | 0.55 | 0.72 | 0.9 | 0.0306 / 0.04 / 0.05 | triangular |
| `ebus_price` | MXN million per vehicle (2026, excl. IVA) | 7.5 | 9.0 | 11.0 | 0.417 / 0.5 / 0.611 | triangular |
| `ebus18m_price` | MXN million per vehicle (2026, excl. IVA) | 12.0 | 13.0 | 15.5 | 0.667 / 0.722 / 0.861 | triangular |
| `ebus_charger_per_bus` | MXN million per vehicle (2026, excl. IVA) | 0.8 | 2.1 | 3.5 | 0.0444 / 0.117 / 0.194 | triangular |
| `life_bus_diesel_years` | years | 10 | 12 | 15 |  | triangular |
| `life_minibus_years` | years | 7 | 9 | 12 |  | triangular |
| `life_van_years` | years | 5 | 7 | 10 |  | triangular |
| `life_ebus_years` | years | 12 | 15 | 18 |  | triangular |
| `diesel_price_pump_per_l` | MXN per litre (Dec 2026) | 23.5 | 25.76 | 28.0 | 1.31 / 1.43 / 1.56 | triangular |
| `diesel_price_per_l` | MXN per litre (2026) | 20.3 | 22.2 | 24.1 | 1.13 / 1.23 / 1.34 | triangular |
| `fuel_bus12m_l_per_km` | litres per km | 0.3 | 0.4 | 0.55 |  | triangular |
| `fuel_bus18m_l_per_km` | litres per km | 0.54 | 0.7 | 0.85 |  | triangular |
| `driver_cost_per_hour` | MXN per vehicle-hour (2026) | 91 | 140 | 212 | 5.06 / 7.78 / 11.8 | triangular |
| `maintenance_bus_per_km` | MXN per vehicle-km (2026) | 3.5 | 4.5 | 6.5 | 0.194 / 0.25 / 0.361 | triangular |
| `bus_opex_per_vkm` | MXN per vehicle-km (2026) | 18 | 26 | 38 | 1 / 1.44 / 2.11 | lognormal |
| `bus18m_opex_per_vkm` | MXN per vehicle-km (2026) | 26 | 34 | 45 | 1.44 / 1.89 / 2.5 | lognormal |
| `minibus_opex_per_vkm` | MXN per vehicle-km (2026) | 13 | 20 | 30 | 0.722 / 1.11 / 1.67 | lognormal |
| `van_opex_per_vkm` | MXN per vehicle-km (2026) | 9 | 14 | 22 | 0.5 / 0.778 / 1.22 | lognormal |
| `ebus_opex_per_vkm` | MXN per vehicle-km (2026) | 15 | 20 | 27 | 0.833 / 1.11 / 1.5 | lognormal |
| `bus_opex_per_vhour` | MXN per vehicle-hour (2026) | 270 | 390 | 570 | 15 / 21.7 / 31.7 | lognormal |
| `rail_opex_per_train_km` | MXN per train-km (2026) | 150 | 280 | 450 | 8.33 / 15.6 / 25 | lognormal |
| `discount_rate` | fraction per year | 0.06 | 0.1 | 0.12 |  | uniform |
| `horizon_years` | years | 20 | 30 | 40 |  | triangular |
| `vtts_mxn_per_hour` | MXN per person-hour (2026) | 60 | 104 | 160 | 3.33 / 5.78 / 8.89 | lognormal |
| `vtts_work_mxn_per_hour` | MXN per person-hour (2026) | 99 | 123 | 160 | 5.5 / 6.83 / 8.89 | triangular |
| `vtts_nonwork_mxn_per_hour` | MXN per person-hour (2026) | 59 | 74 | 96 | 3.28 / 4.11 / 5.33 | triangular |
| `optimism_bias_bus` | fraction of base estimate | 0.15 | 0.32 | 0.45 |  | triangular |
| `optimism_bias_rail` | fraction of base estimate | 0.4 | 0.57 | 0.68 |  | triangular |
| `optimism_bias_cable` | fraction of base estimate | 0.2 | 0.4 | 0.66 |  | triangular |
| `fx_mxn_per_usd` | MXN per USD | 17.5 | 18.0 | 19.7 |  | triangular |
| `capacity_bus_mixed` | passengers per hour per direction | 1500 | 2500 | 4000 |  | triangular |
| `capacity_bus_lane` | passengers per hour per direction | 3000 | 5000 | 7000 |  | triangular |
| `capacity_brt` | passengers per hour per direction | 9000 | 13000 | 20000 |  | triangular |
| `capacity_cable` | passengers per hour per direction | 2000 | 3000 | 4500 |  | triangular |
| `capacity_lrt` | passengers per hour per direction | 3500 | 8000 | 19000 |  | triangular |
| `capacity_rail_tt` | passengers per hour per direction | 900 | 1600 | 3000 |  | triangular |
| `vehcap_bus12m` | passengers | 80 | 95 | 100 |  | triangular |
| `vehcap_bus18m` | passengers | 140 | 160 | 160 |  | triangular |
| `vehcap_minibus` | passengers | 16 | 30 | 46 |  | triangular |
| `vehcap_van` | passengers | 10 | 15 | 19 |  | triangular |
| `vehcap_cable_cabin` | passengers | 8 | 10 | 10 |  | triangular |
| `speed_bus_mixed` | km/h | 12 | 15 | 18 |  | triangular |
| `speed_bus_lane` | km/h | 14 | 18 | 21 |  | triangular |
| `speed_brt` | km/h | 16 | 20 | 25 |  | triangular |
| `speed_cable` | km/h | 14 | 16 | 18 |  | triangular |
| `speed_lrt` | km/h | 25 | 30 | 35 |  | triangular |
| `speed_rail_tt` | km/h | 28 | 36 | 45 |  | triangular |
| `co2_bus12m_g_per_vkm` | g CO2 per vehicle-km | 780 | 1100 | 1310 |  | triangular |
| `co2_bus18m_g_per_vkm` | g CO2 per vehicle-km | 1500 | 2000 | 2200 |  | triangular |
| `co2_ebus_g_per_vkm` | g CO2e per vehicle-km | 400 | 530 | 620 |  | triangular |
| `nox_bus_euro6_g_per_vkm` | g per vehicle-km | 0.35 | 0.38 | 0.4 |  | uniform |


The JSON file has the full basis text and source URLs for each parameter. The sections below give the evidence.

## 3. Capital costs

### 3.1 BRT: Tijuana SITT (Ruta Troncal), the local anchor

The SCT *Memoria Documental CG-123*, §7.2 "Presupuesto y calendario de gasto autorizado" (p. 45), gives this authorized budget, in MXN million, excluding IVA except the total [7]:

| Component | MXN M (nominal, ~2015–16) | Share of infra | Derived unit cost | 2026 MXN (x1.6157) |
|---|---|---|---|---|
| Corredor troncal (S. Bolívar works, 4.56 km paving, lighting, signals, pre-trunks, fiber, station areas) | 315.63 | 34.1% | 315.63 / 25 km = 12.6 per km | 20.4 per km |
| Pedestrian and vehicle bridges (Ojeda, Puerta México–Centro, Frontera, 8 new and 5 rehabilitated footbridges) | 299.12 | 32.3% | 24.6 per km (corridor + bridges) | 39.7 per km |
| Stations (43) | 128.00 | 13.8% | 128 / 43 = 2.98 per station | 4.81 per station |
| 2 terminals + yards/workshops + CCO + fiber | 115.50 | 12.5% | 57.75 per terminal | 93.3 per terminal |
| Executive design + supervision | 66.54 | 7.2% | — | — |
| **Infrastructure subtotal** | **924.79** | 100% | 924.79 / 25 km = **36.99 per km** | **59.8 per km (USD 3.32 M/km)** |
| Rolling stock (30 Scania padrón + 120 Dina feeder buses) | 1,390.25 | — | 9.27 per vehicle (mixed fleet; may include more than vehicles) | 14.98 |
| Technology and fare collection | 150.00 | — | 1.0 per vehicle | 1.62 per vehicle |
| Total with IVA | 2,859.44 | — | — | — |

Notes. The corridor is 25 km with 43 stations. Banobras' press release gives 22.9 km and 45 stations [8]. The Memoria says the cost-benefit analysis (ACB) used a **30-year horizon** and replaced padrón buses every 12 years [7, §6.2]. Zeta (2019) reports MXN 1,200 M actually invested in infrastructure and ridership of 12,500 per day against 117,000 forecast [9]. That demand shortfall is relevant to the optimism-bias parameters.

### 3.2 BRT: other Mexican benchmarks

| Project | Source figures | Derivation (MXN M/km, nominal) | Price yr | 2026 MXN M/km | USD M/km |
|---|---|---|---|---|---|
| SITT Tijuana | 924.79 infra / 25 km | 36.99 | 2016 | 59.8 | 3.32 |
| BRT Mexicali Línea Exprés 1 (Fonadin fact sheet; buses provided by operators) | 713 total / 22.2 km | 32.12 | 2016 | 51.9 | 2.88 |
| Ecovía Monterrey | 1,637.5 total (incl. buses >400) / 30 km; 39 stations, 2 terminals | (1,637.5 − 400) / 30 = 41.25 | 2013 | 73.2 | 4.07 |
| BRT La Laguna (Fonadin fp72) | infrastructure 1,057 excl. IVA / 25.4 km | 41.61 | 2014 | 71.0 | 3.95 |
| Metrobús L7 (Reforma) | civil works ~1,300 / 15 km (total 2,800 incl. 90 buses at 11 M each) | 86.67 | 2017 | 132.1 | 7.34 |
| Mi Macro Periférico | Stage 1 6,365 − 1,737 private buses = 4,628 / 41.5 km | 111.52 | 2020 | 151.2 | 8.40 |
| Metrobús L5 extension | 2,154 infra / 18.5 km, 34 stations (+560 for 85 buses) | 116.43 | 2020 | 157.8 | 8.77 |

Sources for the rows: [10, 11, 12, 13, 14, 15, 16, 17].

ITDP *BRT Planning Guide* §2.2, Table 2.2, gives Mexican BRT cost per km in 2013 USD [18]. Converted at 12.77 MXN/USD and x1.7751: Optibús León E1 2.68 → 60.7; Vivebús Chihuahua 3.86 → 87.4; Ecovía 4.27 → 96.9; Metrobús L1–4 6.22 → 140.9; Metrobús L5 6.35 → 144.0; RUTA Puebla L1 6.53 → 147.9; Mexibús L1 7.86 → 178.2; Mexibús L3 8.93 → 202.5; RUTA Puebla L2 12.43 → 281.8 (2026 MXN M/km). The ITDP world averages are USD 11.5 M/km for lower-income countries and USD 10.1 M/km for higher-income countries, both in 2013 USD.

**Synthesis.** The 7 documented infrastructure-only values have a median of 73.2 MXN M/km. All 16 observations have a median of 136.5 and an IQR of 71.6–156.2. ITDP values for the same project run higher than the documented ones (Ecovía 96.9 vs 73.2), probably because the scope differs. **`brt_capex_per_km` = 55 / 100 / 160.** The central value is the midpoint of the two medians. Use the low value for a SITT-style corridor that reuses existing pavement. Use the high value for full-depth reconstruction (Mi Macro, Metrobús L5). The cost split follows the SITT shares above: busway 66.5%, stations 13.8%, terminals 12.5%, design 7.2%.

**Stations.** SITT works out to 4.8 MXN M (2026) per station. Mi Macro Periférico: Fonadin's 773 MXN M for stations / 42 = 18.4 (2020) x1.3555 = **24.9** [15]. **`brt_station_unit_cost` = 3 / 6 / 25.**

### 3.3 Bus-lane-only corridors, shelters, enforcement

- **Tuzobús, Pachuca (2026):** 29 MXN M for 21.21 km of bollards, buoys, "kayaks" and delineators = **1.37 MXN M/km** [19].
- **US red-paint lane:** USD 308,000 per mile, repainted every 5 years. White striping is USD 100,000 per mile plus USD 10,000 per mile per year maintenance [20]. The per-km paint figure is 308,000 / 1.609 = 191,400, x18.93 MXN/USD (2017) x1.5237 = 5.5 MXN M/km. The UCLA ITS tactical-transit-lane review gives about USD 100,000 per mile [21].
- **Enforcement:** the Mexibús camera-enforcement contract (2025) is 707.485 MXN M over 52 months = 163.3 MXN M/yr, covering 38 stations on 4 lines [22].
- **Shelters:** Nuevo León (Sept 2025) allocated 100 MXN M for 500 solar-lit shelters (3 models, largest 6 x 2.7 x 1.2 m), about 0.20 MXN M each, or 0.207 in 2026 MXN [23, 24].

### 3.4 Fare collection / ITS

SITT: 150 MXN M for 150 vehicles = 1.0 per vehicle (2016) → 1.6 (2026). Metrobús L7: about 100 MXN M for fare collection plus about 100 MXN M for passenger information and navigation, for 90 buses = 2.22 (2017) → 3.4 [7, 14]. La Laguna: 103 MXN M for control and fare collection (private) [11]. **`fare_its_capex_per_vehicle` = 0.8 / 1.6 / 3.4.**

### 3.5 Aerial cable car (monocable detachable gondola)

| Line | Cost (MXN M, nominal) | km | Stations | Price yr | MXN M/km nominal | 2026 MXN M/km |
|---|---|---|---|---|---|---|
| Mexicable L1 (Ecatepec) | 1,700 (est. 1,228) | 4.9 | 7 | 2016 | 346.9 | 560.6 |
| Cablebús L1 (GAM) | 2,925 | 9.2 | 6 | 2020 | 317.9 | 431.0 |
| Cablebús L2 (Iztapalapa) | 3,183 | 10.6 | 7 | 2020 | 300.3 | 407.0 |
| Mexicable L2 | 2,500 | 8.4 | 7 | 2022 | 297.6 | 353.8 |
| Cablebús L3 (Chapultepec) | 2,816 (contract; est. 2,264) | 5.42 | 6 | 2023 | 519.6 | 585.2 |
| Cablebús L4 (Tlalpan) | 4,700 | 11.4 | 9 | 2026 | 412.3 | 412.3 |
| Cablebús L5 | 7,800 | ~16 | 12 | 2026 | 487.5 | 487.5 |
| Cablebús L6 | ~4,800 | 12.4 | 7 | 2026 | 387.1 | 387.1 |
| Puebla STC (4 lines) | 6,965.6 | 13.61 | 9 | 2026 | 511.8 | 511.8 |

Sources: [25, 26, 27, 28, 29, 30, 31, 32]. Some figures may include IVA: Puebla has another figure of "6,752 incl. IVA", and the CDMX sources don't say. Treat the cable values as possibly IVA-inclusive, which is conservative.

- **Median all-in:** 431 MXN M/km (2026) = USD 23.9 M/km → `cable_capex_all_in_per_km` 354 / 431 / 590.
- **Split into line and stations:** least-squares fit without intercept of 2026 total cost on (km, stations) across the 9 lines gives **330.9 MXN M per km + 164.0 MXN M per station** → `cable_capex_per_km` 250 / 330 / 450 and `cable_capex_per_station` 100 / 164 / 250. Check against Cablebús L2: 10.6 x 330.9 + 7 x 164.0 = 4,656 vs 4,315 actual.
- **Puebla breakdown (Nov 2026):** about 5,000 MXN M electromechanical and about 1,750–1,760 MXN M civil works for 9 stations and 94 towers [32].
- **World Bank (2021), capex in 2020 USD [33]:** Mexicable 97.4 / 4.8 km = 20.3 USD M/km; La Paz 831 / 30.5 = 27.2; TransMiCable 73.7 / 3.3 = 22.3; Santo Domingo L1 69.2 / 5.16 = 13.4; Cali 35 / 2.79 = 12.5. Converted (x21.49 x1.3555) that is 365–794 MXN M/km (2026).
- **O&M:** Cablebús L1+L2 maintenance and repair was estimated at 263.691 MXN M/yr in 2021 [34]. That is 13.3 per km per year, or 17.1 in 2026 MXN. The 2024 annual major inspection cost 100 MXN M for both lines [35]. Puebla's planned operating cost is 105 MXN M/yr / 13.61 km = 7.7 [31]. World Bank figures: TransMiCable USD 29.5 M over 5.5 years for 3.3 km = 1.63 USD M per km per year; Santo Domingo L1 USD 4.65 M per year / 5.16 km = 0.90; La Paz Red, Yellow and Green lines USD 13.7 M per year for about 10 km (2014) [33]. → `cable_opex_per_km_year` 8 / 15 / 30 MXN M.

### 3.6 Rail on the existing Tijuana–Tecate freight line, and light rail

- **Tijuana–Tecate interurban (BCE Expressway / Citcomex concession, 2021):** stage 1 is 27.41 km with 7 stations and 2 terminals (Garita San Ysidro to Ejido Maclovio Rojas). Investment 3,478 MXN M, 100% private, 45-minute trip, 30,000–40,000 passengers per day [36]. 3,478 / 27.41 = 126.9 MXN M/km (2021) x1.2825 = **162.7** (USD 9.0 M/km). SCT tender LPN-CITF-001-2020: 2,836 MXN M for about 27 km = 105.0 (2020) → 142.4 [37]. The concession was later contested and cancelled. In 2025 the freight concessionaire (Baja California Railroad) said the line "is not in condition" for passengers and that a separate passenger track would be needed [38]. That is the reason for the high-end value.
- **US commuter rail on freight corridors:** SunRail phase 1 cost USD 357.2 M for 31.5 miles = USD 7.05 M/km, excluding USD 641 M paid to CSX for the corridor [39]. Austin MetroRail estimate: USD 3.5 M per mile = USD 2.2 M/km (2007) [40]. Transit Costs Project (2025): USD 45 M per mile for a lightly used freight line and USD 92–95 M per mile for a heavily used one [41].
- → **`rail_upgrade_capex_per_km` = 80 / 150 / 300 MXN M** (USD 4.4 / 8.3 / 16.7 M).
- **New light rail:** Campeche (2025), 15.2 km at grade: 4,200 / 15.2 = 276.3 → 286 [42]. Guadalajara L4 (Dec 2025), 21 km, 8 stations: FONADIN total 11,281 (FONADIN 2,000, Jalisco 2,100, private 7,181; initial budget 9,725) / 21 = 537.2 (2024) → 578 [43, 44]. → `lrt_capex_per_km` 250 / 400 / 600.

## 4. Vehicles

All prices are excluding IVA, in 2026 MXN M.

| Vehicle | Evidence | 2026 MXN M |
|---|---|---|
| 12 m diesel Euro VI (low-entry) | RTP 2020, Volvo, 34 units of 12–12.5 m and 44 of 10–11 m: 4.386 per unit (Magazzine) or 4.75 + IVA (automotores-rev) [45]; RTP 2019 low-entry 4.239, regular-entry 2.985 [46] | 5.95–6.44 (2020); 5.94 / 4.18 (2019) |
| 12 m (front-engine) | Mercedes-Benz OF 1321/48 2025, 3.1 incl. IVA [47] | 2.67 |
| 18 m articulated diesel | RTP 2019 for Metrobús, Volvo: 7.363 per unit, subtotal 132.534 for 18 [48] | 10.3 |
| Midibus 8–10 m | Mercedes MBO 1421/60 2024, 2.188 (listing) [49]; Yutong 9.9 m Euro VI, RTP 2022: 693.866 / 170 = 4.08 [50] | 2.0–2.4; 4.2–4.85 |
| Van (Hiace) | 2026 list: 0.732 (Ventanas), 0.831 (12 pax), both incl. IVA [51] | 0.63–0.72 |
| 12 m e-bus or trolleybus | Yutong trolleybus CDMX 7.2 (2019), 7.5 (2020) [52] | 10.1–10.2 |
| 18 m e-bus | Metrobús L3 13.0 (2022) [53]; León Optibús Yutong 18.21 m, 13.0 + IVA (Dec 2026) [54, 55] | 15.5; 13.0 |
| E-bus charger per bus | ICCT/ZEBRA 0.6 / 1.6 / 2.7 (2021) [56] | 0.77 / 2.05 / 3.46 |

Useful life: Metrobús replaces diesel buses after 10 years; ICCT assumes 15 years for e-buses with a battery replacement in year 8 (1.9 MXN M, 2021) [56]; SITT's ACB replaced padrón buses every 12 years [7]. No Mexican source was found for midibus or van life, so those values are assumptions.

## 5. Operating costs

### 5.1 Inputs

- **Diesel (CNE-reported, 9 Dec 2026):** Tijuana average 25.76 MXN/L; Baja California 25.86; national 26.97 [57, 58]. Excluding IVA: 25.76 / 1.16 = **22.21**.
- **Fuel consumption:** Metrobús L4 12 m Euro V 0.59 L/km and L3 18 m 0.77 L/km (operator-reported) [56]. The CFF/C40 CDMX baseline is 0.32 L/km for 12 m and 0.54 L/km for articulated [59]. Mexican telemetry for B2 buses (19 t) averages 0.227 L/km (777 gCO2/km); a CDMX field study measured 0.41 L/km [60]. REPIC gives 0.40 L/km for 12 m [61].
- **Wages:** the 2026 minimum wage in the northern border free zone (ZLFN), which includes Tijuana, is 440.87 MXN/day = 13,409.80 per month [62]. Jooble's Tijuana transit-operator salary is 181,164–221,004 MXN/yr [63]. Employer on-costs (IMSS, INFONAVIT, SAR, state payroll tax, aguinaldo, prima vacacional) add about 31–34% to gross pay [64].
  - Driver cost per vehicle-hour = gross wage x on-cost factor / productive hours per month: 14,000 x 1.30 / 200 = **91**; 18,000 x 1.40 / 180 = **140**; 24,000 x 1.50 / 170 = **212** MXN/h.
- **Maintenance:** Metrobús preventive-maintenance contract rates (2021) are 3.4 MXN/km for 12 m diesel and 3.6 for 18 m diesel; electric 2.4–3.0. Inflated x1.2825 these are 4.4 / 4.6 and 3.1 / 3.8 [56].

### 5.2 Bottom-up cost per vehicle-km (2026 MXN, excluding capital recovery)

| Item | 12 m diesel | 18 m diesel BRT | Midibus | 12 m e-bus |
|---|---|---|---|---|
| Energy | 0.40 x 22.21 = 8.9 | 0.77 x 22.21 = 17.1 | 0.25 x 22.21 = 5.6 (assumed L/km) | 3.34 x 1.2825 = 4.3 |
| Driver | 140 / 15 km/h = 9.3 | 140 / 18 = 7.8 | 9.3 | 9.3 |
| Maintenance | 4.5 | 4.6 | 3.0 (assumed) | 3.8 |
| Subtotal | 22.7 | 29.5 | 17.9 | 17.4 |
| Insurance, admin, overhead (+15%, assumption) | **26.1** | **33.9** | **20.6** | **20.0** |

**Cross-check, Mérida Va y Ven:** the transport agency (ATY) paid operators 31 MXN per km, guaranteeing 270 km per unit per day (8,370 MXN per unit per day; 832 units). The rate had been frozen for about 4 years as of May 2026, when a reform replaced it with fixed + variable + capital components [65, 66]. 31 x 1.1887 (2022) = 36.8 MXN/km including capital recovery. Capital recovery is about 8.0 MXN/km: a 4.5 MXN M bus (2024) [67] is 4.84 in 2026 MXN; x 0.1627 (10-yr annuity at 10%) / (270 x 365 km) = 8.0. That leaves **about 28.8 MXN/km excluding capital**, consistent with the 26.1 bottom-up. Older Metrobús concessions paid 20.00–34.20 MXN/km (dates not shown on the transparency page) [68].

**Rail O&M.** No public Mexican per-train-km figure was found. US commuter rail (2023): USD 8,265.8 M / 342.2 M vehicle revenue miles = USD 24.16 per car-mile = USD 15.0 per car-km, or about USD 30 per 2-car train-km [69]. Assume 60% of that is labor and Mexican labor costs about 20% of US labor: 30 x (0.6 x 0.2 + 0.4) = USD 15.6 = **281 MXN per train-km**. This is a transfer value and carries a wide range: 150 / 280 / 450.

## 6. Economic appraisal parameters

- **Social discount rate: 10% real (confirmed).** The SHCP Unidad de Inversiones set it in oficio circular 400.1.410.14.009 (13 Jan 2014, effective 16 Jan 2014), under numeral 31 of the *Lineamientos para la elaboración y presentación de los análisis costo y beneficio* (DOF 30 Dec 2013). The rate had been 12% before 2014 [70, 71]. The ASF reports a 2016 review that kept 10% [72]. A 2022 re-estimation confirmed 10% as the official rate, with Monte Carlo results of 10–11.7% [73].
- **Horizon:** the SITT ACB used 30 years [7]. Puebla's Cablebús ACB used 32 years, with an IRR of 12.27% and an NPV of 1,541.49 MXN M [31]. → 20 / 30 / 40.
- **Value of travel time (IMT method, used by CEPEP/SHCP-format ACBs):** hourly wage SHP = (FIP x SMGP x 7) / HTP, and non-work = 0.3 x (2 x SHP).
  - IMT *Notas* 207 (Jan–Feb 2024) [74], 2024 MXN/h: national work 92.11, non-work 55.27. **Norte region (includes Baja California)** work 114.20, non-work 68.52. Higher-income tiers (Norte): >3 minimum wages 271.38 / 162.83; >5 minimum wages 386.85 / 232.11. IMT suggests a +30% uplift for non-wage income.
  - In 2026 MXN (x1.0756): Norte work 122.8, non-work 73.7. Weighted with the 61.8% work share used in a 2024 Chihuahua SHCP-format ACB [75]: 0.618 x 122.8 + 0.382 x 73.7 = **104.1 MXN/h** (USD 5.78).
  - CEPEP's 2020 national VST was 70.07 MXN/h (= 95.0 in 2026 MXN). CEPEP recommends it only for profile-level studies and asks for a project-specific VST at feasibility level [76].
- **Optimism bias / reference class.** Flyvbjerg, Glenting and Rønnest for UK DfT (2004) give capital-cost uplifts at P50 / P80 / P90 [77, 78]:
  - Roads class (includes bus-lane schemes and guided buses on wheels): 15% / 32% / 45%.
  - Rail class (metro, light rail, guided bus on tracks, conventional rail): 40% / 57% / 68%.
  - Fixed links: 23% / 55% at P50 / P80.
  - Mean rail overrun is 44.7% (n = 58, s.d. 38.4) [79].
  - UK Green Book upper bounds are 44% for standard and 66% for non-standard civil engineering [80].
  - Mexican outturns: Ecovía +15.4%; Guadalajara L4 +16.0% (9,725 → 11,281); Cablebús L3 +24.4%; Mexicable L1 +38.4%; Metrobús L7 +86.7% (1,500 → 2,800, scope change); SITT 1,600 → 2,859 (+79%, scope change).
  - SITT demand came in at 12,500 per day against 117,000 forecast [9]. Use a demand haircut alongside the cost uplift.

## 7. Capacities, vehicle sizes and speeds

| Mode | Practical capacity (pphpd) | Evidence |
|---|---|---|
| Bus in mixed traffic | 1,500 / 2,500 / 4,000 | Derived: 30–50 buses/h x 50–80 pax. IRC:124 says one-lane station areas handle about 70 buses/h (~5,000 pphpd) [81] |
| Bus lane | 3,000 / 5,000 / 7,000 | IRC:124: 50–60 buses/h per sub-stop [81]. World Bank: 90 articulated/h x 100 = 9,000 [82] |
| BRT, no passing lanes | 9,000 / 13,000 / 20,000 | ITDP: single lane ~13,000; 38,000 with passing lanes [83, 84]. Istanbul ~20,000 [85]. TransMilenio 41,000–45,000 [86] |
| Cable (MDG) | 2,000 / 3,000 / 4,500 | World Bank table [33]. Puebla 1,000–2,500 planned [31] |
| LRT | 3,500 / 8,000 / 19,000 | Reported range [87]. Central is an assumption |
| Tijuana–Tecate rail | 900 / 1,600 / 3,000 | Derived from 300–400 pax trains every 15–30 min on single track |

**Vehicle capacities:** 12 m bus 95–100 (Metrobús L4; Volvo B8R, 35 seated) [56, 88]. 18 m bus 160 [56]. Tijuana calafia 16–30, some routes running units of 14–46. Route vans or microbuses 10–19 [89]. Cable cabin 10 [29]. Campeche rubber-tired vehicle 300 [42].

**Commercial speeds (km/h):**
- Mixed traffic: Insurgentes before Metrobús ran at 14.5 [90].
- BRT: Metrobús system average 16.3 [91]; Metrobús L1 end-to-end 21–23 [90].
- Cable car: Cablebús L1 9.2 km / 33 min = 16.7; L2 15.9; L3 15.5; Mexicable 15.2.
- LRT: Guadalajara L4 21 km / 38 min = 33.2; Campeche 30.
- Tijuana–Tecate (planned): 27.41 km / 45 min = 36.5.

## 8. Emission factors (optional)

| Vehicle | CO2 (g/vkm) | NOx / PM2.5 (g/vkm) | Source |
|---|---|---|---|
| 12 m diesel | 780 / 1,100 / 1,310 | Euro V 5.86 / 0.08; Euro VI 0.35 / 0.02 | [61, 60, 56] |
| 18 m diesel | 1,500 / 2,000 / 2,200 | Euro V 7.19 / 0.10; Euro VI 0.40 / 0.03 | [61, 56] |
| 12 m e-bus (grid) | 0.444 t/MWh x 1.2 kWh/km = 533 | 0 tailpipe | [92, 56] |

## 9. Caveats

1. **Fonadin pages.** fonadin.gob.mx and the Metrobús transparency site did not respond during research. Their figures (Mexicali, La Laguna, Metrobús per-km payments) come from the indexed text of those pages, not from a direct read of the full sheets.
2. **IVA treatment.** Press figures for cable lines and light rail do not always say whether IVA is included. If they include it, the per-km values are up to 16% too high, so the error is conservative.
3. **Assumptions.** These values come from no source: the 15% overhead markup, midibus fuel and maintenance, van operating costs, vehicle life for midibuses and vans, the LRT central capacity, and the rail O&M transfer. Each one is flagged in the JSON basis text.
4. **FX for 2026.** No official full-year 2026 average was available at access. The 18.0 MXN/USD value is SHCP's revised estimate, and the peso weakened to about 19.7 in late November 2026.
5. **Tijuana–Tecate rail.** The 2021 concession cost (162.7 MXN M/km in 2026 terms) assumed shared use of the freight track. The freight operator's 2025 statement that a separate passenger track would be needed points toward the high end.

## 10. Bibliography (all accessed December 2026)

1. INEGI. Boletín INPC, November 2026 (published 9 December 2026). https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/inpc/inpc_2q2026_12.pdf
2. Calcu.mx. "INPC histórico de México" (monthly series, base 2Q-Jul-2018). Accessed December 2026. https://calcu.mx/inpc/historico
3. CEFP. CEFP/029/2026 (June 2026): FIX H1-2026 average and SHCP 2026 estimate. https://www.cefp.gob.mx/publicaciones/documento/2026/cefp0292026.pdf
4. El Comercio (MX). "Precio del dólar en México hoy, lunes 30 de noviembre de 2026… FIX." 30 November 2026. https://elcomercio.pe/mag/respuestas/mx/precio-del-dolar-en-mexico-hoy-lunes-30-de-noviembre-de-2026-tipo-de-cambio-usd-a-mxn-cuanto-vale-y-cotizacion-de-banxico-fix-nnda-nnrt-noticia/
5. CEFP. Reporte Económico 2.6.1, 2 January 2026 (FIX annual averages 2023–2025). https://www.cefp.gob.mx/ixDOCs/2017/261-260102.pdf
6. CEFP. "Tipo de Cambio FIX, 2010–2020" (261-200320). 2020. https://www.cefp.gob.mx/ixDOCs/2017/261-200320.pdf
7. SCT. "Memoria Documental CG-123: Establecer, junto con el gobierno estatal, un sistema de transporte articulado BRT en la ciudad de Tijuana", periodo 2012–2017. §6.2 (pp. 33–38), §7.2 budget table (p. 45), §7.3 contracts (p. 46). https://micrs.sct.gob.mx/images/DireccionesGrales/UE/Transparencia/rendicion-de-cuentas/MD/55_MD.pdf
8. Banobras. "Obras del SITT de Tijuana llevan 94% de avance, constata en visita el Director General de Banobras." Press release, 2016. https://www.gob.mx/banobras/prensa/obras-del-sitt-de-tijuana-llevan-94-de-avance-constata-en-visita-el-director-de-banobras?idiom=es
9. Semanario ZETA. "SITT: inconcluso, ineficaz y caro." April 2019. https://zetatijuana.com/2019/04/sitt-inconcluso-ineficaz-y-caro/
10. FONADIN. "BRT Mexicali Línea Exprés 1" project sheet (713 MXN M; Fonadin 233 MXN M; 22.2 km; 52 stops). c. 2016. Site unreachable at access; figures from indexed text. https://www.fonadin.gob.mx/wp-content/uploads/2016/08/BRT-Mexicali-L%C3%ADnea-Expr%C3%A9s-1.pdf
11. FONADIN. "BRT Corredor Troncal de La Laguna" (fp72) project sheet. Figures as authorized in 2014. Site unreachable at access; figures from indexed text. https://www.fonadin.gob.mx/fni2/fp72/
12. Expansión. "Monterrey también construirá Metrobús." 31 March 2011. https://expansion.mx/obras/2011/03/31/monterrey-metrobus-transporte-publico
13. Indicador Automotriz. "Entra en operaciones Ecovía." 2014. https://www.indicadorautomotriz.com.mx/autobuses/entra-en-operaciones-ecovia/
14. Excélsior. "Línea 7 del Metrobús costó 2 mil 800 millones de pesos." 15 February 2018. https://www.excelsior.com.mx/comunidad/2018/02/15/1220552
15. El Financiero. "Alfaro encabeza inicio de obras de Mi Macro Periférico…" 2019 (financing table: 9,401 MXN M; Fonadin 773 MXN M for stations). https://www.elfinanciero.com.mx/nacional/alfaro-encabeza-inicio-de-obras-de-mi-macro-periferico-el-proyecto-de-transporte-publico-mas-grande-del-pais/
16. SEMOVI CDMX. "Inicia lunes 3 de mayo operación en ampliación de L5 del Metrobús." April 2021. https://semovi.cdmx.gob.mx/comunicacion/nota/conjunto-inicia-lunes-3-de-mayo-operacion-en-ampliacion-de-l5-del-metrobus
17. Expansión Obras. "La ampliación de la Línea 5 del Metrobús quedará lista en noviembre." 4 September 2018. https://obras.expansion.mx/construccion/2018/09/04/la-ampliacion-de-la-linea-5-del-metrobus-quedara-lista-en-noviembre
18. ITDP. *BRT Planning Guide*, §2.2 "Costs", Tables 2.1–2.2 (2013 USD/km). https://brtguide.itdp.org/branch/master/guide/why-brt/costs
19. Quadratín Hidalgo. "Delimitar carril del Tuzobús costó 29 mdp en Pachuca." 2026. https://hidalgo.quadratin.com.mx/municipios/delimitar-carril-del-tuzobus-costo-29-mdp-en-pachuca/
20. "Strategies and Barriers in Effective Bus Lane Implementation and Management: Best Practices for Use in the Greater Washington, D.C. Region" (ResearchGate, 2018; cites the 2017 TPB study). https://www.researchgate.net/publication/327317583_Strategies_and_Barriers_in_Effective_Bus_Lane_Implementation_and_Management_Best_Practices_for_Use_in_the_Greater_Washington_DC_Region
21. UCLA ITS. "Best Practices in Implementing Tactical Transit Lanes." 2019. https://www.its.ucla.edu/wp-content/uploads/sites/6/2019/02/Best-Practices-in-Implementing-Tactical-Transit-Lanes-1.pdf
22. El Universal. "Habrá fotomultas para evitar invasión de carril de Mexibús." 2025. https://www.eluniversal.com.mx/metropoli/habra-fotomultas-para-evitar-invasion-de-carril-de-mexibus/
23. T&T. "Nuevo León incorpora 25 autobuses y anuncia 500 parabuses." September 2025. https://www.tyt.com.mx/nota/nuevo-leon-incorpora-25-autobuses-y-anuncia-500-parabuses
24. ABC Noticias. "Costarán 200 mil pesos cada uno; avanza instalación de nuevos parabuses en NL." 18 September 2025. https://abcnoticias.mx/local/2025/9/18/costaran-200-mil-pesos-cada-uno-avanza-instalacion-de-nuevos-parabuses-en-nl-257693.html
25. Wikiwand/Wikipedia (es). "Mexicable" (Line 1 cost 1,228 → 1,700 MXN M). Secondary source. https://www.wikiwand.com/es/Mexicable
26. Gobierno CDMX Portal Ciudadano. "Líneas 1 y 2 del Cablebús con 80% de avance en construcción." 2020. https://www.cdmx.gob.mx/portal/articulo/lineas-1-y-2-del-cablebus-con-80-de-avance-en-construccion
27. Excélsior. "En julio serán inauguradas las líneas 1 y 2 del Cablebús." June 2021. https://www.excelsior.com.mx/comunidad/en-julio-seran-inauguradas-las-lineas-1-y-2-del-cablebus/1457330
28. IMER Noticias. "Inicia operaciones Línea 2 del Mexicable; unirá al Edomex con CDMX." March 2023. https://noticias.imer.mx/blog/inicia-operaciones-linea-2-del-mexicable-unira-al-edomex-con-cdmx/
29. Expansión Obras. "Línea 3 del Cablebús: mapa, estaciones, ruta, precio, horarios." 25 September 2024. https://obras.expansion.mx/infraestructura/2024/09/25/linea-3-del-cablebus-mapa-estaciones-ruta-precio-horarios
30. Punto de Referencia. "Gobierno capitalino reporta avances en tres nuevas líneas de Cablebús; inversión supera los 17 mil mdp." 4 August 2026. https://puntodereferencia.mx/cdmx/gobierno-capitalino-reporta-avances-en-tres-nuevas-lineas-de-cablebus-inversion-supera-los-17-mil-mdp
31. Infobae. "Cablebús en Puebla: tarifas, rutas y estaciones del nuevo sistema de transporte." 18 May 2026. https://www.infobae.com/mexico/2026/05/18/cablebus-en-puebla-tarifas-rutas-y-estaciones-del-nuevo-sistema-de-transporte/
32. Capital Puebla. "Cerca de 5 mil millones de pesos del contrato del Cablebús van a componentes electromecánicos: Parra." 30 November 2026. https://capitalpuebla.com/2026/11/30/cerca-de-5-mil-millones-de-pesos-del-contrato-del-cablebus-van-a-componentes-electromecanicos-parra/
33. World Bank. *Urban Aerial Cable Cars as Mass Transit Systems: Case Studies, Technical Specifications and Business Models.* 2021. Summary table p. 12; data sheets. https://documents1.worldbank.org/curated/en/140251611326011996/txt/Urban-Aerial-Cable-Cars-as-Mass-Transit-Systems-Case-Studies-Technical-Specifications-and-Business-Models.txt
34. El Universal. "Costará 263 mdp al año dar mantenimiento al Cablebús." 2021. https://www.eluniversal.com.mx/metropoli/costara-263-mdp-al-ano-dar-mantenimiento-al-cablebus/
35. El Universal. "Mantenimiento a las 2 líneas del Cablebús cuesta 100 mdp." July 2024. https://www.eluniversal.com.mx/metropoli/mantenimiento-a-las-2-lineas-del-cablebus-cuesta-100-mdp/
36. SanDiegoRed. "Tijuana-Tecate interurban train will have an investment of 3,500 million pesos." 2021. https://www.sandiegored.com/en/news/213892/TijuanaTecate-interurban-train-will-have-an-investment-of-3500-million-pesos/
37. Semanario ZETA. "SCT frena Tren Interurbano Tijuana-Tecate." February 2021. https://zetatijuana.com/2021/02/sct-frena-tren-interurbano-tijuana-tecate/
38. El Sol de Tijuana. "Inviable el tren de pasajeros sobre vía Tijuana-Tecate, señala Baja California Railroad." 2025. https://oem.com.mx/elsoldetijuana/local/inviable-el-tren-de-pasajeros-sobre-via-tijuana-tecate-senala-baja-california-railroad-23379287
39. Business Observer. "Tied to the Tracks." 16 April 2009. https://www.businessobserverfl.com/news/2009/apr/16/tied-tracks/
40. Metro Jacksonville. "Rail on a Budget: Austin's MetroRail." September 2007. https://archive.metrojacksonville.com/article/2007-sep-rail-on-a-budget-austins-metrorail/
41. Transit Costs Project. "Momentum" (intercity rail cost report). 2025. https://transitcosts.com/momentum/
42. Diario de Yucatán. "Tren ligero de Campeche… $4,200 millones por 15 km." 5 July 2025. https://www.yucatan.com.mx/mexico/2025/07/05/tren-ligero-de-campeche-robo-en-despoblado-4200-millones-por-15-km.html
43. Líder Empresarial. "Línea 4 Tlajomulco: fechas, estaciones y todo lo que debes saber" (FONADIN financing 11,281 MXN M). https://www.liderempresarial.com/linea-4-tlajomulco-fechas-estaciones-y-todo-lo-que-debes-saber/
44. SITEUR. "Puesta en operación de la Línea 4 del Tren Ligero conectará Tlajomulco con la metrópoli en solo 38 minutos." December 2025. https://www.siteur.gob.mx/index.php/noticias/item/puesta-en-operacion-de-la-linea-4-del-tren-ligero-conectara-tlajomulco-con-la-metropoli-en-solo-38-minutos
45. Revista Magazzine. "Gana Volvo Group licitación de 78 buses para RTP." 2020. https://revistamagazzine.com/autobuses/gana-volvo-group-licitacion-de-78-buses-para-rtp/
46. RTP CDMX. "Volvo gana nueva licitación de 100 autobuses." 2019. https://www.rtp.cdmx.gob.mx/comunicacion/nota/volvo-gana-nueva-licitacion-de-100-autobuses
47. Autobuses Mercedes-Benz México. "Bus Store" (price list incl. IVA). Accessed December 2026. https://autobusesmercedesbenz.com.mx/bus-store/
48. RTP CDMX. "Resuelve RTP licitación de 18 autobuses articulados." September 2019. https://rtp.cdmx.gob.mx/comunicacion/nota/resuelve-rtp-licitacion-de-18-autobuses-articulados
49. MercadoLibre México. Mercedes-Benz bus listings (MBO 1421/60 2024). Accessed December 2026. https://listado.mercadolibre.com.mx/autobuses-mercedes-benz-en-venta
50. Crónica. "Empresa Yutong gana licitación para la compra de 170 unidades de RTP." June 2022. https://www.cronica.com.mx/metropoli/empresa-yutong-gana-licitacion-compra-170-unidades-rtp.html
51. Autovalor.mx. "Toyota Hiace 2026 — Precio y ficha técnica en México." Accessed December 2026. https://autovalor.mx/autos/toyota/hiace
52. Forbes México. "Electromovilidad en CDMX: una carrera entre empresas chinas con una ganadora (hasta ahora)." 2022. https://forbes.com.mx/electromovilidad-en-cdmx-una-carrera-entre-empresas-chinas-con-una-ganadora-hasta-ahora/
53. El Financiero. "La Línea 3 del Metrobús será totalmente eléctrica." 20 June 2022. https://www.elfinanciero.com.mx/cdmx/2022/06/20/la-linea-3-del-metrobus-sera-totalmente-electrica-asi-funcionara/?outputType=amp
54. Transporte.mx. "León estrena 10 orugas eléctricas: los 315 millones coinciden con el presupuesto para 19." December 2026. https://transporte.mx/leon-autobuses-electricos-optibus-315-millones-19-unidades-recarga-2026/
55. Pasajero7. "León incorpora diez autobuses eléctricos al Optibús con una inversión superior a 315 millones de pesos." December 2026. https://www.pasajero7.com/leon-incorpora-diez-autobuses-electricos-al-optibus-una-inversion-superior-a-315-millones-pesos/
56. ICCT / C40 / ZEBRA. "Estrategia de despliegue de flota eléctrica… Metrobús Líneas 3 y 4." March 2022. Table 3 (p. 17), Table 4 (pp. 18–19), Table 6 (p. 24). https://theicct.org/wp-content/uploads/2022/03/hdv-latam-estrategia-despliegue-flota-electrica-sistema-corredores-transporte-publico-ciudad-mexico-metrobus-lineas-3-y-4.pdf
57. GasolinerasMX. Tijuana station page with CNE-reported averages as of 9 December 2026. https://gasolinerasmx.mx/baja-california/municipio-de-tijuana/estacion-piru-s-a-de-c-v-3/
58. Infobae. "Nacionales: cuál es el precio de la gasolina este 10 de diciembre." 11 December 2026. https://www.infobae.com/mexico/2026/12/11/nacionales-cual-es-el-precio-de-la-gasolina-este-10-de-diciembre/
59. C40 Cities Finance Facility. "Ciudad de México: Análisis de tecnologías alternas para buses." August 2018. https://cff-prod.s3.amazonaws.com/storage/files/PIs80IcOqzk4hFlotshZdAdQGWckCv486mx2uURJ.pdf
60. "Consumo energético de vehículos pesados en México." Dialnet, 2022. https://dialnet.unirioja.es/descarga/articulo/8901949.pdf
61. REPIC. "Rendimiento real de buses híbridos y eléctricos." 2020. https://www.repic.ch/wp-content/uploads/2020/07/Spanisch.pdf
62. CONASAMI. "Incremento a los salarios mínimos para 2026." December 2025 (DOF 9 Dec 2025). https://www.gob.mx/conasami/articulos/incremento-a-los-salarios-minimos-para-2026?idiom=es
63. Jooble. "Salario de operador transporte público en Tijuana, B.C." Accessed December 2026. https://mx.jooble.org/salary/operador-transporte-publico/Tijuana,-B.C.
64. Ginia. "¿Cuánto cuesta un empleado en México? Desglose 2026." 2026. https://www.ginia.io/blog/cuanto-cuesta-empleado-mexico
65. Diario de Yucatán. "Millonario pago diario para sostener el Transporte Va y Ven." 4 May 2026. https://www.yucatan.com.mx/merida/2026/05/04/transporte-publico-en-yucatan-mas-cobertura-pero-el-subsidio-crecio-120-en-2025.html
66. PorEsto. "Nuevas reglas para el Va y Ven: entra en vigor el Decreto que redefine el modelo financiero…" 28 May 2026. https://www.poresto.com/yucatan/2026/5/28/nuevas-reglas-para-el-va-y-ven-entra-en-vigor-el-decreto-que-redefine-el-modelo-financiero-y-reorganiza-la-aty.html
67. Diario de Yucatán. "Avanza el proyecto del Va y Ven en Progreso." 19 March 2024. https://www.yucatan.com.mx/yucatan/2024/03/19/avanza-el-proyecto-del-va-y-ven-en-progreso.html
68. Metrobús CDMX. Transparencia, Art. 121 fracción XXIX (concession payment clauses). Site unreachable at access; figures from indexed text. http://data.metrobus.cdmx.gob.mx/transparencia/art121_XXIX_a.html
69. FTA. *2023 National Transit Summaries and Trends.* October 2024. https://www.transit.dot.gov/sites/fta.dot.gov/files/2024-10/2023%20National%20Transit%20Summaries%20and%20Trends_1.1.pdf
70. SHCP. "Lineamientos para la elaboración y presentación de los análisis costo y beneficio de los programas y proyectos de inversión." DOF, 30 December 2013, numeral 31. http://www.shcp.gob.mx/LASHCP/MarcoJuridico/ProgramasYProyectosDeInversion/Lineamientos/costo_beneficio.pdf
71. DOF. Oficio 349-B-214 (22 June 2016), which cites oficio circular 400.1.410.14.009 setting the TSD at 10%. https://www.dof.gob.mx/nota_detalle.php?codigo=5442150&fecha=22%2F06%2F2016
72. ASF. Informe individual de auditoría 2020-0024 (Cuenta Pública 2020), Secretaría de Hacienda y Crédito Público. https://www.asf.gob.mx/Trans/Informes/IR2020c/Documentos/Auditorias/2020_0024_a.pdf
73. SHCP / Unidad de Inversiones. "Resumen de resultados y recomendaciones de la nueva estimación de la TSD en México." 2022. https://www.gob.mx/cms/uploads/attachment/file/978695/Presentacion_Resultados_Estimacion_TSD_en_M_xico_2022.pdf
74. IMT. Cruz, Hernández & Arroyo. "Estimación del valor del tiempo de los ocupantes de los vehículos que circulan por la red carretera de México, 2024." *Notas* 207, Jan–Feb 2024. https://imt.mx/resumen-boletines.html?IdArticulo=598&IdBoletin=208
75. Gobierno de Chihuahua. Análisis costo-beneficio simplificado (rehabilitación Blvd. Lázaro Cárdenas). January 2024. https://ihacienda.chihuahua.gob.mx/tfiscal/indtfisc/acbrehabclcardenas24.pdf
76. CEPEP / BANOBRAS. "Valor social del tiempo a nivel nacional en México para 2020." p. 1, Cuadro 1. https://www.gob.mx/cms/uploads/attachment/file/978682/05_VST2020.pdf
77. Flyvbjerg, B. "From Nobel Prize to Project Management: Getting Risks Right." *Project Management Journal* 2006 (PMI library); reproduces the DfT 2004 uplift table. https://www.pmi.org/learning/library/nobel-project-management-reference-class-forecasting-8068
78. Flyvbjerg, B. "From Nobel Prize to Project Management: Getting Risks Right." arXiv:1302.3642. https://arxiv.org/pdf/1302.3642
79. Flyvbjerg, B. "Policy and Planning for Large Infrastructure Projects." World Bank Policy Research WP 3781, 2005. https://ppp.worldbank.org/sites/default/files/2022-05/wps3781.pdf
80. De Reyck, B. et al. "Optimism Bias Study: Recommended Adjustments to Optimism Bias Uplifts." UK DfT, 2017. Table 1 (Mott MacDonald 2002). https://assets.publishing.service.gov.uk/media/5a74fbb140f0b6360e4726c2/dft-optimism-bias-study.pdf
81. Indian Roads Congress. IRC:124-2017 *BRT Design Guidelines for Indian Cities*. https://law.resource.org/pub/in/bis/irc/irc.gov.in.124.2017.pdf
82. World Bank. Working paper 81576 (transport; bus corridor capacity discussion). https://documents1.worldbank.org/curated/en/788571468153287060/pdf/815760WP0Trans00Box379836B00PUBLIC0.pdf
83. ITDP Africa. "Enhancing the viability of bus rapid transit in Nairobi." https://africa.itdp.org/enhancing-the-viability-of-bus-rapid-transit-in-nairobi/
84. ITDP. *Bus Rapid Transit Planning Guide*, 2007 edition (capacity chapter). https://www.cityenergy.org.za/uploads/resource_218.pdf
85. ITDP. *BRT Planning Guide*, §25.3 "Station Capacity". https://brtguide.itdp.org/branch/master/guide/brt-stations/station-capacity
86. FTA. "Applicability of Bogotá's TransMilenio BRT System to the United States." 2006. https://rosap.ntl.bts.gov/view/dot/17854/dot_17854_DS1.pdf
87. Wikipedia. "Bus rapid transit" (LRT capacity comparison). Secondary source. https://en.wikipedia.org/wiki/Bus_rapid_transit
88. T&T. "NL integrará 1,600 nuevas unidades al servicio de transporte público en 2025." 2025. https://www.tyt.com.mx/nota/nl-integrara-1600-nuevas-unidades-al-servicio-de-transporte-publico-en-2025
89. IMPLAN Tijuana. *PIMUS Tijuana 2019–2040*. 30 August 2019. https://implan.tijuana.gob.mx/implan/planes-y-programas/pdf/PIMUSTJ_VT_30-08-2019.pdf
90. IPN ESE. Thesis on Metrobús Línea 1 Indios Verdes–El Caminero. https://tesis.ipn.mx/bitstream/handle/123456789/23718/Metrobus_Linea_1_Indios_Vedes-Caminero_FINAL__.pdf?sequence=1&isAllowed=y
91. Telediario. "Metrobús de CdMx cumple 17 años." 2022. https://www.telediario.mx/comunidad/metrobus-cdmx-cumple-17-anos-amlo-sheinbaum-inauguraron
92. SEMARNAT. "Aviso Factor de Emisión del Sistema Eléctrico Nacional 2024." 28 February 2025. https://www.gob.mx/cms/uploads/attachment/file/981194/aviso_fesen_2024.pdf
