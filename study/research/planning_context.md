# Tijuana–Rosarito–Tecate: planning, jurisdictional, and sociocultural context dossier

Prepared: December 11, 2026. All sources accessed December 2026. Language: US English.
Bracketed numbers [n] refer to the numbered bibliography at the end.

**Confidence labels.**
- **verified**: read directly in a primary or official document, or confirmed by two independent sources. For numeric data, I read the number in the document or dataset myself.
- **single source**: from one source only (often a news report or a search-engine summary of a source I could not open), and not cross-checked.
- **anecdotal**: press quotes, estimates by interested parties, or figures with unclear methods.

The companion machine-readable file is `planning_facts.json`, in the same folder. Some primary PDFs were downloaded and text-extracted to check the numbers: PIMUS Tijuana 2019, the Programa Sectorial de Movilidad BC 2022–2027, the Programa Metropolitano de Tijuana 2024, the PDUCPT 2025–2040 diagnostic, the SCT BRT memoria documental, the SITT evaluations, the Inmujer BC mobility diagnostic, the IMPLAN industrial-parks bulletin, the PTO Tijuana, and the Ley General de Movilidad text.

---

## 0. Key takeaways for the study

1. **The only Tijuana origin–destination (OD) survey with published mode shares is the 2017 "Encuesta Origen Destino" of the metropolitan PIMUS.** Its microdata and sample size were not found online. PIMUS Tijuana 2019 reports these 2017 shares: car 48.33%, public transport 24.26%, walking 23.93%, and 3.48% for bicycle, motorcycle, and staff transport combined [1] (verified in the document). A second table in the same plan breaks public transport down as bus 9.96%, microbus 2.15%, and route taxi 12.23%, against private vehicle 48.25% [1].
2. **The 2020 Census commute shares for Tijuana are higher for transit.** For employed people aged 12 and over: car 58.11%, public transport 30.95%, walking 15.50%, bicycle 0.59%. The question was multi-response, so the shares sum to more than 100% [2][3] (verified).
3. **The supply side is fragmented and mostly unmapped in open data.**
   - IMOS (2025) counts 177 concessioned mass-transit routes run by 14 companies and associations, about 5,463 km of route length, plus about 161 route-taxi routes covering about 6,211 km [4] (verified).
   - OSM holds only 3 Tijuana route relations (the SITT T101, T102, and A405 lines). All other OSM relations in the bounding box are on the US side (Goal B).
4. **The SITT BRT is a cautionary case.** It opened in November 2016. The daily-ridership target was 28,000, with up to 50,000 cited elsewhere. Actual ridership was about 6,700 per day before COVID, about 500 per day by late 2023, and about 250 per day in April 2024, with 2 buses running [4][17][18][19].
   - As of November 2026, the transfer of SITT to the state agency IMOS was still blocked by about 1.6–2 billion MXN in litigation [20][21].
5. **Concession authority is now state-level.** Since the Ley de Movilidad Sustentable y Transporte (27 March 2020), IMOS regulates and grants concessions for public, staff, and tourist transport across Baja California. The municipality retains only SITT, and that transfer is still pending [4][6][7].

---

## 1. Official plans and legal framework

### 1.1 Urban development plans (IMPLAN Tijuana)

| Instrument | Status | Notes | Confidence |
|---|---|---|---|
| PDUCPT 2010–2030 (Programa de Desarrollo Urbano del Centro de Población Tijuana) | Superseded in 2026 | Diagnostic dated May 2010. PDF on IMPLAN's site [8]. Base for the land-use web maps on ArcGIS Online (Section 6). | verified |
| PDUCPT 2025–2040 | Approved by the Cabildo around June 2026; approved by the state urban development commission (COCODEUR) around July 2026. A later Cabildo vote was reported on Oct 23, 2026. | Diagnostic and forecast published on IMPLAN's site [4][9]. I found no evidence yet of publication in the Periódico Oficial. | verified (documents); single source (approval dates) |
| PMDUT 2025–2040 (municipal urban development program) | Published in the POE (state gazette) on 5 June 2026, Tomo CXXXIII | Separate from the PDUCPT [9]. | single source |

PDUCPT 2025–2040 diagnostic facts relevant to transit [4] (all verified in the document):
- **Route network:** 177 mass-transit routes (bus, microbus/minibus, calafia) run by 14 companies; about 5,462.93 km. About 161 route-taxi routes (sedan and panel vans, up to 12 passengers); about 6,210.57 km. Source cited: IMOS 2025.
- **Coverage with a 200 m buffer:** IMPLAN chose 200 m rather than 500 m explicitly because of steep slopes and poor pedestrian infrastructure. Population covered: route taxis 71.40%, microbuses 69.45%, buses 48.55%.
- **Overlap:** Microbuses and taxis run on the same arterials as buses instead of acting as feeders.
- **Institutional history:**
  - Dirección de Vialidad y Transporte Municipal.
  - SITT created as a decentralized body: declared 13 Nov 2013; operating since 2016.
  - SEMOV (municipal sustainable urban mobility secretariat) created in 2017.
  - PIMUS municipal published in the POE on 13 Sep 2019.
  - Decree creating IMOS, March 2020.
  - Ley de Movilidad Sustentable y Transporte published 27 March 2020.
- **Topography and housing:** see Sections 4 and 5.

### 1.2 Metropolitan plans

- **Programa Metropolitano de Tijuana (state, via COPLADE):** public-consultation version dated January 2024 [10]; final version also posted [11]. Contents (verified in the consultation version):
  - Census commute shares for the three municipalities (taken from the state sectoral program).
  - A "Metropolitan Survey" (participatory, about 120-response target): 70% of respondents mainly use a private car to leave their municipality. Women use public transport more than men for these trips.
  - Landslide susceptibility tables.
  - Border-crossing context, including an ENOE estimate of 53,936 Tijuana residents working in the US (60,072 for the whole metro area, 5.19% of the labor force).
  - Industrial nodes: Ciudad Industrial, Parque Industrial Pacífico, El Florido, and the Toyota zone in Tijuana; the Sharp area in Rosarito; San José and Paso del Águila in Tecate.
- **PEM 2034 (Plan Estratégico Metropolitano Tijuana–Tecate–Playas de Rosarito):** produced by the CDT / economic development councils; updated around 2016 to include Ensenada [12][13]. (verified that the documents exist)
- **Plan Estratégico Metropolitano 2026–2040:** collaboration agreement signed by the three mayors on 14 August 2026, with IMPLAN Tijuana leading. As of 30 Nov 2026 the draft held about 98 projects, still under review [14][15]. (single source, press)

### 1.3 Mobility plans

