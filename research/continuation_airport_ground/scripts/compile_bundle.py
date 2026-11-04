#!/usr/bin/env python3
"""Compile attributed airport-provider facts; never request a booking or cart."""
from collections import defaultdict
import hashlib
import json
from pathlib import Path
from lxml import html

BASE = Path(__file__).resolve().parents[1]
CACHE = BASE / "cache"
DATE = "2026-11-03"


def save(name, obj):
    (BASE / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


B = {key: [] for key in ["sources", "operators", "routes", "patterns", "stops", "pattern_stops", "schedules", "fares", "service_calendars", "gaps", "coverage", "reconciliation", "inventory_leads", "source_route_records"]}


def source(sid, url, title, filename=None, publication_date=None, notes=""):
    row = dict(id=sid, url=url, title=title, source_type="airport_authority_publication" if "aeropuertosgap" in url else "operator_primary_publication", publication_date=publication_date, retrieved_at=DATE, rights="Source-specific rights retained; attributed factual information only. Original website code, logos, fare artwork and photos are cached for verification and excluded from the delivery.", retrieval_status="opened_full_content", notes=notes)
    if filename:
        row.update(local_cache="cache/" + filename, sha256=digest(CACHE / filename))
    B["sources"].append(row)
    return sid


gap_urls = [
    ("tijuana", 1, "https://www.aeropuertosgap.com.mx/es/tijuana/servicios/transportacion-terrestre.html"),
    ("tijuana", 2, "https://www.aeropuertosgap.com.mx/es/tijuana/servicios/transportacion-terrestre.html?start=5"),
    ("tijuana", 3, "https://www.aeropuertosgap.com.mx/es/tijuana/servicios/transportacion-terrestre.html?start=10"),
    ("mexicali", 1, "https://www.aeropuertosgap.com.mx/es/mexicali/servicios/transportacion-terrestre.html"),
    ("mexicali", 2, "https://www.aeropuertosgap.com.mx/es/mexicali/servicios/transportacion-terrestre.html?start=2"),
]
directory = []
for city, page, url in gap_urls:
    sid = source(f"ag_src_gap_{city}_{page}", url, f"GAP {city.title()} ground-transport directory, page {page}", f"{city}_gap_{page}.html", notes="Complete pagination retained. Undated directory listing is not proof of operation on retrieval day. Printed hours describe the listed business/counter, not departures, operating-day calendar or guaranteed vehicle availability.")
    doc = html.fromstring((CACHE / f"{city}_gap_{page}.html").read_bytes())
    for block in doc.xpath('//div[contains(concat(" ", normalize-space(@class), " "), " item ")]'):
        names = block.xpath('.//h2 | ./p/b')
        if not names:
            continue
        get = lambda css: [" ".join(x.text_content().split()) for x in block.xpath(f'.//ul[@class="{css}"]/li')]
        directory.append(dict(id=f"ag_directory_{city}_{page}_{len(directory)+1}", airport="TIJ" if city == "tijuana" else "MXL", source_id=sid, page=page, name_original=" ".join(names[0].text_content().split()), location_original="; ".join(get("ubicacion")), business_hours_original="; ".join(get("horario")), phone_original="; ".join(get("telefono")), website_original="; ".join(get("website")), calendar=None, departures=None))

assert len(directory) == 16, [(x["airport"], x["name_original"]) for x in directory]
assert sum(x["airport"] == "TIJ" for x in directory) == 13

source("ag_src_taxigap", "https://www.taxigap.com/", "TaxiGAP / Grupo Turístico de la Frontera public airport taxi and transfer service", "taxigap.html", notes="Named public ticket modules opposite Door5 and the flag; outside attendant booth. Company office address is not an airport boarding coordinate. Named destinations are an advertised transfer offering, not fixed routes or shared-seat services.")
source("ag_src_tta", "https://ttataxiaeropuerto.com/", "Transportistas Terrestres de Aeropuertos — airport passenger service and Módulo A28", notes="Full public page read with web tool on retrieval date; direct HTTP cache ttataxi.html is a Mod_Security rejection, not the service page. Structured independently summarized facts are retained in provider_facts.json; no false HTML hash assigned. Generic invoice-form SAT payment-code choices do not establish currently accepted payment methods.")
source("ag_src_mxl_taxi_award2018", "https://www.aeropuertosgap.com.mx/files/MXL-taxis_aeropuerto.pdf", "GAP Mexicali January3,2018 taxi-service award notice", "mxl_taxis_notice.pdf", "2018-01-03", "One-page authority notice explicitly names Más vacaciones S.A de C.V. and Transvacaciones S.A. de C.V. as taxi providers and describes five-year contracts. Historical award corroborates identity/mode, not permit validity in2026. Historical10% reduction,30vehicles and2018 model year are not current fares or fleet counts.")
source("ag_src_mastaxis", "https://mastaxis.com.mx/", "Más Taxis — public reservations toward Mexicali and La Paz airports", "mastaxis.html", notes="Publicly advertised inbound-airport whole-vehicle service; legal relationship to GAP's Más Vacaciones or Transvacaciones is not established. No account, cart, reservation, message or journey request submitted.")
source("ag_src_mastaxis_zones", "https://mastaxis.com.mx/zonas-mxl/", "Más Taxis Mexicali zone page — conflicting undated prices", "mas_zonas_mxl.html", notes="Published shortcode text shows Zona1 sedan1–4 $390 and minivan5–8 $760; other zone tabs contain unfinished placeholder text. No zone polygons or current fare imported.")
source("ag_src_mastaxis_products", "https://mastaxis.com.mx/product-category/mxl/", "Más Taxis Mexicali public product list", "mas_products_mxl.html", notes="Exactly two visible products, Zona1 and Zona4, both $800 per service; not actual-date availability or confirmed booking. Contradicts the zone-page prices.")
for z, file in [(1, "mas_product_zona1.html"), (4, "mas_product_zona4.html")]:
    url = "https://mastaxis.com.mx/product/mexicali-zona-1/" if z == 1 else "https://mastaxis.com.mx/product/transportacion-desde-zona-4/"
    source(f"ag_src_mastaxis_product{z}", url, f"Más Taxis public Zona{z} product detail", file, notes="Visible price $800/Servicio; public source confirms MXN in booking inventory/configuration. Structured-data zero price is an artifact, never a free fare. Zona1 page's inventory selector instead names Zona4; effective zone/capacity/price applicability remains conflicted. Only page GET performed; no inventory/date selected or reservation continued.")
source("ag_src_taxigap_tariffs", "https://www.taxigap.com/tarifas.html", "TaxiGAP public fare page — ten undated tariff images", "taxigap_tarifas.html", notes="All ten linked images downloaded, OCRed and visually inspected. Original $ symbol retained; currency code, effective date, direction-specific applicability, payment methods and extras are not stated. Amounts are published undated tariff facts, not a current quotation. Capacity intervals printed in adjacent columns overlap at6/10people and are preserved.")

# Each destination is a tariff label, not a new stop, service, rank or polygon.
zone_names = {
1: "70/76|Col. Libertad|Linea San Ysidro|Garita Otay|Linea Chaparral|Otay Modulos|Otay|Zona Rio|Centro|Cantral Camionera|Rinconada|Irt|Foviste|Tomas Aquino|Col. Postal|Col. Del Rio|Guadalupe Victoria|Otay Universidad|Lomas Taurinas|Col. Aeropuerto|Col. Buena Vista|Col. Ruiz Cortines",
2: "Buena Vista|20 De Noviembre|Alamos|Alamar|Murua|Cilpancingo|Volcan De Tuluca|Zona Norte|Col. Morelos|Col. Hidalgo|Col. Altamira|Col. Castillo|Col. Aleman|Col. Cacho|Col. Davila|Col. Revulucion|Col. Sepanal|Soler|Plaza Peninsula",
3: "Hipodromo|Blvd. Aguacaliente|Cuspide|Playas|Fundadores|Col. Ruby|Col. Obrera|Col. Francisco Villa|Periferico|Col. Los Angeles|Div. Providencia|Col. La Mesa|Col. Los Pinos|Col. Camino Verde|Col. Grupo Mexico|Lomas De Aguacaliente|Col Las Playas|Plaza Benton|Siglo21|Macro Plaza|Blvd. Insurgentes|Col. Lago|Cumbres De Juarez|Col. Aviación|Valle Verde|Buenos Aires|Cucapah|Villa Fontana|Villa Del Sol|Villa Del Real|Col. Pipila|Mariano Matamoros|Plaza El Tigre|Col Los Globos|Casa Blanca|Plaza Monarca|Clinica1",
4: "Sanchez Taboada|Pacifico|Panamericanos|Col. Latinos|Col. Lomas Verdes|Col. Presidentes|Col. Porticos|Col. Azteca|Cerro Colorado|Col3 De Octubre|Aguaje De La Tuna|Las Brizas|Altiplano|El Aguila|Baja Maquila|Guaycura|Chapultepec9 Secc.|La Sierra|Montebello|Riveras Del Bosque|Lomas Terrabella|Monte De Los Olivos|La Joya|Florido",
5: "Barcelona|La Gloria|Sante Fe|Cañon De Zains|Lomas De La Presa|La Presa|Ejido Francisco Villa|Plaza Sendero|Plaza Oasis|Plaza2000|Real De San Francisco|Ejido Mariano|Divina Providencia|Col. Morita|Casas Beta|Paraiso Azteca|San Agustin|Col. San Angel|Loma Bonita|Nuevo Milenio",
6: "Quinta Del Cedro|Cuesta Blanca|Loma Blanca|Real Del Mar|San Antonio Del Mar|San Marino|Maclovio Rojas|Delicia1|Delicia2|Resid. Del Bosque|Terrazas Del Valle|Resid. Verona",
7: "Rosarito|Lucio Blanco|Baja Malibu|Col. El Niño|Col. Ojo De Agua|Puerta Plata",
8: "Natura|Valle De Las Palmas|San Pedro|Valle Redondo|Poptla",
}
prices = {1:[470,670,970,1470], 2:[500,770,1170,1570], 3:[600,870,1270,1670], 4:[570,970,1470,1870], 5:[650,1070,1570,2070], 6:[670,1170,1720,2270], 7:[700,1270,1870,2470], 8:[870,1470,2170,2870]}
vehicles = [dict(vehicle_original="Sedan", capacity_original=None), dict(vehicle_original="Panel /Vagoneta", capacity_original="1 A6 PERSONAS"), dict(vehicle_original="camioneta", capacity_original="6 A10 PERSONAS"), dict(vehicle_original="camioneta", capacity_original="10 A14 PERSONAS")]
tariff_rows = []


def image_rows(filename, group, names, values):
    sid = "ag_src_taxigap_" + filename.replace("-taxigap.jpg", "").replace("tarifas-", "").replace("-", "_")
    source(sid, "https://www.taxigap.com/images/" + filename, "TaxiGAP undated tariff image — " + group, filename, notes="Numeric factual transcription visually checked against the image; artwork is cached only. Source spelling, vehicle headings and displayed dollar symbol retained. No effective date or ISO currency printed; currency remains null. These destination labels do not establish boarding coordinates or fixed routes.")
    for number, (name, vals) in enumerate(zip(names, values), 1):
        tariff_rows.append(dict(id=f"ag_taxigap_tariff_{group.replace(' ', '_').lower()}_{number}", group=group, source_id=sid, source_row=number, destination_original=name, prices=[dict(**v, amount=n, amount_original="$" + format(n, ","), currency=None) for v,n in zip(vehicles, vals)], effective_date=None))


for z, labels in zone_names.items():
    labels=labels.split("|")
    vals=[list(prices[z]) for _ in labels]
    if z==1: vals[labels.index("Col. Aeropuerto")][0]=300
    image_rows(f"zona{z}-taxigap.jpg",f"Zona {z}",labels,vals)
hotels="Fiesta Inn|Hotel Gamma|Hotel Hampton|Hotel City Jr|Hotel City Express|Hotel Zaragoza|Hotel Real Inn|Hotel Real Del Rio|Hotel B My|Hotel Plaza De Horo|Hotle Lucerna|Hotel Fairfield|Hotel Tijuana|Hotel City Suites|Hotel Ibis|Hotel Avid|Hotel Holiday Inn|Hotel Palacio Azteca|Hotel Grand Hotel|Hotel Marriott|Hotel Meza Inn|Hotel Ht Ole|Hotel Golf|Hotle Real Inn Blv Ag".split("|")
hprices=[[470,670,970,1470] for _ in range(15)]+[[570,800,1100,1500],[570,800,1100,1600],[570,800,1200,1600],[570,800,1200,1600]]+[[570,1000,1500,1900] for _ in range(5)]
image_rows("tarifas-hoteles-taxigap.jpg","Hoteles",hotels,hprices)
foreign="Tecate|El Descanso|El Hongo|Tertarazo|Ejido Carmen Sedan|La Rumorosa|Mexicali|San Luis Rio Colorado|Puerto Nuevo|Primo Tapia|La Mision|Ensenada|Cipres|Valle De Guadalupe|Maneadero".split("|")
fprices=[[1000,1800],[1200,2100],[1900,3700],[2200,4200],[2300,4500],[2700,5200],[3700,7200],[4700,9200],[1100,2000],[1200,2200],[1400,2600],[1700,3200],[2000,3800],[2000,3800],[2400,4600]]
image_rows("tarifas-foraneos-taxigap.jpg","Foraneos",foreign,fprices)
save("taxigap_tariff_facts.json",dict(retrieved_at=DATE, method="Full ten-image OCR followed by visual reading of every row and price; source spelling retained, not automatic geocoding.", image_count=10, destination_rows=len(tariff_rows), individual_price_cells=sum(len(x["prices"]) for x in tariff_rows), rows=tariff_rows))

provider_specs = [
    ("taxigap", "TaxiGAP / Grupo Turístico de la Frontera", "Grupo Turístico de la Frontera", "TIJ", "Grupo turístico de la frontera", ["ag_src_taxigap", "ag_src_taxigap_tariffs"], "Taxi/transfer advertised from and toward TIJ. Inside the terminal opposite Door No.5 and the flag: four public ticket modules; exterior attendant booth directs the passenger to the vehicle. These are textual references only; exact booth/curb coordinates are unverified.", ["+52 664 783 6887", "+52 664 607 3748"], "operator_advertised_public_taxi_transfer"),
    ("tta", "Transportistas Terrestres de Aeropuertos (TTA)", None, "TIJ", "Transportistas terrestres de aeropuertos", ["ag_src_tta"], "Public airport passenger transfer advertised by operator. Operator names Aeropuerto de Tijuana Módulo A28. Exact counter entrance, vehicle loading curb and reservation lead time are unknown.", ["+52 664 682 8288", "+52 664 680 6912"], "operator_advertised_public_airport_transfer"),
    ("servicios_auxiliares", "Servicios Auxiliares de Autotransportación — TIJ airport-listed provider", None, "TIJ", "Servicios Auxiliares de Autotransportación", [], "GAP lists a public ground-transport business in the airport Ambulatorio. Specific module, rank, taxi/shared/whole-vehicle model and dispatch process are unverified. GAP publishes the same phone as TTA; affiliation or duplicate listing is unresolved. This identity is not counted as another independently verified fleet.", ["+52 664 682 8288"], "airport_directory_public_ground_provider_model_unresolved"),
    ("transportes_terrestres", "Transportes terrestres — TIJ airport-listed provider", None, "TIJ", "Transportes terrestres", [], "GAP lists ground transportation in the airport Ambulatorio with a public phone. Exact legal entity, module, vehicle type, shared/private pricing and actual loading place are unknown. No company office is assumed to be the airport rank.", ["+52 664 682 6708"], "airport_directory_public_ground_provider_model_unresolved"),
    ("transportes_tijuana", "Transportes Tijuana — airport-listed provider", None, "TIJ", "Transportes Tijuana", [], "GAP lists public ground transportation in the airport Ambulatorio with a phone. Exact module, legal entity, destination coverage, taxi/shared/whole-vehicle model and loading point are unverified.", ["+52 664 683 1020"], "airport_directory_public_ground_provider_model_unresolved"),
    ("transvacaciones", "Transvacaciones — Mexicali airport taxi", "Transvacaciones S.A. de C.V.", "MXL", "TRANSVACACIONES", ["ag_src_mxl_taxi_award2018"], "GAP lists the business in MXL Ambulatorio. January3,2018 authority notice establishes a taxi-service award; renewal/current permit status, exact counter and loading rank remain unknown. Published322phone is preserved, not silently replaced by a local number.", ["+52 322 224 1143"], "airport_directory_listed_historical_taxi_identity_current_operation_unconfirmed"),
    ("masvacaciones", "Más Vacaciones — Mexicali airport taxi", "Más vacaciones S.A de C.V.", "MXL", "MASVACACIONES", ["ag_src_mxl_taxi_award2018"], "GAP lists the business in MXL Ambulatorio. January3,2018 authority notice names the taxi-service awardee. Exact counter/rank and permit renewal remain unverified. Possible relationship to the Más Taxis reservation brand is unresolved; that brand's prices are not assigned here. Published322phone retained.", ["+52 322 225 6144"], "airport_directory_listed_historical_taxi_identity_current_operation_unconfirmed"),
]
provider_facts=[]
for slug, name, legal, airport, listing, extra, instruction, phones, status in provider_specs:
    entry=next(x for x in directory if x["airport"]==airport and x["name_original"]==listing)
    instruction += " GAP's undated business/counter hours are " + entry["business_hours_original"] + "; operating days, vehicle availability and departures are not established by those hours."
    sid=entry["source_id"]; rid=f"ag_{airport.lower()}_{slug}"; oid=f"ag_op_{slug}"; pid=rid+"_airport_reference"
    refs=[sid]+extra
    B["operators"].append(dict(id=oid, name=name, legal_name=legal, marketed_brand="TaxiGAP" if slug=="taxigap" else None, agency_timezone="America/Tijuana", country="MX", source_ids=refs, public_contact_phones=phones, notes="Directory/source identity; separate listed names are not a count of distinct fleets or current permits. Exact legal suffix is null unless stated by a primary source."))
    ref=f"core_airport_{airport}"
    municipalities=["Tijuana"] if airport=="TIJ" else ["Mexicali"]
    if slug=="taxigap":municipalities=["Tijuana","Playas de Rosarito","Ensenada","Tecate","Mexicali"]
    r=dict(id=rid,name=name+" — public airport ground transport",operator_id=oid,mode="on_demand",municipalities=municipalities,origin="Aeropuerto Internacional de Tijuana (Mexico side)" if airport=="TIJ" else "Aeropuerto Internacional de Mexicali",destination=None,source_ids=refs,service_status=status,status_as_of=None,geometry_class="unknown",schedule_evidence_type="unknown",wheelchair_accessibility="unknown",eligibility="Public airport passengers; booking, group size and destination acceptance remain provider-specific and unverified",boarding_instructions=instruction,service_zone="Airport-listed pickup/dispatch reference only; no verified service polygon or fixed route",reference_stop_ids=[ref],reference_point_precision="Existing airport aerodrome reference coordinate only; NOT a taxi rank, booth, module, terminal entrance or loading curb",canonical_layer=10,default_visibility=False,business_hours_original=entry["business_hours_original"],business_hours_scope="Undated airport directory business/counter hours; weekdays/holidays and vehicle availability unknown; not a departure timetable",fare_summary=None,fare_notes="No currently applicable quote, payment acceptance, extras or luggage/accessibility conditions verified.",notes="Source-listed airport ground provider retained as supplementary on-demand inventory. Vehicle type/service model remains unknown where explicitly flagged. No fixed line, new rank coordinate, service polygon, guaranteed departure or airport-to-CBX crossing inferred.")
    if slug=="taxigap":
        r.update(advertised_destinations=["Tijuana","Rosarito","Ensenada","Tecate","Mexicali","San Luis Rio Colorado","San Diego"],external_jurisdictions=["Sonora, Mexico","California, United States"],international_transfer_notes="Provider advertises TIJ airport to San Diego. Actual border gateway, through-vehicle status, compulsory change, eligibility/documents and processing time unknown. No border-crossing geometry or current departure promised.",fare_summary="Undated operator tariff images retained:184 named destination rows /706 vehicle-column amounts. '$' is printed; ISO currency/effective date not stated. Example: Ensenada sedan$1,700 and Panel/Vagoneta1–6persons$3,200; no current quote or reverse-trip price promised.",fare_notes="83 grouped published tariff rows preserve all706 amounts and184 source destination labels. Currency remains null because images print only '$'; these are undated source amounts. Adjacent printed capacity bands overlap at6/10people. Sedan capacity, billing unit, taxes/tolls, luggage, payment, concessions and current applicability are unknown. Destination labels are not new stops or route families.")
    r["fare_notes"] = r["fare_notes"].replace("83 grouped", "73 grouped")
    B["routes"].append(r)
    B["patterns"].append(dict(id=pid,route_id=rid,direction="airport_provider_reference_only_no_fixed_itinerary",geometry=None,geometry_class="unknown",source_ids=refs,notes="One shared existing airport reference associates this provider to its airport; no point is a verified booth/rank/curb. This is not a direction-specific fixed route or documented stop order."))
    B["pattern_stops"].append(dict(id=pid+"_association",pattern_id=pid,stop_id=ref,stop_sequence=None,association_role="airport_reference_not_verified_boarding_point",source_ids=refs,notes=r["reference_point_precision"]))
    B["gaps"].append(dict(id=rid+"_passenger_details",route_id=rid,source_ids=refs,category="airport_provider_passenger_information",severity="high",status="unresolved",description="Confirm current operation/permit identity, loading curb and terminal access, days/holidays, dispatch/booking rules, actual vehicle and shared/private model, current quote/currency/extras/payment, luggage and accessible-vehicle/boarding conditions. Directory counter hours alone resolve none of these."))
    entry.update(disposition="represented_airport_on_demand_provider_identity",canonical_route_id=rid,operator_id=oid)
    provider_facts.append(dict(route_id=rid,airport=airport,directory_entry=entry,primary_operator_source_ids=extra,boarding_reference=instruction,phones=phones,airport_reference_stop_id=ref,airport_reference_is_boarding_coordinate=False))

# Compress identical source amounts without duplicating route families or losing
# source rows. This yields73 fare records representing706 numeric price cells.
groups=defaultdict(list)
for row in tariff_rows:
    for column, price in enumerate(row["prices"]):
        groups[(row["source_id"],column,price["amount"])].append(row)
for n,((sid,col,amount),rows) in enumerate(groups.items(),1):
    vehicle=rows[0]["prices"][col]
    B["fares"].append(dict(id=f"ag_taxigap_published_tariff_{n}",route_id="ag_tij_taxigap",source_ids=["ag_src_taxigap_tariffs",sid],amount=amount,currency=None,currency_symbol_original="$",amount_original="$"+format(amount,","),evidence_type="published_undated_tariff",effective_date=None,category=rows[0]["group"]+" / "+vehicle["vehicle_original"]+" / "+(vehicle["capacity_original"] or "capacity not printed"),vehicle_class_original=vehicle["vehicle_original"],capacity_original=vehicle["capacity_original"],destination_labels_original=[r["destination_original"] for r in rows],source_tariff_row_ids=[r["id"] for r in rows],payment_methods="unknown",unit="billing unit not explicitly stated; source groups by vehicle class/capacity",direction="Named destination from TIJ fare-page context; reverse applicability unverified",service_date=None,notes="Published source amount only; '$' has no printed ISO currency. No effective date or current availability/quote established. All destination names are tariff labels, not verified stops, separate services or zone boundaries."))

mas_sources=["ag_src_mastaxis","ag_src_mastaxis_zones","ag_src_mastaxis_products","ag_src_mastaxis_product1","ag_src_mastaxis_product4"]
B["inventory_leads"].append(dict(id="ag_mastaxis_inbound_mxl_public_transfer",name="Más Taxis — publicly reservable inbound Mexicali airport transfer",municipality="Mexicali",mode="whole_vehicle_transfer",service_status="operator_advertised_public_service_identity_relation_unresolved",disposition="supplementary_public_service_possible_duplicate_brand_not_new_route_family",source_ids=mas_sources,related_route_ids=["ag_mxl_masvacaciones","ag_mxl_transvacaciones"],airport_reference_stop_id="core_airport_MXL",geometry=None,boarding_instructions="Operator offers public website reservation toward MXL from named city locations; origin confirmation, date/time selection and airport destination are described. No airport-origin pickup permission is claimed by this inbound offer. No request submitted.",published_prices_original=[dict(source_id="ag_src_mastaxis_zones",zone="Zona1",vehicle="Sedan1–4",amount_original="$390"),dict(source_id="ag_src_mastaxis_zones",zone="Zona1",vehicle="Minivan5–8",amount_original="$760"),dict(source_id="ag_src_mastaxis_product1",zone="Zona1 title / Zona4 inventory selector conflict",amount_original="$800.00/Servicio",currency="MXN"),dict(source_id="ag_src_mastaxis_product4",zone="Zona4",amount_original="$800.00/Servicio",currency="MXN")],fare_amount=None,notes="Actual public airport service documented, but no primary source proves a legal alias of Más Vacaciones or Transvacaciones. Retained without an eighth provider-route or new point. Contradictory prices/zone selector and placeholder zone tabs prevent a defensible current normalized fare or service polygon. Generic zero structured-data price is not free transport. Published10minute driver-wait rule and2hour preflight recommendation are source advice, not guaranteed transfer/run time."))

existing_operators={"AUTOBUSES ABC":"ts_abc","Autobuses Greyhound":"ts_greyhound","Limousine Express":"ts_limo","AMC BUS":"ts_limo","Autobuses costa de oro":"cs_op_costa_oro"}
for entry in directory:
    if entry.get("canonical_route_id"):continue
    entry.update(disposition="coach_or_ticket_counter_listing_not_new_route_or_departure",existing_operator_reference=existing_operators.get(entry["name_original"]),notes="Airport directory establishes this named public counter only. Office hours are not bus departures. Mexican-side TIJ counter does not establish a CBX boarding location, through service or any new destination family.")
    if entry["name_original"] in ["El Ticketon","La rápida conexión","International"]:
        B["inventory_leads"].append(dict(id="ag_coach_counter_"+entry["name_original"].lower().replace(" ","_").replace("á","a"),name=entry["name_original"]+" — TIJ public coach/ticket counter",municipality="Tijuana",source_ids=[entry["source_id"]],status="public_airport_counter_operator_or_reseller_route_identity_unresolved",reason="Official directory establishes central-de-autobuses counter/public phone and hours. Operator versus reseller, actual destinations, departure calendar and current loading bay unresolved; no fixed route invented.",directory_entry_id=entry["id"]))
    if entry["airport"]=="MXL":
        B["inventory_leads"].append(dict(id="ag_mxl_abc_counter",name="ABC — MXL airport Ambulatorio counter; service destinations unresolved",operator_id="ts_abc",municipality="Mexicali",source_ids=[entry["source_id"]],status="public_counter_fixed_service_unresolved",reason="ABC business counter and08:00–17:00office hours are not proof of an airport-origin coach departure or an MXL–TIJ link. No destination, calendar or boarding bay inferred."))
    B["source_route_records"].append(dict(id=entry["id"],source_ids=[entry["source_id"]],source_record_type="airport_ground_transport_business_directory_entry",directory_facts=entry,canonical_route_id=entry.get("canonical_route_id")))
# Add provider entries too: every one of the16 source entries is accounted for.
for entry in directory:
    if entry.get("canonical_route_id"):
        B["source_route_records"].append(dict(id=entry["id"],source_ids=[entry["source_id"]],source_record_type="airport_ground_transport_business_directory_entry",directory_facts=entry,canonical_route_id=entry["canonical_route_id"]))

for slug, routes, sources, text in [
    ("tta_saasa",["ag_tij_tta","ag_tij_servicios_auxiliares"],["ag_src_gap_tijuana_2","ag_src_tta"],"GAP gives TTA and Servicios Auxiliares the same6646828288phone. Separate listed identities retained with possible affiliation/duplicate listing unresolved; no unsupported legal merger, separate fleet total or current permit count."),
    ("mastaxis_brand",["ag_mxl_masvacaciones","ag_mxl_transvacaciones"],mas_sources+["ag_src_mxl_taxi_award2018"],"Más Taxis brand offers public inbound-MXL service, but legal relationship to the two directory awardee names is unverified. Supplementary inventory fact only; no extra provider-route count."),
    ("mastaxis_prices",[],mas_sources,"Zona-page390/760 versus product800MXN, Zona1 product selector naming Zona4, and zero-price structured-data artifact conflict. No normalized current fare, zero fare or zone boundary inferred."),
]:
    B["gaps"].append(dict(id="ag_gap_"+slug,related_route_ids=routes,source_ids=sources,category="airport_provider_identity_or_source_conflict",severity="high",status="unresolved",description=text))
    B["reconciliation"].append(dict(id="ag_reconcile_"+slug,related_route_ids=routes,source_ids=sources,status="unresolved_not_merged_or_double_counted_as_fleet",notes=text))
B["reconciliation"].append(dict(id="ag_amc_limo_same_counter_lead",source_ids=["ag_src_gap_tijuana_1","ag_src_gap_tijuana_3"],operator_id="ts_limo",status="same_phone_and_primary_website_not_two_new_route_families",notes="AMC BUS and Limousine Express have identical9154781971and eplalimo.com/home references; retain both source listings. These airport counter listings do not establish separate fleets, a Mexican-side boarding point for existing CBX routes, or additional departures."))
for airport, city, pages, n, p in [("TIJ","Tijuana",3,13,5),("MXL","Mexicali",2,3,2)]:
    B["coverage"].append(dict(id=f"ag_{airport.lower()}_directory_coverage",municipality=city,mode="airport_ground_transport",source_ids=[s["id"] for s in B["sources"] if f"gap_{city.lower()}" in s["id"]],checked_at=DATE,catalog_pages=pages,catalog_records=n,represented_on_demand_provider_names=p,denominator_known=True,scope="Complete currently accessible GAP directory pagination only; not a count of active permits, distinct fleets, all providers or fixed routes.",notes="All listed names preserved and dispositioned. Known boarding text is not a coordinate. Only the two existing airport-reference points are reused; no new point/line/polygon created."))
save("directory_reconciliation.json",dict(retrieved_at=DATE,pages_checked=5,TIJ_entries=13,MXL_entries=3,rows=directory))
save("provider_facts.json",dict(retrieved_at=DATE,providers=provider_facts,tta_web_capture=dict(url="https://ttataxiaeropuerto.com/",opened_with="web tool; full public content",direct_http_cache="Mod_Security rejection; not hashed as operator content",published_counter="Aeropuerto de Tijuana Modulo A28",published_phones=["6646828288","6646806912"],invoice_form_not_payment_policy=True),other_airports=dict(scope="Bounded official/operator searches for ENS/SFH/GRN on November3 plus existing core evidence",result="No additional named publicly bookable airport-ground provider verified. This does not establish absence of taxis or airport access. Existing airport/local coach records are not duplicated.")))
save("bundle.json",B)
save("retrieval_manifest.json",dict(retrieved_at=DATE,cache_files=[dict(path="cache/"+p.name,sha256=digest(p),bytes=p.stat().st_size) for p in sorted(CACHE.iterdir()) if p.is_file()],notes="Raw source artwork, HTML and OCR are verification cache only; no bookings/messages/purchases/holds or date/vehicle selections performed. Direct TTA HTTP rejection is explicitly separate from successful web reading."))
print(json.dumps({k:len(v) for k,v in B.items()}))
print("bundle_sha256",digest(BASE/"bundle.json"))
