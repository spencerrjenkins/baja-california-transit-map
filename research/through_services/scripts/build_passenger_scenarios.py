"""Passenger-use checks from delivered canonical IDs and matching official feed inputs.
No route search or inferred walking path is performed. Unknown essentials remain
explicit. This is an audit, not a set of promised travel itineraries.
"""
from pathlib import Path
from collections import defaultdict
from datetime import date,datetime,timedelta
from zoneinfo import ZoneInfo
import csv,hashlib,io,json,zipfile,re
R=Path(__file__).resolve().parents[1];ROOT=R.parents[1];CAN=ROOT/'data/canonical.json'
D=json.loads(CAN.read_text());IDX={k:{x['id']:x for x in v} for k,v in D.items() if isinstance(v,list) and all(isinstance(x,dict) and 'id' in x for x in v)}
TEST_DATE='2026-11-02'
feeds={}
for key in ['mts','ivt','ycat']:
 z=zipfile.ZipFile(R/'feed_extracts'/(key+'_official_input_feed_extract.zip'))
 def table(n):return list(csv.DictReader(io.StringIO(z.read(n).decode('utf-8-sig'))))
 rows={n[:-4]:table(n) for n in ['trips.txt','stops.txt','stop_times.txt']};rows['stop_index']={x['stop_id']:x for x in rows['stops']};rows['times']=defaultdict(list)
 for t in rows['stop_times']:rows['times'][t['trip_id']].append(t)
 for ts in rows['times'].values():ts.sort(key=lambda x:int(x['stop_sequence']))
 feeds[key]=rows

def minutes(s):
 h,m,sec=map(int,s.split(':'));return h*60+m+sec/60