- **PIMUS of the Municipality of Tijuana 2019–2040** (IMPLAN; POE 13 Sep 2019) [1]. 42 projects. Key diagnostic numbers (verified in the PDF):
  - EOD 2017 mode shares as in Section 0.
  - Transit fleet: about 11,008 units, made up of 3,559 minibuses and buses plus 7,449 route taxis.
  - "60,940 viajes" per day moving about 1,128,000 people, with trips of about 25 km and 50 min. This is ambiguous: it probably means vehicle runs, not person-trips.
  - Mass transit: 14 companies, 108 concessioned routes, "394 km". This is the 2019 count; compare 177 routes in 2025.
  - Coverage: of 853 colonias, 625 have transit coverage, 186 partial, 42 none.
  - Peripheral commutes average about 2 hours one way, longer at peaks.
  - People with a car earn 8,793.85 MXN/month on average vs 3,664.93 MXN for people without one (EOD 2017).
  - Daily traffic: Rosas Magallón / Blvd. La Gloria carries 33,439 vehicles/day southbound and 50,449 northbound.
  - Twelve analysis corridors defined from the metropolitan PIMUS OD survey (listed in [1] §3.5.1.3), for example Vía Rápida, Blvd. Insurgentes, Corredor 2000, Blvd. Industrial, Lázaro Cárdenas, and Bellas Artes–Héctor Terán.
- **PIMUS ZM Tijuana–Tecate–Rosarito (metropolitan):** designed by the CDT, funded by FIDEM, work started in 2008. The 2017 OD survey (household and roadside) belongs to this plan [16][1]. I could not obtain the household survey's sample size, total daily trips, or peak-hour profile online. IMPLAN Rosarito published roadside OD results [16]. The site pimuszmtijuana.com did not resolve when tested. A CDT 2021 statement said the plan had been "forgotten" [16b]. (single source for status)
- **Programa Sectorial de Movilidad y Transporte Sustentable BC (PSMTS) 2022–2027** (IMOS) [2]: published in the POE on 21 Jul 2023 (Tomo CXXX No. 43, Sec. III) [2b]. Verified facts:
  - Census commute shares by municipality (Table 05).
  - Mass-transit route length in Tijuana: 5,394.96 km, which is 52.22% of the state's 10,240 km.
  - Route-taxi network: Tijuana 5,358 km, which is 95% of the state's 5,639 km.
  - Staff transport ("transporte de personal"): 3,283 vehicles statewide, typically 44-seat buses.
  - Taxi stands: 274 statewide (54% in Tijuana).
  - 2027 indicators include:
    - share of territory within 500 m of mass transit;
    - share of women who feel safe on transit;
    - share of low-emission vehicles;
    - share of the fleet within age limits;
    - share of trips to school or work made by transit [2b].

### 1.4 State development plan

- **Plan Estatal de Desarrollo BC 2022–2027:** policy line L.P.6.5.1 "Sistema Integral de Movilidad de Baja California", with three parts: Baja California Conectada, Movilidad para Todas y Todos, and Movilidad Sustentable [22]. (single source; I relied on a search summary of the 4th Government Report annex) The Transporte Violeta (free for women and their young children) is a flagship program and has been extended to Ensenada [22][23].

### 1.5 Federal framework

- **Ley General de Movilidad y Seguridad Vial (LGMSV), DOF 17 May 2022** [24] (verified in the DOF text):
  - **Art. 67, states:** integrate into the National System; manage urban and interurban mobility; develop programs that prioritize public transport and non-motorized modes; regulate mobility-impact studies with a gender perspective; set public-transport fares based on studies; renew the transit fleet; keep mobility and road-safety databases in the SITU (Sistema de Información Territorial y Urbano); support vulnerable groups and universal design.
  - **Art. 68, municipalities:** formulate, approve, and execute municipal mobility and road-safety programs aligned with the National Strategy and state programs; take part in metropolitan coordination agreements; design and adapt streets; control traffic devices.
  - **Transitional 2nd:** state legislatures had to harmonize their laws within 180 days.
  - **Transitional 5th:** states and municipalities had to build registries, indicators, and databases within 365 days.
- **Estrategia Nacional de Movilidad y Seguridad Vial (ENAMOV) 2023–2042:** DOF 10 Oct 2023; clarifying note DOF 28 Dec 2023. Five axes. Goal of at least a 50% reduction in road deaths by 2030 [25]. (verified via DOF and press)

### 1.6 State law and concession authority

- **Ley de Movilidad Sustentable y Transporte del Estado de BC** (published 27 Mar 2020; consolidated text to 2025) [6][4].
  - Public transport is a responsibility of the State Executive, delivered through IMOS or by concession, permit, or authorization (Arts. 130–135) [6][7].
  - Concessions for mass, staff, and tourist transport are processed by IMOS (procedure BC-IMOS-037; 110 UMA per unit for 1–15 years, 220 UMA for 16–30 years) [7]. (verified, RETYS portal)
  - The transitional decree required municipal concessions to be registered with IMOS. It also appears to impose a temporary moratorium on new concessions; I saw only a fragmentary excerpt, so check it before relying on it [5]. (single source)
  - Fares: IMOS has not authorized a general fare increase as of Nov 2026.
    - The official fare on many routes is 16 MXN.
    - Presa–Centro charges 16 MXN with digital payment and 20 MXN in cash.
    - Blvd. Insurgentes went from 14 to 16 MXN.
    - SITT charges 14 MXN.
    - Nearly 200 drivers were fined in 2 months for unauthorized charges of 18–22 MXN [26][4]. (single source / press)

---

## 2. The binational dimension

### 2.1 Border-crossing volumes (BTS, northbound inbound only)

I pulled these from the BTS Socrata API (dataset keg4-3bc2) and saved them to `data/raw/bts_border_crossings_annual_2019_2026.json` [27]. (verified, primary data) Daily averages are annual totals divided by days. 2026 covers January–October (304 days).

| Port | Measure | 2019 | 2024 | 2025 | 2025 per day | Jan–Oct 2026 per day |
|---|---|---|---|---|---|---|
| San Ysidro | Pedestrians | 10,799,398 | 7,315,151 | 7,968,038 | ~21,830 | ~20,280 |
| San Ysidro | Personal-vehicle passengers | 25,845,348 | 24,088,861 | 24,764,869 | ~67,850 | ~69,470 |
| San Ysidro | Personal vehicles | 14,979,363 | 14,829,472 | 15,274,409 | ~41,850 | ~43,330 |
| San Ysidro | Bus passengers | 86,180 | 400,574 | 282,809 | ~775 | ~611 |
| Otay Mesa | Pedestrians | 3,567,271 | 3,063,639 | 3,580,651 | ~9,810 | ~9,100 |
| Otay Mesa | Personal-vehicle passengers | 11,372,048 | 10,739,644 | 10,011,280 | ~27,430 | ~23,560 |
| Otay Mesa | Trucks | 948,630 | 1,059,759 | 990,111 | ~2,710 | ~2,735 |
| Tecate | Pedestrians | 927,472 | 958,565 | 1,131,504 | ~3,100 | ~3,280 |
| Tecate | Personal-vehicle passengers | 1,944,890 | 2,026,096 | 1,823,412 | ~5,000 | ~3,810 |

Caveat: a BTS press release quoted 6,766,420 San Ysidro pedestrians for 2024 [28]. The API value I pulled is 7,315,151, which suggests data revisions. Use the API value and cite the pull date.

### 2.2 Cross-border workers

Estimates vary widely:
- Census-based (Orraca Romano 2023): 34,520 Tijuana residents worked in the US in 2020 (3.81% of employed residents) [29]. (single source, peer-reviewed)
- ENOE: 53,936 [10]. (verified in the document)
- Press figure: 70,000 per day; INEGI's 49,729 is cited in the same report [30]. (anecdotal)
- SANDAG 2023 onboard transit survey: 11% of San Diego transit riders live in Mexico [31]. (single source)

### 2.3 Otay Mesa East / Otay II

- **Mexican side:** construction began 22 Aug 2022 with 20 lanes (10 cars, 10 trucks) [10]. A first phase opened 19 Oct 2026: empty trucks use the Otay II access bridges to reach the Otay I customs facility instead of Blvd. Bellas Artes (an expected 1,000–1,500 trucks/day). Loaded trucks were to follow from about 30 Oct 2026 [32]. (single source, press)
- **US side (SR-11 / Caltrans + SANDAG):** the target was late 2027 (SANDAG, April 2025, with a $150M INFRA grant). Current reporting says 2028–2030. The port is toll-funded, with tolls of about $4–30 [33][34]. (single source each)

### 2.4 Binational transit links

- **Blue Line Trolley extension into Tijuana / "BTX":** concept studied under SANDAG's 2021 Regional Plan. It would extend the line about 1 mile, with elevated multimodal stations on both sides and pre-clearance, and connect with the Tijuana–Tecate train [35][36]. Status: concept or study, not funded. (single source)
- **California–Baja California Border Master Plan (2021):** Caltrans with Baja California's SIDURT; coordinates land-port projects [35]. (verified that it exists)
- **Tren Interurbano Tijuana–Tecate:** stage 1 of 27.41 km, 2 terminals, 7 stations, about 45 min (2020 plan); 30-year PPP with Citcocomex, 3.5 billion MXN private investment. A BNamericas profile (updated Mar 2026) still lists it, with ≥30,000 passengers/day expected. I found no evidence of construction [37]. (single source; status uncertain)
- **MTS bus routes at San Ysidro and Otay** (905 to Otay Mesa POE, 227, 910, the Blue Line) appear in OSM (Goal B). SITT once proposed a binational connection; it did not happen [18].

---

## 3. Industrial geography and staff transport

**Parks and corridors.**
- IMPLAN (2014 bulletin) counted 42 industrial parks in Tijuana covering 1,695.67 ha, with 363 firms [38]. (verified)
- The largest is Pacífico (ATISA), at 600 ha on Libramiento Oriente / Corredor 2000. Others include:
  - El Florido I–II (Blvd. Insurgentes / old Tecate road), 106 ha
  - El Águila (Blvd. Insurgentes), 120 ha
  - El Rosario (Carretera libre a Rosarito km 4), 180 ha
  - California VIDABAC (Mesa de Otay), 102 ha
  - Grupo Afal (Bellas Artes / Chilpancingo, Otay), 85 ha
  - Valle Bonito (Corredor 2000 km 16+300), 26 ha
  - Frontera (next to the Otay port of entry), 40 ha
  - La Mesa Nordika, 22.6 ha [38]
- Tijuana EDC describes Pacífico as about 1,200 acres with more than 90 tenants (Stryker, Boeing, Pepsi, WS Audiology) [39]. (single source)
- The Programa Metropolitano names the main industrial nodes as Ciudad Industrial (Otay), Pacífico, El Florido, and the Toyota zone (El Gandul, on the Tecate highway) [10]. (verified)

**Employment.**
- 2011, by sector: about 152,000 manufacturing jobs, including electronics 56,313, medical 25,803, metalworking 23,000, automotive 18,026, plastics 16,380, aerospace 12,000 [38]. (verified in the IMPLAN bulletin, which cites the state economic development secretariat)
- IMMEX (INEGI) jobs in Tijuana:
  - 230,223 in Oct 2025;
  - 220,083 in Jun 2026 (second nationally after Ciudad Juárez);
  - Tijuana and Rosarito together: 221,629 in Sep 2026, down from 269,575 in Sep 2022;
  - Tijuana holds 65.58% of Baja California's IMMEX employment [40]. (single source each; consistent across outlets)
- By park, historical (1998 Economic Census): Ciudad Industrial Nueva Tijuana 28,035; Pacífico 6,431; Internacional 6,236; Bajamar El Águila 6,115; La Mesa 5,013; El Lago 4,861; Garita de Otay 4,012 [41]. (single source; old)
- By park, current: DENUE gives only size bands. I found no reliable current headcounts by park. MarketDataMéxico estimates about 9,000 workers in Industrial Pacífico III [39b]. (anecdotal)

**Staff transport (transporte de personal).**
- 3,283 units statewide (PSMTS) [2]. (verified)
- Tijuana around 2019: 2,411 active units under 23 concessions, carrying up to about 90,000 workers/day (estimate by Arhitac, the HR association) [42]. (anecdotal)
- About 90% of units were over 20 years old in 2017 (Zeta) [42]. (anecdotal)
- The PTO Tijuana notes that staff transport is a major mode around the Otay and industrial parks but is closed to other trip purposes [43]. (verified)
- Implication: industrial-park work trips are partly served outside public transit, so public-transit demand models that ignore staff buses will overstate the transit gap for shift workers and understate it for non-shift trips.

---

## 4. Housing geography (peripheral and INFONAVIT developments)

Coordinates are OSM/Nominatim centroids of named places, queried December 2026. They are approximate (single source).