def instant(ds,clock,tz):
 h,m,s=map(int,clock.split(':'));d=datetime.fromisoformat(ds)+timedelta(days=h//24);return d.replace(hour=h%24,minute=m,second=s,tzinfo=ZoneInfo(tz))

def leg(key,rid,startname,endname,date_=TEST_DATE,after='08:00:00',headsign=None):
 f=feeds[key];out=[]
 for s in D['departures_or_frequency_bands']:
  if s.get('route_id')!=rid or date_ not in s.get('operating_dates_in_research_window',[]):continue
  p=IDX['route_patterns'][s['pattern_id']]
  if headsign and p.get('headsign')!=headsign:continue
  times=f['times'].get(s['source_id'],[]);si=f['stop_index']
  starts=[i for i,x in enumerate(times) if startname(si[x['stop_id']]['stop_name'])]
  for i in starts:
   ends=[j for j in range(i+1,len(times)) if endname(si[times[j]['stop_id']]['stop_name'])]
   if not ends:continue
   j=ends[-1];a,b=times[i],times[j]
   if minutes(a['departure_time'])<minutes(after):continue
   out.append((minutes(a['departure_time']),s,p,a,b,si))
 if not out:raise ValueError((key,rid,'no matching dated leg'))
 _,s,p,a,b,si=min(out,key=lambda x:x[0]);tz=s['timezone'];ss='ts_'+key+'_stop_'+a['stop_id'];es='ts_'+key+'_stop_'+b['stop_id'];dep=instant(date_,a['departure_time'],tz);arr=instant(date_,b['arrival_time'],tz)
 result=dict(route_id=rid,pattern_id=p['id'],schedule_id=s['id'],source_trip_id=s['source_id'],calendar_id=s['calendar_id'],service_date=date_,origin_stop_id=ss,destination_stop_id=es,origin=si[a['stop_id']]['stop_name'],destination=si[b['stop_id']]['stop_name'],departure_time=a['departure_time'],arrival_time=b['arrival_time'],agency_timezone=tz,departure_datetime=dep.isoformat(),arrival_datetime=arr.isoformat(),scheduled_minutes=minutes(b['arrival_time'])-minutes(a['departure_time']),source_ids=s['source_ids'],geometry_available=bool(p.get('geometry')),geometry_class=p.get('geometry_class'),evidence_type='published_timetable',notes='Exact matching original feed stop_time and active calendar; illustrative leg only. Border/transfer/check-in/wait components excluded; no operating reliability observation.')
 if key=='ivt' and rid=='ts_ivt_route_15':result.update(geometry_available=False,geometry_class='unknown',notes=result['notes']+' Direction-specific polyline suppressed after IVT shape-extent audit; source-wide loop does not certify this trip.')
 return result

SC=[]
def scenario(sid,name,route_ids,boarding,direction,timing,cost,transfers,access,unknowns,sources,examples=None,stop_ids=None,crossing_ids=None):
 x=dict(id=sid,name=name,cutoff='2026-11-01',test_service_date=TEST_DATE,status='partial',end_to_end_trip_ready=False,route_ids=route_ids,stop_ids=stop_ids or [],crossing_ids=crossing_ids or [],boarding=boarding,direction=direction,timing=timing,cost=cost,transfers=transfers,eligibility_and_access=access,unknowns=unknowns,source_ids=sources,examples=examples or [],finding='Required passenger questions are answered with sourced values where available and explicit unknowns. Essential gaps prevent a guaranteed complete itinerary.')
 SC.append(x);return x

scenario('scenario_sonora','Mexicali → San Luis Río Colorado, Sonora',
 ['ts_tufesa_reported_mexicali_slrc_plus','ts_tufesa_reported_mexicali_slrc_titanium','ts_tufesa_reported_mexicali_slrc_titanium_doble_piso'],
 'Mexicali coach terminal feature is located, but TUFESA publishes multiple BC offices and the actual selected-trip boarding terminal/bay is unconfirmed. San Luis Costa de Oro stop is unlocated.',
 'Outbound city pair explicitly listed by seller; return direction has its own pattern record but needs dated operator confirmation.',
 'No defensible current departure, duration or headway. Seller summaries conflict between retrievals; do not calculate duration by subtracting Baja and Sonora clock times.',
 'Unknown for a specific date/departure; changing reseller summary prices are not adopted as current fares.',
 'Directness and complete onward through-coach terminus unresolved; no invented San Luis transfer or state-line geometry.',
 'Unrestricted passenger coach category; reservation and wheelchair boarding conditions unknown. Verify exact trip with operator.',
 ['Current operation and dated availability','Actual terminal/bay both ends','State-line corridor and intermediate boarding','Class-specific fare, timetable, full through endpoint and return pattern','Accessibility'],
 ['ts_reservamos_slrc','ts_tufesa','ts_osm_terminals'],stop_ids=['ts_terminal_mexicali','ts_terminal_san_luis_r_o_colorado'])
scenario('scenario_sanfelipe','Mexicali → San Felipe',
 ['ts_abc_reported_mexicali_san_felipe','ts_aguila_reported_mexicali_san_felipe'],
 'Central de Autobuses de Mexicali is located as a terminal feature; San Felipe terminal identity is retained without coordinates. A terminal opening-hours claim is not a departure timetable.',
 'Reported outbound regional service; both operator/return patterns remain currentness-unresolved.',
 'Unknown current departure, operating days, frequency and in-vehicle duration.',
 'Unknown current adult fare and payment method.',
 'No guaranteed bus or transfer is supplied. Actual road path and stopping places are unknown.',
 'Public coach eligibility; booking, luggage, check-in and wheelchair conditions unknown.',
 ['Primary current operator confirmation','Dated outbound/return departures','Exact San Felipe boarding frontage','Fare and duration','Route shape and rural intermediate stops'],
 ['ts_mexicali_secondary','ts_abc_web','ts_aguila_web'],stop_ids=['ts_terminal_mexicali','ts_terminal_san_felipe'])
scenario('scenario_southern_bc','Ensenada → San Quintín',
 ['ts_abc_reported_ensenada_san_quint_n'],
 'Independent source names Riverol1075, Ensenada; exact terminal point/bay is unverified. San Quintín ABC terminal is unlocated; never replaced with a town centroid.',
 'Reported outbound city-pair; source stopping sequence and independent return evidence incomplete.',
 'An undated secondary timetable exists, but no November operating calendar is confirmed. No current departure or running time is promised.',
 'Unknown current fare/payment method.',
 'No transfer asserted; whether a selected coach continues beyond San Quintín and its full marketed endpoint remain unresolved.',
 'Public coach; accessibility, flag-down rules and seat reservation requirements unknown.',
 ['Current calendar and actual departures','All intermediate southern boarding points','Exact boarding coordinates','Fares, accessibility and full through endpoint'],
 ['ts_ensenada_secondary','ts_abc_origins'],stop_ids=['ts_terminal_ensenada','ts_terminal_san_quint_n'])
scenario('scenario_transpeninsular','Tijuana/Ensenada → La Paz, Baja California Sur',
 ['ts_aguila_reported_tijuana_la_paz','ts_abc_reported_ensenada_la_paz','ts_abc_reported_ensenada_cabo_san_lucas'],
 'Tijuana central bus terminal feature is mapped. Ensenada Riverol1075 address and La Paz Malecón terminal identity are retained as unlocated records; exact provider stop must be confirmed.',
 'Outbound marketed segments retained. Return legs are independent unresolved patterns, not automatic reversals.',
 'No November dated coach booking was established. The opened Busbud Águila page showed September22 in content, so its clock times do not certify current service. Overnight arrival date/timezone and total duration unknown.',
 'No current dynamic fare adopted.',
 'State-line road corridor, vehicle change/directness and full through terminus need confirmation. Los Cabos secondary wording does not prove Cabo San Lucas as the endpoint.',
 'Public coach; check-in, baggage and accessibility conditions unknown.',
 ['Dated November bookings both ways','BC–BCS corridor and all jurisdictions/boarding','Actual complete through terminus','Vehicle changes and overnight/timezone elapsed time','Current fares'],
 ['ts_busbud_peninsula','ts_ensenada_secondary','ts_aguila_web','ts_abc_web'],stop_ids=['ts_terminal_tijuana','ts_terminal_ensenada','ts_terminal_la_paz'])

blue=leg('mts','ts_mts_route_510',lambda n:n=='San Ysidro Station',lambda n:n=='UTC Station',headsign='UTC')
scenario('scenario_sanysidro','San Ysidro/PedEast → MTS Blue Line',
 ['ts_mts_route_510','ts_mts_route_910'],
 'Blue Line boards at its published San Ysidro Station platform point, separately from coach bus slips and international inspection. Confirm the northbound headsignUTC or America Plaza; stop/platform accessibility is field-specific in GTFS.',
 'Mexico→US pedestrian entry is separate from a northbound US trolley ride. The return trolley has its own direction and stop pattern.',
 f"Illustrative Monday{TEST_DATE}: Blue UTC trip{blue['source_trip_id']} leaves San Ysidro{blue['departure_time']} and reaches UTC{blue['arrival_time']} ({blue['scheduled_minutes']:g} scheduled minutes, America/Los_Angeles). CBP posts PedEast/SanYsidro24-hour northbound hours; no typical border wait is supplied. Owl910 is a separate dated service, not assumed equivalent to daytime trolley.",
 'MTS adultUSD3. PRONTO includes two-hour transfers; cash exact change on bus and a single-line/route ride without transfers. No Mexican leg fare or immigration/permit fee estimated.',
 'No through vehicle crosses into Mexico. Exact legal walking connection from inspection exit to platform is not certified or drawn; waiting and border inspection remain separate.',
 'Public MTS service; traveler must independently meet immigration/document requirements. Check current CBP page. No guaranteed connection.',
 ['Mexican-side approach service','Exact pedestrian path/exit/platform transfer time','Date-specific border waiting','On-the-day operation/alerts'],
 ['ts_mts_feed','ts_mts_fares','ts_cbp_xml'],examples=[blue],stop_ids=[blue['origin_stop_id'],blue['destination_stop_id']],crossing_ids=['ts_crossing_250401'])
scenario('scenario_pedwest','PedWest → MTS906/907 border-area loop pair',
 ['ts_mts_route_906','ts_mts_route_907'],
 'Virginia Avenue Transit Center and direction-specific MTS stops are separate from PedEast and the Blue platform. Use the selected906/907 stopping pattern; exact pedestrian facility path is not certified.',
 'PedWest northbound entry and southbound return have distinct windows; do not treat the two loop routes as interchangeable.',
 'CBP northbound PedWest hours06:00–14:00; municipal2026 bulletin gives southbound15:00–23:00. A sourceClosed snapshot after-hours does not establish permanent suspension. Exact bus trip selection requires desired destination/time.',
 'MTS adultUSD3 with PRONTO/cash conditions above; Mexican-side transport unknown.',
 'Pedestrian border crossing and US bus are separate. No straight-line transfer or guaranteed onward trolley connection.',
 'Public MTS; legal entry requirements separate. Confirm temporary crossing changes in the relevant direction.',
 ['Legal detailed walking path and transfer duration','Selected906/907 trip and downstream direction','Current crossing alerts and wait'],
 ['ts_mts_feed','ts_mts_fares','ts_cbp_xml','ts_tijuana_crossings'],crossing_ids=['ts_crossing_250407'])

otay=leg('mts','ts_mts_route_225',lambda n:n=='Otay Mesa Transit Center',lambda n:n=='India St & C St',headsign='Downtown')
scenario('scenario_otay','Otay Mesa → downtown San Diego on MTS225',
 ['ts_mts_route_225','ts_mts_route_905','ts_mts_route_909'],
 'Use official Otay Mesa Transit Center stop point and selected headsign. The international pedestrian exit and the transit center are not merged into one stop.',
 'Northbound pedestrian crossing, then whollyUS bus225 towardDowntown; 905/909 are separate useful US feeder alternatives, not assumed transfers.',
 f"Monday{TEST_DATE} published225 example: {otay['departure_time']} Otay Mesa TC →{otay['arrival_time']} IndiaSt&CSt, {otay['scheduled_minutes']:g} scheduled minutes, America/Los_Angeles. CBP posts24-hour northbound passenger/pedestrian facility hours. Running time excludes border queue and walk.",
 'MTS adultUSD3; PRONTO two-hour transfer policy, cash single ride/no transfer. No assumed Mexican fare.',
 'No MTS vehicle crosses into Mexico. Walking route and total interchange time unknown; no guaranteed interchange with905/909.',
 'Public MTS; inspection/documents separate; wheelchair boarding depends on the specific stop/trip fields, not a generic fleet claim.',
 ['Mexican-side approach service','Exact legal walking path and total journey time','Current border wait and service disruptions'],
 ['ts_mts_feed','ts_mts_fares','ts_cbp_xml'],examples=[otay],stop_ids=[otay['origin_stop_id'],otay['destination_stop_id']],crossing_ids=['ts_crossing_250601'])

tecate=leg('mts','ts_mts_route_894',lambda n:n=='Sr 188 & Tecate Mart',lambda n:n=='Parkway Plaza Transit Center',headsign='El Cajon')
scenario('scenario_tecate','Tecate → MTS894 rural connection toward El Cajon',
 ['ts_mts_route_894'],
 'US boarding pointSr188&TecateMart (original stop98117) is explicitly located in officialGTFS. It is distinct from the port entrance. The stop records wheelchair_boarding=no; vehicle accessibility must be checked separately.',
 'After a separate pedestrian crossing, use the published ElCajon-direction894 trip. Do not reverse the Campo/Morena/Tecate branch shapes.',
 f"Illustrative Monday{TEST_DATE}: {tecate['departure_time']} Sr188&TecateMart →{tecate['arrival_time']} ParkwayPlazaTC, {tecate['scheduled_minutes']:g} scheduled minutes, America/Los_Angeles. Tecate northbound passenger/pedestrian hours06:00–22:00. This sparse route is not converted to a made-up headway or expected half-headway wait.",
 'MTS rural894 adultUSD10; reducedUSD5 published in fare chart, eligibility proof required. No ordinaryUSD3 fare assumption.',
 'Port→stop legal walking alignment/time unverified. No guaranteed bus departure after crossing; no invented connection from Baja local taxis/buses.',
 'Public rural MTS service. Specific boarding point is marked inaccessible in GTFS; do not infer accessible interchange from a vehicle alone.',
 ['Legal port-to-stop path and crossing allowance','Mexican approach transport','On-the-day rural operating conditions'],
 ['ts_mts_feed','ts_mts_fares','ts_cbp_xml'],examples=[tecate],stop_ids=[tecate['origin_stop_id'],tecate['destination_stop_id']],crossing_ids=['ts_crossing_250501'])

west=leg('ivt','ts_ivt_route_1',lambda n:n=='Paulin Avenue/3rd Street',lambda n:n=='State Street/7th Street')
scenario('scenario_calexico_west','CalexicoWest → IVT1 toward ElCentro',
 ['ts_ivt_route_1','ts_ivt_route_5','ts_ivt_route_7','ts_ivt_route_8'],
 'US IVT boardingPaulinAvenue/3rdStreet is located independently. CBP announced a temporary pedestrian facility atFirstStreet/HeffernanAvenue fromFebruary2026; verify actual exit and legal route. Do not use the no-loading frontage as a bus boarding point.',
 'Mexicali→US pedestrian entry, then IVT1 towardElCentro;21/31/32 are separately inventoried alternatives with their own dates/directions.',
 f"Monday{TEST_DATE} example: IVT1 trip{west['source_trip_id']} servesPaulin/3rd at{west['departure_time']} andState/7th at{west['arrival_time']} ({west['scheduled_minutes']:g} scheduled minutes). Northbound crossing hours24hours. Geometry is uncertain for source short workings but actual stop times are retained.",
 'IVT published localUSD1 / regionalUSD1.25; the correct selected-trip zone category and total fare are not assigned here. ADA/discount fares have separate conditions.',
 'No guaranteed connection or surveyed walking path between temporary facility and IVT stop. Mexican approach fare unknown.',
 'Public fixed route; discounted senior/disability/Medicare rules require eligibility. Individual stop/vehicle accessibility unknown where unsupported.',
 ['Current temporary facility operation and legal walking path','Correct trip fare zone and transfer rule','Border queue and total trip time','Mexican approach transport'],
 ['ts_ivt_feed','ts_ivt_fares','ts_cbp_xml','ts_calexico_ped_notice'],examples=[west],stop_ids=[west['origin_stop_id'],west['destination_stop_id']],crossing_ids=['ts_crossing_250302'])

east=leg('ivt','ts_ivt_route_15',lambda n:n=='East Port',lambda n:n=='Imperial Valley College')
scenario('scenario_calexico_east','CalexicoEast → IVTBorderExpress',
 ['ts_ivt_route_15'],
 'Board at the actual GTFS EastPort stop, not at an assumed highway shoulder or the Mexican port. The immigration facility and stop remain separate records.',
 'Separate northbound pedestrian entry, then the specificEastPort→ImperialValleyCollege trip. SomeBorderExpress trips only looptoCalexico/return or terminatePaulin; headsign alone is insufficient.',
 f"Monday{TEST_DATE} published example{east['source_trip_id']}: EastPort{east['departure_time']} →ImperialValleyCollege{east['arrival_time']} ({east['scheduled_minutes']:g} scheduled minutes). Northbound facility hours06:00–22:00. Full source loop does not establish this trip's exact traveled geometry; its directional line is suppressed.",
 'ExactBorderExpress fare not established; generalIVT fare table cannot automatically assign a new route category.',
 'No legal pedestrian facility→stop path or transfer time certified. No bus crosses the international boundary. Border waits not included in scheduled running time.',
 'Public service as advertised; accessibility, luggage and exact curb/bay unknown.',
 ['Exact pedestrian entrance/exit and legal path toEastPortstop','BorderExpress fare category','Trip-specific geometry and route variant','Border queue and actual operating conditions'],
 ['ts_ivt_feed','ts_ivt_fares','ts_cbp_xml'],examples=[east],stop_ids=[east['origin_stop_id'],east['destination_stop_id']],crossing_ids=['ts_crossing_250301'])

andrade=leg('ycat','ts_ycat_route_21',lambda n:n=='SR 186 @ Andrade Port of Entry',lambda n:n=='2nd Street @ Gila Street')
dep=instant(TEST_DATE,andrade['departure_time'],'America/Phoenix');california=dep.astimezone(ZoneInfo('America/Los_Angeles'));andrade['departure_at_california_civil_clock']=california.isoformat()
scenario('scenario_andrade','LosAlgodones/Andrade → YCATBlue5 →Yuma',
 ['ts_ycat_route_21'],
 'Use publishedSR186@AndradePortofEntry (source stop509), separately from border inspection. Choose theAndrade-served pattern, not the flex pattern that omitsAndrade unless on-request conditions are met.',
 'After a separateMexico→US pedestrian crossing, ride the publishedQuechanShuttle loop segment onward toDowntownYuma. This is a US bus and does not cross intoMexico.',
 f"Monday{TEST_DATE} example{andrade['source_trip_id']}: Andrade{andrade['departure_time']} →2nd&Gila{andrade['arrival_time']} in agencyAmerica/Phoenix time ({andrade['scheduled_minutes']:g} scheduled minutes). The publishedAndrade departure corresponds to{california.strftime('%H:%M')} California/BajaPacificStandardTime on this date. Northbound port hours06:00–22:00 are localCalifornia time; do not mix these clocks. Actual calendar exceptions include holidays; no weekday extrapolation.",
 'YCAT one-wayUSD2; day-passUSD5 in producer feed. On-request fare/conditions require confirmation; no Mexican fare assigned.',
 'Port-to-stop legal walking path and queue allowance unverified. On-request pickup requires at least30minutes notice toYCAT(928)783-2235; ask driver after boarding for on-request drop-off. Do not assume everyBlue5trip servesAndrade.',
 'Public service. The selected GTFS stop/trip records accessible boarding/vehicle, but the intervening border/sidewalk access has not been certified.',
 ['Legal border exit→stop path/accessibility','On-request trip-specific eligibility/pickup handling','Dated border waiting and service alerts'],
 ['ts_ycat_feed','ts_ycat_blue5','ts_cbp_xml'],examples=[andrade],stop_ids=[andrade['origin_stop_id'],andrade['destination_stop_id']],crossing_ids=['ts_crossing_250201'])

scenario('scenario_cbx','SanDiegoairport/SantaFeDepot →CBX →TIJflight',
 ['ts_mexicoach_cbx_san_diego'],
 'PublishedMexicoach addresses: SANpickup3355AdmiralBolandWay; SantaFeDepot1050KettnerBlvd; CBX2745OtayPacificDrive, SanDiego. Geocoded frontage is approximate; exact bays unknown.',
 'WhollyUSshuttle towardCBX, followed by a separate paid southbound pedestrian bridge crossing intoTIJ. ReturnTIJ→USbridge access has a different flight-related window.',
 'Operator lists clock times for each stop, includingSANtowardCBX08:35,10:35,…20:35. Rows are not indexed into independently verified dated journeys and can conflict; no25-minute shuttle duration or guaranteed flight connection is inferred. Bridge access toMexico is within24hours before flight departure; toUSwithin2hours after landing and before leaving baggageclaim.',
 'Shuttle fare unknown. CBXbridge ticket and airfare are separate; internal hiddenJSprice fields are not a fare source.',
 'Shuttle→bridge→airport are separate movements; no universal minimum check-in/wait allowance or guaranteed through ticket. US buses do not cross intoMexico.',
 'Bridge restricted to eligibleTIJairlinepassengers with boardingpass, separateCBXticket and officialtravel documents. The US shuttle is not automatically restricted by the same rules; confirm operator ticket terms.',
 ['Valid shuttle calendar and trip pairing','Exact boarding bays and terminal walking/check-in times','Shuttle/bridge current prices','Traveler-specific documentation and flight eligibility'],
 ['ts_cbx','ts_cbx_tabs','ts_cbx_access','ts_census','ts_cbp_xml'],stop_ids=['ts_cbx_stop_08d624585cd0','ts_cbx_stop_3b3bcce50377','ts_cbx_stop_e4f680e5812b'],crossing_ids=['ts_crossing_250409'])

flight=IDX['departures_or_frequency_bands']['asg_flight_6809_2026-11-02_ENS_ICD'];ret=IDX['departures_or_frequency_bands']['asg_flight_6838_2026-11-05_ICD_ENS'];fare=next(f for f in D['fares'] if f.get('query_id')==flight['query_id']);retfare=next(f for f in D['fares'] if f.get('query_id')==ret['query_id'])
scenario('scenario_cedros','Ensenada/ElCiprés ↔IsladeCedros onASG',
 ['core_asg_ensenada_cedros_guerrero'],
 'Use distinctEnsenada/ElCiprés andIslaCedrosairport records, not town centroids or GuerreroNegrocity. ExactASGcheck-in desk, baggage acceptance and airport-to-town transport remain unknown.',
 'Separate datedoutboundENS→ICD and inboundICD→ENS offers exist; no unsourcedTijuanaboarding inferred from the longerflightlabelTIJ–ENS–ICD–GRN.',
 f"Published search offers: November2ENS{flight['departure_time']}→ICD{flight['arrival_time']} (100minutes, America/Tijuana; flight{flight['source_flight_number']}); independentNovember5returnICD{ret['departure_time']}→ENS{ret['arrival_time']} (100minutes). Snapshot seat inventory{flight['seats_at_retrieval']}outbound/{ret['seats_at_retrieval']}return, not a reservation or flight operation observation.",
 f"Snapshotadultone-wayquotes: outboundMXN{fare['amount']:g}; returnMXN{retfare['amount']:g}, including displayedtaxes. Prices and seats can change; baggage/check-in/cancellation terms unverified.",
 'Airconnections are schematic airport-to-airport lines, not flight tracks. No guaranteed groundtransfer ontoCedrostownor onwardboat service. SharedflightjourneyIDs preventcounting same-aircraft marketsegments as independentflights.',
 'Public seatbooking shown available atquerytime; check operator eligibility, assistance, identification and check-in rules. Wheelchairvehicle/terminal accessibility unknown.',
 ['Exact check-in desk/deadline','Baggage/assistance/cancellation terms','Island airport↔settlement groundservice','Current seat/price confirmation','Other island-air/boat operators and complete roster'],
 ['core_asg_queries'],examples=[{k:flight[k] for k in ['id','pattern_id','journey_id','query_id','service_date','departure_time','arrival_time','booking_status','seats_at_retrieval']},{k:ret[k] for k in ['id','pattern_id','journey_id','query_id','service_date','departure_time','arrival_time','booking_status','seats_at_retrieval']}],stop_ids=['core_airport_ENS','core_airport_ICD'])
# Record a subtle geography/clock failure rather than a fabricated BCS transfer.
scenario('scenario_guerrero_gateway','ASGGuerreroNegroairport gateway: does it establish aBCSconnection?',
 ['core_asg_ensenada_cedros_guerrero'],
 'GuerreroNegroairport is physically withinBajaCalifornia in the current reference data. GuerreroNegrocity is inBajaCaliforniaSur; do not silently equate airport and city.',
 'ASGoffersENS/ICD/GRNsegments, but an onwardstate-line groundmovement is not established.',
 'Date-specificASGoffer clocks are preserved. GRNtimezone convention is unresolved, so elapsedtime is deliberately null where a naive subtraction would be misleading. Zero online seats means no online inventory, not proof the flight does not operate.',
 'Only actual query-specific nonzero fares are retained. No airport→city groundfare known.',
 'No public airport→GuerreroNegrocity transfer, boat connection orBCSstate-line path is assumed.',
 'Airportflightbooking rules separate from onward groundservice; accessibility/check-in unknown.',
 ['Airport→city public transport','State-line corridor/transfer and travel time','GRNpublishedtimezone convention','Complete onwardfare/boarding and dated availability'],
 ['core_asg_queries'],stop_ids=['core_airport_GRN'])

# Normalize display prose only; stable IDs, URLs, source records and clocks stay intact.
def prose(value):
 replacements={
 'Riverol1075':'Riverol 1075','Portstop':'Port stop','Portof':'Port of','Islade':'Isla de','IslaCedros':'Isla Cedros','Diegoairport':'Diego airport','airlinepassengers':'airline passengers','boardingpass':'boarding pass','officialtravel':'official travel','Cedrosairport':'Cedros airport','Negroairport':'Negro airport','Negrocity':'Negro city','datedoutbound':'dated outbound','Tijuanaboarding':'Tijuana boarding','longerflightlabel':'longer flight label','Snapshotadult':'Snapshot adult','one-wayquotes':'one-way quotes','adultone-way':'adult one-way','seatbooking':'seat booking','displayedtaxes':'displayed taxes','Airconnections':'Air connections','groundtransfer':'ground transfer','Cedrostownor':'Cedros town or','onwardboat':'onward boat','Sharedflightjourney':'Shared flight journey','preventcounting':'prevent counting','marketsegments':'market segments','independentflights':'independent flights','Wheelchairvehicle':'Wheelchair vehicle','groundservice':'ground service','onwardstate':'onward state','groundmovement':'ground movement','elapsedtime':'elapsed time','groundfare':'ground fare','Airportflightbooking':'Airport flight booking','publishedtimezone':'published timezone','onwardfare':'onward fare','atquerytime':'at query time','baggageclaim':'baggage claim','currentness-unresolved':'current operation unresolved'}
 for x,y in replacements.items():value=value.replace(x,y)
 value=re.sub(r'(ASG|CBX|TIJ|ENS|ICD|GRN|MTS|IVT|YCAT|SAN|GTFS|BCS|US|JS)(?=[a-z])',r'\1 ',value)
 value=re.sub(r'(ASG|CBX|TIJ|ENS|ICD|GRN|MTS|IVT|YCAT|SAN|GTFS|BCS|US)(?=[A-Z][a-z])',r'\1 ',value)
 value=re.sub(r'([a-záéíóúñ])([A-ZÁÉÍÓÚÑ])',r'\1 \2',value)
 value=re.sub(r'(?<=[A-Za-z])(?=\d)', ' ',value)
 value=re.sub(r'(?<=\d)(?=(?!st(?:\b|[A-Z])|nd(?:\b|[A-Z])|rd(?:\b|[A-Z])|th(?:\b|[A-Z]))[A-Za-z])',' ',value)
 value=re.sub(r'\s*([→↔])\s*',r' \1 ',value)
 value=value.replace('Ped East','PedEast').replace('Ped West','PedWest').replace('Open Street Map','OpenStreetMap').replace('&',' & ')
 return value
for sc in SC:
 for field in ['name','boarding','direction','timing','cost','transfers','eligibility_and_access','finding']:
  sc[field]=prose(sc[field])
 sc['unknowns']=[prose(x) for x in sc['unknowns']]

# Validate every stable reference in these audit artifacts.
errors=[]
for x in SC:
 for field,table in [('route_ids','routes'),('stop_ids','stops'),('crossing_ids','crossings'),('source_ids','sources')]:
  for ref in x[field]:
   if ref not in IDX[table]:errors.append((x['id'],field,ref))
 for e in x['examples']:
  for field,table in [('route_id','routes'),('pattern_id','route_patterns'),('schedule_id','departures_or_frequency_bands'),('origin_stop_id','stops'),('destination_stop_id','stops'),('calendar_id','service_calendars')]:
   if e.get(field) and e[field] not in IDX[table]:errors.append((x['id'],field,e[field]))
if errors:raise ValueError(errors)
out=dict(metadata=dict(cutoff='2026-11-01',canonical_input='data/canonical.json',canonical_sha256=hashlib.sha256(CAN.read_bytes()).hexdigest(),test_date=TEST_DATE,scenario_count=len(SC),reference_validation_errors=errors,method='Read-only passenger-question audit using canonical IDs and original published stop times/calendar; no journey router, guessed walks, contacts, holds, purchases or field observations.'),scenarios=SC)
(R/'PASSENGER_SCENARIOS.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
with (R/'PASSENGER_SCENARIOS.csv').open('w',newline='',encoding='utf-8') as f:
 keys=['id','name','status','end_to_end_trip_ready','route_ids','boarding','direction','timing','cost','transfers','eligibility_and_access','unknowns','source_ids'];w=csv.DictWriter(f,fieldnames=keys);w.writeheader()
 for x in SC:w.writerow({k:json.dumps(x[k],ensure_ascii=False) if isinstance(x[k],(list,dict)) else x[k] for k in keys})
md=['# Passenger scenarios and practical review','',f"Cutoff **2026-11-01**. Ordinary-service examples use **Monday {TEST_DATE}**; the island return example separately uses November 5. These are evidence checks, not booked journeys. **All {len(SC)} scenarios remain partial** because at least one essential boarding, access, timing, fare or transfer fact is missing. Unknown fields are stated explicitly rather than filled with guessed routes or waiting times.",'','The actual canonical input hash and exact schedule/pattern/stop/source IDs are preserved in `PASSENGER_SCENARIOS.json`; a flat review copy is in `PASSENGER_SCENARIOS.csv`. Exact dated agency-feed examples validate the indicated transit leg only. They do not independently confirm a vehicle operated or that the border approach/connection is usable.','', '| Scenario | Result | Main unresolved requirement |','| --- | --- | --- |']
for x in SC:md.append(f"| {x['name']} | Partial | {'; '.join(x['unknowns'][:2])} |")
for x in SC:
 md+=['', '## '+x['name'],'', '**Result:** Partial; a complete usable itinerary is not certified.', '', '**Boarding:** '+x['boarding'], '', '**Direction:** '+x['direction'], '', '**Timing:** '+x['timing'], '', '**Cost:** '+x['cost'], '', '**Transfers:** '+x['transfers'], '', '**Eligibility and accessibility:** '+x['eligibility_and_access'], '', '**Missing essentials:** '+ '; '.join(x['unknowns'])+'.', '', '**Stable route IDs:** '+', '.join('`'+r+'`' for r in x['route_ids'])+'.', '', '**Sources:** '+', '.join('['+('ASG public dated flight search, November 1–28' if s=='core_asg_queries' else IDX['sources'][s].get('title',s))+']('+IDX['sources'][s]['url']+')' for s in x['source_ids'])+'.']
 if x['examples']:
  md+=['', '**Exact example record IDs:** '+', '.join('`'+e.get('schedule_id',e.get('id',''))+'`' for e in x['examples'])+'.']
md += ['', '## Source-feed distribution check', '', 'MTS and IVT explicitly permit use/reproduction/redistribution in their current developer/data agreements, subject to retained ownership, warranty and no-logo terms. YCAT feed redistribution permission was not established; **exclude the raw YCAT input-feed extract from the delivered ZIP**, while retaining its producer URL, checksum, validation report, retrieval instructions and attributed normalized factual records with the unresolved-rights note. The validator can be rerun locally after fetching the producer archive. Do not declare the whole compilation freely licensed.', '', '[MTS agreement](https://www.sdmts.com/business-center/app-developers/terms-and-conditions), [IVT agreement](https://www.ivtransit.com/policies/gtfs-data).', '']
(R/'PASSENGER_SCENARIOS.md').write_text('\n'.join(md))
print(json.dumps(out['metadata'],indent=2));print([(x['id'],[(e.get('source_trip_id'),e.get('departure_time'),e.get('arrival_time')) for e in x['examples']]) for x in SC])