| Development | Location / coordinates | Size | Vacancy / transport issues | Confidence |
|---|---|---|---|---|
| Natura (Ruba / Grupo MUSA) | South Tijuana, Km 25 Corredor 2000; 32.3826, −116.9348 | >1,500 ha; ">140,000 residents" (AMPI, Oct 2026); projected ~250,000 in 7–10 years | Listed by APIT among the areas with most abandoned or invaded homes; gated streets of about 60 homes; an industrial park (Natura) with up to 30 MW | size/pop single source [44][45]; abandonment anecdotal [46] |
| Valle San Pedro (Urbi DUIS) | Valle de las Palmas area; UABC campus 32.4297, −116.6751 | DUIS 5,843 ha; phase 1 1,942 ha with 50,225 homes planned (FONADIN). Urbi's 2004 pitch: 246,000 homes | Described as a "ghost town" (UNAM study); >2,000 unfinished shells (Canadevi) | single source [47][48] |
| Ciudad Valle de las Palmas (GEO) | Km 29 Tijuana–Tecate free highway; 32.4048, −116.7345 | ~8,000 ha acquired (per one paper) | >30 km from downtown; one Altisa route, ~1 h; ~200 of 2,000 units abandoned (GEO employee; press attribution uncertain); a gated street with 79 homes and 7 occupied; water shortages | anecdotal [48][49] |
| Villa(s) del Campo | East, off the free Tijuana–Tecate road; 32.5082, −116.7365 | 35–45 m² homes (since 2003) | Census 2010: 45.34% of the 13,801 vacant homes in the PTO priority polygons, so ~6,260 vacant; unpaved single access road for about 10 years; routes Centro–Villa del Campo, La Curva–Villa del Campo, Tecate–Villa del Campo | verified (PTO) [43]; access single source [50] |
| Urbi Villa del Prado | South-central, near Blvd. Barcelona / Del Prado; ≈32.427, −116.966 | — | 12.38% of the PTO polygons' vacant homes (2010); landslide monitoring site (Section 5) | verified [43] |
| Santa Fe | Southwest, San Antonio de los Buenos; 32.4477, −117.0415 | PDUCPT sector 7: 20,091 occupied and 1,942 vacant (2020) | Dense social-interest housing; Tijuana–Rosarito conurbation; flagged as landslide-vulnerable | verified [4][10] |
| Terrazas del Valle | East, La Presa Este; 32.4886, −116.8264 | 20,421 residents (2010) | Sector 19.2 has the most slopes >35% | population single source (Wikipedia); slope verified [4] |
| El Refugio | East, near El Florido / Maclovio Rojas; 32.4591, −116.8314 | — | No specific data found | coordinates only |
| Hacienda Las Delicias | Cerro Colorado delegation; avenue at 32.4846, −116.9049 | — | Foreclosure listings; no transport data found | coordinates only |
| Hacienda Los Venados | South; 32.4118, −116.9221 | — | Blvd. Cueros de Venado left unfinished, an example of fragmented roads [43] | verified |

City-wide vacancy:
- Inside the Tijuana Centro de Población, vacant dwellings fell from 110,998 (2010) to 45,070 (2020). In 2020 there were 574,853 occupied dwellings and 14,012 dwellings in temporary use [4]. (verified)
- The PDUCP also cites 43,011 vacant and 36,072 overcrowded dwellings [10]. (verified)
- Older estimates for comparison: OECD (2015) put vacant homes at about 124,000; APIT estimated more than 30,000 abandoned in 2024 [46]. (anecdotal)

---

## 5. Topography and hazards, and how they shape routes

- **Relief (PDUCPT 2025–2040) [4]** (verified):
  - Maximum relief in the Centro de Población is 1,100 m above sea level; Cerro Colorado reaches 540 m.
  - Slope classes: 0–2% covers 8.61% (floodplains of the Tijuana River, Alamar and El Carrizo creeks); 2–5% only 11.18%; 5–15% 21.81%; 15–25% 15.36%; 25–35% 13.53%; >35% 29.50% (not urbanizable).
  - Only 61.88% of the area is urbanizable by slope.
  - The steepest areas are subsectors 28.2 (Santa Anita), 19.2 (Terrazas del Valle), 25.2 (San Andrés), and 33.4 (Santo Domingo).
- **Landslides:**
  - The Atlas Municipal de Riesgos 2024 (approved by the Cabildo on 28 Jan 2025) maps 49 landslide zones, up from 23 in 2014. In those zones, 1,788 homes carry warning stickers (1,137 red, 651 yellow), 1,439 of them in five historic zones: Camino Verde, Lomas del Rubí, Vista Alamar, Sánchez Taboada, and Lomas Doctores [51]. (single source, press reports of the Atlas; the PDF exists at [51a], 58 MB)
  - The Programa Metropolitano counts 36 landslides in Tijuana in 2020–2023. 75% occurred in residential areas. Susceptibility is high or very high on about 347 ha in Tijuana and about 1,846 ha in Rosarito [10]. (verified)
- **Effect on routes** (verified):
  - The PTO Tijuana states that the rugged topography breaks road continuity and leaves inner streets without transit. Stops are undefined and waits depend on the driver. In polygons such as Cerro Colorado, Rancho Las Flores, El Laurel, and Xicoténcatl Leyva, transit reaches only the edge [43].
  - The SCT memoria describes canyon and hillside neighborhoods as exposed to slides, with elevations from 0 to 552 m [17].
  - The Vía Rápida and the Tijuana River channel act as barriers to reaching SITT stations [4].
  - IMPLAN uses a 200 m walk buffer because of slopes [4].

---

## 6. Route catalogs and open GIS: tested endpoints

Each URL was tested with curl or WebFetch in December 2026.

| Resource | URL | Test result | Usefulness |
|---|---|---|---|
| IMPLAN map list (includes "Cobertura y Rutas de Transporte Público Zona Metropolitana", "Cobertura y Ruta de Taxis Tijuana–Rosarito", "Estaciones Maestras TDPA", "Líneas de Deseo") | https://implan.tijuana.gob.mx/mapasconsulta.aspx | 200. The maps load in an iframe from `http://fcarquitectosurb.ddns.net:8080/geoexplorer/viewer/#maps/18` (transit) and `#maps/17` (taxis). | **The GeoExplorer/GeoServer host did not respond** (connection failed on ports 8080/geoexplorer and geoserver/ows). Dead. |
| IMPLAN ArcGIS Online (owner `implantijuana`, 41 items) | https://www.arcgis.com/sharing/rest/search?q=owner:implantijuana&f=json | 200 | Land-use webmaps from PDUCPT 2010 (embedded feature collections), colonias, Corredor 2000 shapefile. **No transit layers.** |
| IMPLAN "Gemelo Digital" / carta urbana | https://implan.tijuana.gob.mx/servicios/cartografia/gemelo-digital.aspx | 200 | Embeds the 12 ArcGIS webmaps of land use by delegation. No transit. |
| IMPLAN SIMIG viewer | https://implantijuana.gob.mx/mapa-sencillo.php | 200, but returned the IMPLAN home page HTML, not a map | A search summary says it holds PIMUS layers (trunk / pre-trunk routes, OD points); I could not confirm. |
| SITT routes page | https://sitt.tijuana.gob.mx/rutas.aspx | 200 | Route map is a static image (`img/rutas_08-2025.jpg`). No GIS. |
| SITT map in PSMTS | [2] Imagen 26 | PDF | Static map only. |
| IMOS Transporte Violeta route sheet | https://www.bajacalifornia.gob.mx/Documentos/imos/Ruta%20Transporte%20Violeta.pdf | 200 (1.1 MB PDF) | Destinations, buses, frequency, hours. |
| Atlas Municipal de Riesgos 2024 | https://implan.tijuana.gob.mx/pdf/atlas/ATLASV2024.pdf | 200 (58 MB PDF) | Landslide polygons, in a PDF only. |
| Tijuana en Ruta (third-party app; claims to cover bus, calafia, route-taxi, and SITT routes in Tijuana, Tecate, Ensenada, and Mexicali) | https://tijuanaenruta.com/en | 200 | Consumer app; no open-data download found. Its portfolio page claims "+21 routes, +75 stops". |
| Wikiroutes Tijuana catalog | https://wikiroutes.info/en/tijuana/catalog | 200 | Crowd-sourced route list with lines; license unclear. |
| Hub de Datos de Transporte Público (Codeando México GTFS catalog) | https://hdtp.codeandomexico.org/datos | 200 | **No Tijuana feed.** The only Baja California Sur feed is Cabo San Lucas. |
| Scribd "Rutas Tijuana" (40 routes, ATT / ALTISA / CALFIA) | https://es.scribd.com/document/613540132/Rutas-Tijuana | Not tested (login wall) | Unofficial. |

Conclusion: **no official machine-readable route network (GTFS, shapefile, or REST) for Tijuana is publicly reachable.** The authoritative inventory is with IMOS (177 + 161 routes) and IMPLAN (PDUCPT 2025 coverage analysis); it would need a formal data request (for example, through Plataforma Nacional de Transparencia).

---

## 7. Lessons from SITT (2016–2026), Mexicali, and Ensenada

**SITT Tijuana timeline.**
- Federal commitment CG-123 (SCT 2012–2017).
- Funding: FONADIN 509 million MXN plus Banobras 262 million MXN, plus local funds [17][52].
- As designed: 25 km, 2 terminals, 43 stations [17].
- As built (PDUCPT 2025): 19.6 km trunk circuit with 2 terminals and 48 closed stations; launched with 30 trunk and 80 feeder buses, with 60 and 120 planned; 80-passenger 12 m buses; 14 MXN fare with a transfer ticket [4].
- Ridership (verified [53][54], [4], [18] respectively):

| Point in time | Daily riders | Buses |
|---|---|---|
| Target | 28,000 (T101/T102) | 30 |
| Feb 2020 (pre-COVID) | 6,700 | 11 |
| End of 2023 | ~500 | 2 of 30 working |
| April 2024 | ~250, about 7% of the 50,000 design figure | 2 |

**Causes cited.**
- The trunk route missed the highest-flow commuting points.
- There was no early integration with feeder routes, and outside SITT's own feeders no route connects to the trunk.
- Pandemic timing.
- Stations are poorly reachable (Vía Rápida and river-channel barriers, missing sidewalks).
- Security concerns: about 1,730 removals of homeless people from stations were recorded.
- Litigation with operators [4][18].

Sources: Colef researcher J.A. Pichardo, cited in [18]; [4].

**Governance after 2020.**
- The 2020 law ordered SITT transferred to IMOS. The transfer is still pending in Nov 2026, blocked by lawsuits of about 1.6–2 billion MXN.
- The Cabildo authorized settlement talks in September–October 2026. The state plans to restructure the system, fold existing routes onto the infrastructure, and pick a new operator [19][20][21]. (single source, press; consistent across outlets)

**Mexicali Línea Express‑1.**
- 22.2 km with exclusive or preferential lanes and 52 stops.
- Demand forecast 66,278 passengers/day.
- Financing approved Dec 2010; operations began June 2019 after about 4.5 years stalled.
- Headways are 27 min on weekdays and 45 min on weekends [2][55].
- Lesson: long stalls and low frequency undermine BRT value. (verified for the headways; others single source)

**Ensenada.**
- 75% of routes overlap (IMIP, cited in a 2026 SciELO article).
- Microbuses are undersized.
- Stakeholders say IMOS is too centralized.
- In Aug 2026, IMOS judged an announced electric-bus trunk project not viable [56]. (single source)

**Transferable lessons for Tijuana.**
- Restructure routes jointly with the concessionaires, so that trunk routes do not compete with parallel routes.
- Make fare integration real.
- Put stations where the actual OD flows are; the El Florido–Centro, Otay, and Insurgentes axes are the key ones.
- Secure an operating budget and contracts before opening.
- Account for steep-terrain access, which justifies 200 m catchments.

---

## 8. Gender and safety

- **IMMUJER (2018), cited in PIMUS 2019:** 6 in 10 women in Tijuana feel unsafe and fear sexual abuse on public transport [1]. (verified that PIMUS cites this)
- **Inmujer BC / PROABIM diagnostic on the mobility of girls and women** (Ensamble Urbano) [57] (verified in the document):
  - Public transport is an unsafe space for 63.4% of women in Tijuana and 58% in Mexicali.
  - 74.2% of women in Baja California feel unsafe in public space.
  - Tijuana recorded 15.7% sexual-violence cases in public places.
  - Women's school trips in Tijuana: walking 41% and private vehicle 35.1% (Census 2020).
  - Women in Tijuana have the longest travel times of the three cities studied and often chain modes (taxi to transit).
- **ENSU Q4 2025 (via CEMDI / CDT):** 49.26% of Tijuana residents feel unsafe on public transport; 32.91% feel safe in the city overall [58]. (single source)
- **2018 urban-safety data cited in PIMUS:** 70.1% feel unsafe on public transport, and 50.4% decided not to use public transport because of insecurity [1]. (verified that PIMUS cites this)
- **UN Women's Safe Cities program in Mexico** covered Mexico City, Guadalajara, Monterrey, Puebla, and Torreón, **not Tijuana**. I found no UN Women or ITDP study specific to Tijuana [59].
- **Policy responses:**
  - Transporte Violeta, free for women and their young children (IMOS).
  - A PSMTS indicator on the share of women who feel safe on transit [2][23].
  - The Metropolitan Survey found women rely on transit more than men for inter-municipal trips [10].

---

## 9. Goal B: OpenStreetMap transit audit (Overpass API, pulled 2026-12-12 00:32 UTC base)

Files:
- `data/raw/osm_transit_tijuana.json`: route and route_master relations with `out body; >; out skel qt;`; 4.55 MB; 40 relations, 7,157 ways, 29,917 nodes.
- `data/raw/osm_stops_tijuana.json`: platforms, stop positions, stations, bus stops, bus stations, `out center tags`; 632 elements.

Bounding box: S 32.28, W −117.13, N 32.62, E −116.55. Note that the box includes San Ysidro, Chula Vista, Otay Mesa, and Imperial Beach on the US side.

**Route relations by type:**
- bus: 38
- light_rail: 2
- share_taxi, minibus, trolleybus, train, tram, coach: 0
- **route_master: 0**

**By network:**
- MTS: 30 (operator "Metropolitan Transit System" 29, plus "mts" 1)
- Flixbus: 4 (operator Alvand Transportation 2, none 2)
- SITT: 3 (operator "Sistema Integral de Transporte de Tijuana")
- SDMTS: 2 (light rail)
- untagged: 1 (relation 16929761, only `route=bus`, about 0.2 km)

**Relations with geometry in Mexico:** only 3, all SITT. Lengths were computed from member ways, split at an approximate border line.
- SITT T101: 37.8 km, 36 stop members
- SITT T102: 36.0 km, 30 stop members
- SITT A405 (feeder): 22.3 km, 0 stop members

**All route names:**
- **SITT:** SITT T101; SITT T102; SITT A405.
- **MTS (US side):**
  - 225; 227 (Otay Mesa Transit Center – Imperial Beach Pier)
  - 701 (×2 directions); 704 (×4); 712 (×2); 712L (×2)
  - 894; 901 (×4); 905 (×2, to and from Otay Mesa POE); 906; 907; 909; 910
  - 929 (×2); 932 (×2); 933; 934; 950
- **SDMTS light rail:** 510 (Blue Line, UTC ↔ San Ysidro Transit Center, ×2).
- **Flixbus:** 2006 (Fresno State ↔ San Ysidro, ×2); 2017 (Los Angeles Hollywood/Highland ↔ San Ysidro, ×2).

**Stops, by approximate border split:**
- Mexico: 228 features: 180 highway=bus_stop, 36 public_transport=station (mostly SITT stations), 8 platforms, 2 stop_positions, 2 others.
- US: 404 features.
- amenity=bus_station: 34 in Mexico and 14 in the US. Mexican examples: Central de Autobuses de Tijuana, Terminal Insurgentes – SITT, Estación SITT Hospital General / Amistad / Diana Cazadora / Pueblo Amigo / CREA / Palacio Municipal / Juan Ojeda Robles, Terminal Suburbaja-Tijuana Centro, ALTISA Del Prado, Estación de Autobuses de Tecate, the airport bus terminal, and Mexicoach.
- Stop tags in Mexico mention networks and operators: SITT, COLEF (a staff shuttle), Suburbaja, Ferrocarril Tijuana-Tecate, TAP, and SETTEPI.

**Assessment.**
- OSM has **no** relations for Tijuana's about 177 concession bus, microbus, and calafia routes, or for its about 161 route-taxi routes.
- It has no relations at all for Rosarito or Tecate.
- The three SITT relations may be out of date: OSM still shows feeder A405, which IMPLAN says has had no buses since 2023.
- OSM is therefore unusable as a transit-supply source for the Mexican side without major new mapping. The ~180 Mexican bus_stop nodes are a sparse convenience sample.

---

## 10. Gaps and recommended data requests

1. EOD 2017 household survey microdata, expansion factors, sample size, and peak-hour profile: ask the CDT / IMPLAN Tijuana. The PIMUS-ZM documents are not online.
2. IMOS route registry (177 mass-transit and 161 route-taxi routes): ask for geometries and fleet per route.
3. Staff-transport concessions and routes by industrial park: IMOS, plus INDEX / Arhitac.
4. Current employment by industrial park: IMSS registrations by location, or INDEX surveys.
5. Occupancy of the peripheral developments by AGEB: INEGI Census 2020 microdata. The project already has an `inegi/` folder under `data/raw`.

---

## Bibliography (all accessed December 2026)

1. IMPLAN Tijuana. *Plan Integral de Movilidad Urbana Sustentable del Municipio de Tijuana, B.C. 2019–2040* (version 30-08-2019). https://implan.tijuana.gob.mx/implan/planes-y-programas/pdf/PIMUSTJ_VT_30-08-2019.pdf
2. IMOS / Gobierno de BC. *Programa Sectorial de Movilidad y Transporte Sustentable 2022–2027*. https://www.bajacalifornia.gob.mx/Documentos/coplade/planeacion/programas/Programa%20Sectorial%20de%20Movilidad%20Sustentable.pdf
   2b. POE version (Tomo CXXX). https://www.bajacalifornia.gob.mx/Documentos/coplade/planeacion/programas/Programa%20Sectorial%20de%20Movilidad%20y%20Transporte%20Sustentable-POE.pdf
3. Same Census-2020 commute table reproduced in [10] (Tabla 57).
4. IMPLAN Tijuana. *PDUCPT 2025–2040, 02 Diagnóstico*. https://implan.tijuana.gob.mx/implan/planes-y-programas/pdf/PDUCPT2025-2040/Documento/02_Diagnostico_PDUCPT_2025-2040.pdf
5. H. Congreso de BC, transitional decree (Tijuana transparency portal). https://transparencia.tijuana.gob.mx/Archivos/Hipervinculos/220-20206111243469-1202021.PDF
6. *Ley de Movilidad Sustentable y Transporte del Estado de Baja California* (consolidated text to 2025). http://legismex.mty.itesm.mx/estados/ley-bcn/BC-L-MovilidadSustTransporte2025_10.pdf
7. RETYS BC, procedure BC-IMOS-037 (concessions for mass, staff, and tourist transport). https://retys.bajacalifornia.gob.mx/Portal/TyS/787?perfilId=2
8. IMPLAN. *PDUCPT 2010–2030*. https://implan.tijuana.gob.mx/pdf/atlas/PDUCPT%202010-2030.pdf
9. Press on PDUCPT 2025–2040 approval: https://www.uniradiobaja.com/sociedad/aprueban-programa-desarrollo-urbano-tijuana-2025-2040-n894949 ; https://sincobc.com/2026/08/27/tijuana-planeacion-urbana-valle-redondo-pducpt-2025-2040/ ; https://diariotijuana.info/2026/10/cabildo-aprueba-el-pducpt-impulsado-desde-la-comision-que-preside-arturo-aguirre ; PMDUT POE: https://implan.tijuana.gob.mx/pdf/PMDUT/Peri%C3%B3dico_Oficial_Estatal_PMDUT_2025-2040.pdf
10. Gobierno de BC / IMPLAN. *Programa Metropolitano de Tijuana, B.C.* (public-consultation version, Jan 2024). https://www.bajacalifornia.gob.mx/Documentos/coplade/consulta-publica/Programa%20Metropolitano%20de%20Tijuana,%20B.C.%20versi%C3%B3n%20Consulta%20P%C3%BAblica.pdf
11. *Programa Metropolitano de Tijuana* (final). https://www.bajacalifornia.gob.mx/Documentos/coplade/planeacion/programa_metropolitano/Programa%20Metropolitano%20de%20Tijuana.pdf
12. *Plan Estratégico Metropolitano* (CDET). http://cdet.com.mx/wp-content/uploads/2015/04/Plan-Estrate%CC%81gico-Metropolitano.pdf
13. *Actualización del PEM 2034* (2016). https://comitedevinculacion.org/wp-content/uploads/2019/01/Actualizacio%CC%81n-al-PEM-2034_2016_02_24.pdf
14. El Imparcial (30 Nov 2026), "Plan Estratégico Metropolitano de Tijuana contempla 98 proyectos". https://www.elimparcial.com/tij/tijuana/2026/11/30/plan-estrategico-metropolitano-de-tijuana-contempla-98-proyectos-de-infraestructura-y-desarrollo/
15. El Imparcial (2 Sep 2026). https://www.elimparcial.com/tij/tijuana/2026/09/02/preven-concluir-en-noviembre-plan-estrategico-metropolitano-entre-tijuana-tecate-y-rosarito/
16. IMPLAN Playas de Rosarito, posts on the PIMUS ZMTTPR roadside OD survey 2017. https://implanplayasderosarito.gob.mx/author/admin/page/6/
   16b. Monitor Económico (25 Jun 2021), "Plan de movilidad sustentable de Tijuana quedó en el olvido: CDT". https://monitoreconomico.org/noticias/2021/jun/25/plan-de-movilidad-sustentable-de-tijuana-quedo-en-el-olvido-cdt/
17. SCT. *Memoria Documental CG-123: sistema de transporte articulado BRT en Tijuana, 2012–2017*. https://micrs.sct.gob.mx/images/DireccionesGrales/UE/Transparencia/rendicion-de-cuentas/MD/55_MD.pdf
18. El Imparcial (17 Apr 2024), "Ruta troncal opera a 7% de su capacidad". https://www.elimparcial.com/tij/tijuana/2024/04/17/ruta-troncal-opera-a-7-de-su-capacidad/
19. El Imparcial (28 May 2025), "SITT enfrenta tres demandas por 2 mil mdp". https://www.elimparcial.com/tij/tijuana/2025/05/28/sitt-enfrenta-tres-demandas-por-2-mil-mdp/
20. Tijuana en Línea (28 Oct 2026), "Aclara Ismael Burgueño acuerdo… sobre el SITT". https://www.tijuanaenlinea.com/gestion-publica/2026/10/28/aclara-ismael-burgueno-acuerdo-aprobado-en-cabildo-de-tijuana-sobre-el-sitt/
21. Síntesis TV, "Transferencia del SITT al Estado sigue pendiente…". https://sintesistv.com/transferencia-del-sitt-al-estado-sigue-pendiente-de-resolver-conflictos-legales/ ; Brújula (21 Sep 2026). https://www.brujula.news/2026/09/21/un-convenio-de-1600-millones-amenaza-finanzas-de-tijuana/
22. Gobierno de BC, 4th Report annex, "Movilidad, Propósito PED 2022–2027". https://bajacalifornia.gob.mx/Documentos/cuarto_informe/P6%20Desarrollo%20Urbano%20y%20Regional.pdf
23. IMOS. *Sistema Integral de Transporte para las Mujeres de BC: Transporte Violeta*. https://www.bajacalifornia.gob.mx/Documentos/imos/Ruta%20Transporte%20Violeta.pdf
24. DOF (17 May 2022). *Ley General de Movilidad y Seguridad Vial* (original). https://www.diputados.gob.mx/LeyesBiblio/ref/lgmsv/LGMSV_orig_17may22.pdf
25. DOF (10 Oct 2023). *Estrategia Nacional de Movilidad y Seguridad Vial 2023–2042*. https://dof.gob.mx/2023/SEDATU/SEDATU_101023.pdf ; clarifying note: https://www.dof.gob.mx/nota_detalle.php?codigo=5712756&fecha=28%2F12%2F2023
26. Punto Norte (20 Nov 2026), "Van casi 200 choferes multados…". https://puntonorte.info/2026/11/20/van-casi-200-choferes-multados-en-dos-meses-por-cobrar-mas-de-la-tarifa-autorizada-por-imos/ ; Zeta (Nov 2026): https://zetatijuana.com/2026/11/imos-contempla-estudio-tecnico-ante-posible-aumento-a-tarifas-del-transporte-publico/
27. BTS. *Border Crossing Entry Data* (Socrata keg4-3bc2), API pull December 2026. https://data.bts.gov/resource/keg4-3bc2.json
28. BTS newsroom, Border Crossing Data annual releases. https://www.bts.gov/newsroom/border-crossing-data-annual-release-2025 ; https://www.bts.gov/newsroom/border-crossing-data-annual-release-2023-2024 (returned 403 to WebFetch; figures taken from a search summary)
29. Orraca Romano (2023), "Cross-border workers or international commuters at the Mexico–US border", *Estudios Fronterizos*. https://www.scielo.org.mx/scielo.php?script=sci_arttext&pid=S0187-69612023000100107
30. Uniradio Informa (2026), "Las 70 mil personas que cruzan cada día…". https://www.uniradiobaja.com/sociedad/las-70-mil-personas-cruzan-cada-dia-tijuana-san-diego-trabajar-mueven-una-decima-parte-economia-local-n895350
31. SANDAG. *2023 Onboard Transit Survey, Executive Summary*. https://www.sandag.org/-/media/SANDAG/Documents/PDF/data-and-research/applied-research-and-performance-monitoring/surveys/2023-onboard-transit-survey-executive-summary.pdf
32. The TJ Gringo (20 Oct 2026), "Otay II's truck access is open…". https://tjgringo.com/otay-ii-empty-trucks-phase-one-bellas-artes/
33. Wikipedia, "Otay Mesa East Port of Entry". https://en.wikipedia.org/wiki/Otay_Mesa_East_Port_of_Entry ; Mexico Business News: https://mexicobusiness.news/infrastructure/news/new-agreements-advance-us-mexico-otay-mesa-east-port-project
34. Gringo Gazette North (Apr 2026), "Otay II Looks Ready but Still Goes Nowhere". https://ggnorth.com/2026/04/otay-ii-looks-ready-but-still-goes-nowhere/
35. SANDAG. *2021 Regional Plan, Appendix: Megaregion and Borders Planning*. https://www.sandag.org/regional-plan/2021-regional-plan/-/media/1C1C8AD7F062472087EB11F40696343E.ashx
36. Voice of San Diego (25 Jul 2022), "Could an Elevated Trolley be the Answer…". https://voiceofsandiego.org/2022/07/25/could-an-elevated-trolley-be-the-answer-to-long-border-wait-times/ ; Cordoba Corp. presentation: https://www.spur.org/sites/default/files/2023-11/11.7%20Cordoba%20Presentation.pdf
37. BNamericas, "Tren Interurbano Tijuana–Tecate, Etapa 1". https://www.bnamericas.com/en/project-profile/tijuana---tecate-interurban-train ; Cadena Noticias (Sep 2020): https://cadenanoticias.com/regional/2020/09/presenta-gobierno-de-bc-proyecto-de-tren-interurbano-tijuana-tecate
38. IMPLAN Tijuana. *Boletín XI: Parques Industriales en Tijuana* (Jul–Sep 2014). https://implan.tijuana.gob.mx/pdf/boletines/BOLETIN%20XI.pdf
39. Tijuana EDC, "Top 10 Industrial Parks in Tijuana 2025". https://tijuanaedc.org/top-10-industrial-parks-in-tijuana-for-manufacturers-2025/
   39b. MarketDataMéxico, "Colonia Industrial Pacífico III". https://www.marketdatamexico.com/es/article/Colonia-Industrial-Pacifico-Iii-Tijuana-Baja-California
40. Industrial News BC (9 Nov 2026), "Concentra Tijuana el 65.58% del empleo IMMEX". https://www.industrialnewsbc.com/2026/11/09/concentra-tijuana-el-65-58-del-empleo-immex-en-baja-california/ ; Grupo Animal: https://grupoanimal.mx/baja-california/economia/empleos-tijuana-rosarito-industria-maquiladora
41. INEGI Censos Económicos 1999, "Parques, ciudades y corredores industriales" (TecNM mirror; my download returned HTML, so the figures come from a search summary). https://pabellon.tecnm.mx/ciees/archivos/EXPEDIENTE0/4/3p.pdf
42. Zeta (Oct 2017), "Transporte de personal, al margen de la Ley". https://zetatijuana.com/2017/10/transporte-de-personal-al-margen-de-la-ley/ ; SinEmbargo / El Universal (2019/2024): https://www.eluniversal.com.mx/nacion/maquiladoras-trasnacionales-ahorran-costa-de-vidas-mexicanas/
43. SEDATU / IMPLAN. *Programa Territorial Operativo Tijuana* (Programa de Mejoramiento Urbano). https://implan.tijuana.gob.mx/implan/planes-y-programas/pdf/PTO-TIJUANA.pdf
44. Diario Tijuana / Industrial News BC (26 Oct 2026), "Crece fraccionamiento Natura como polo industrial". https://diariotijuana.info/2026/10/crece-fraccionamiento-natura-como-polo-industrial-de-tijuana
45. Mitula / Proxio listings for Desarrollos Natura (Ruba). https://www.proxio.mx/mexico/baja-california/tijuana/condominium/natura
46. El Imparcial (14 Feb 2024), "APIT estima que hay más de 30 mil viviendas abandonadas". https://www.elimparcial.com/tij/tijuana/2024/02/14/apit-estima-que-hay-mas-de-30-mil-viviendas-abandonadas-en-tijuana/ ; Zeta (Aug 2015): https://zetatijuana.com/2015/08/municipio-recibe-fraccionamientos-irregulares/
47. FONADIN. *DUIS Valle San Pedro: descripción del proyecto*. http://www.fonadin.gob.mx/wp-content/uploads/2016/08/DUIS_Valle_SanPedro.pdf
48. UNAM ADIPUR, "Valle de San Pedro en Valle de las Palmas: una ciudad fantasma". https://adipur.iingen.unam.mx/index.php/urb/en/article/view/102 ; ResearchGate "San Pedro Valle de las Palmas": https://www.researchgate.net/publication/348920415_SAN_PEDRO_VALLE_DE_LAS_PALMAS
49. Zeta (Apr 2018), "Valle de las Palmas, falsa promesa del gobierno". https://zetatijuana.com/2018/04/valle-de-las-palmas-falsa-promesa-del-gobierno/ ; Milenio: https://www.milenio.com/estados/fracasa-valle-palmas-ciudad-satelite-tijuana
50. UNAM ADIPUR article on Villas del Campo. https://adipur.iingen.unam.mx/index.php/urb/en/article/download/93/92 ; Moovit: https://moovitapp.com/index/en/public_transit-Villa_Del_Campo-Tijuana-site_153361510-6103
51. Zeta (Feb 2025), "Tras 10 años, actualizan Atlas de Riesgo en Tijuana". https://zetatijuana.com/2025/02/tras-10-anos-actualizan-atlas-de-riesgo-en-tijuana/ ; El Imparcial (31 Jan 2025): https://www.elimparcial.com/tij/tijuana/2025/01/31/duplica-tijuana-zonas-de-riesgo-en-una-decada/
   51a. *Atlas Municipal de Riesgos de Tijuana v2024*. https://implan.tijuana.gob.mx/pdf/atlas/ATLASV2024.pdf
52. Banobras, "Obras del SITT de Tijuana llevan 94% de avance". https://www.gob.mx/banobras/prensa/obras-del-sitt-de-tijuana-llevan-94-de-avance-constata-en-visita-el-director-de-banobras?idiom=es
53. Ayuntamiento de Tijuana. *SITT PAE 2024 Informe Final* (Consistency and Results evaluation). https://www.tijuana.gob.mx/dependencias/tesoreria/PDF/evaluaciones/2024/2.PARAMUNICIPALES/102.%20SITT%20PAE%202024%20INFORME%20FINAL.pdf
54. SITT. *Cuenta pública / evaluation document* (CP_REED_34). https://sitt.tijuana.gob.mx/cp/CP_REED_34_240903092552.pdf
55. FONADIN, "Corredor de Transporte Rápido Línea Express 1 Mexicali". https://www.fonadin.gob.mx/fni2/fp31/ ; El Imparcial (Aug 2018): https://www.elimparcial.com/mexicali/mexicali/Abrira-en-enero-del-2019-la-linea-expres-1-del-transporte-publico-en-Mexicali-tras-4-anos-de-abandono-de-la-obra-20180828-0019.html
56. SciELO (2026), "Incertidumbre institucional y neoliberalización territorial: movilidad y transporte público en Ensenada". https://www.scielo.org.mx/scielo.php?script=sci_arttext&pid=S0188-62662026000100106 ; El Imparcial (6 Aug 2026): https://www.elimparcial.com/tij/ensenada/2026/08/06/imos-considera-inviable-por-ahora-proyecto-de-autobuses-electricos-anunciado-en-ensenada/
57. Inmujer BC / PROABIM. *Diagnóstico sobre movilidad de las niñas y mujeres en el territorio con identificación de las zonas de riesgo*. https://www.bajacalifornia.gob.mx/Documentos/inmujer/PROABIM/01_Estudio_meta_Movilidad_BC.pdf
58. Infobaja (Apr 2026), "Expectativas de seguridad en Tijuana caen casi 18 puntos: ENSU". https://www.infobaja.info/expectativas-de-seguridad-en-tijuana-caen-casi-18-puntos-ensu/
59. UN Women Mexico. *Programa Ciudades y Espacios Públicos Seguros para Mujeres y Niñas en México: Informe de resultados* (2019). https://mexico.unwomen.org/sites/default/files/Field%20Office%20Mexico/Documentos/Publicaciones/2019/Informe%20Resultados%20Ciudades%20Seguras.pdf
60. Overpass API (OSM data © OpenStreetMap contributors, ODbL), queried 2026-12-12 UTC. https://overpass-api.de/api/interpreter
61. OSM Nominatim geocoding of development and park names, December 2026. https://nominatim.openstreetmap.org/
62. IMPLAN Tijuana map list (GeoExplorer iframe targets tested). https://implan.tijuana.gob.mx/mapasconsulta.aspx ; ArcGIS Online search: https://www.arcgis.com/sharing/rest/search?q=owner:implantijuana&f=json
63. Codeando México, Hub de Datos de Transporte Público. https://hdtp.codeandomexico.org/datos
64. Tijuana en Ruta. https://tijuanaenruta.com/en ; Wikiroutes: https://wikiroutes.info/en/tijuana/catalog
