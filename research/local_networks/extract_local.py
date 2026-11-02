"""Re-extract local factual inventory from cached source pages; no proprietary shapes exported.

Run with Python 3. Source retrieval is deliberately separate from canonical generation.
Pasajero HTML caches are private research inputs, never packaged for redistribution.
"""
from pathlib import Path
import re, json, html, hashlib, datetime

HERE=Path(__file__).resolve().parent
CACHE=HERE/'cache'
CUTOFF='2026-11-01'

def plain(s):
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()

def find(s,rx,default=None):
    m=re.search(rx,s,re.S|re.I)
    return plain(m.group(1)) if m else default

def clock(s):
    m=re.fullmatch(r'\s*(\d{1,2}):(\d{2})\s*(a\.?m\.?|p\.?m\.?)?\s*',s,re.I)
    if not m:return None
    h,mi=int(m[1]),int(m[2]);a=(m[3] or '').replace('.','').lower()
    if a:h=(h%12)+(12 if a=='pm' else 0)
    if h>23 or mi>59:return None
    return f'{h:02d}:{mi:02d}:00'

def main():
    bundle={k:[] for k in ['sources','operators','routes','patterns','stops','schedules','fares','gaps','coverage','field_evidence']}
    bundle['metadata']={'research_cutoff':CUTOFF,'research_window':['2026-11-01','2026-11-28'],'scope':'Tijuana, Playas de Rosarito and Tecate local networks','completeness':'partial; catalog discovery does not establish exhaustive or current operations','excluded_raw_assets':['cache/*'],'rights_policy':'No Pasajero polylines exported; factual inventory and separately sourced points only.'}
    cat=(CACHE/'pasajero.html').read_text()
    codes=sorted(set(re.findall(r'https://www\.pasajeroapp\.com/rutas/([A-Z0-9]+)',cat)))
    cards={}
    for m in re.finditer(r'<a\s[^>]*href="https://www\.pasajeroapp\.com/rutas/([A-Z0-9]+)"(.*?)</a>',cat,re.S):
        cards[m[1]]=m[2]
    bundle['sources'].append({'id':'src_pasajero_catalog','url':'https://www.pasajeroapp.com/rutas','title':'Pasajero public route catalog','retrieved_at':CUTOFF,'publication_date':None,'status':'opened_full_content','rights':'All rights reserved; no license found. Proprietary route shape extraction excluded from distributable data.','notes':f'{len(codes)} linked route records; not a complete government roster.','sha256':hashlib.sha256((CACHE/'pasajero.html').read_bytes()).hexdigest()})
    opseen=set();stops={}
    for code in codes:
        f=CACHE/(code+'.html');url='https://www.pasajeroapp.com/rutas/'+code;sid='src_pasajero_'+code.lower()
        if not f.exists():
            bundle['gaps'].append({'id':'gap_fetch_'+code.lower(),'scope':url,'status':'source_inaccessible','missing':'Route page not cached.','action':'Retrieve underlying catalog page.'});continue
        s=f.read_text()
        title=find(s,r'<h1[^>]*>(.*?)</h1>')
        if not title:
            bundle['gaps'].append({'id':'gap_parse_'+code.lower(),'scope':url,'status':'unresolved','missing':'Route title not parsed.','action':'Inspect cached response and fetch again.'});continue
        header=s.split('<!-- Route Description -->')[0].split('<!-- Route Header -->')[-1]
        vehicle=find(header,r'<span[^>]*class="[^"]*font-bold[^"]*"[^>]*>(.*?)</span>')
        if not vehicle:
            card=cards.get(code,'');vehicle=find(card,r'<span[^>]*>(.*?)</span>','')
        color=find(header,r'fa-palette[^>]*></i>(.*?)</span>')
        descseg=s.split('<!-- Route Description -->')[-1].split('<!-- Schedule and Frequency Info -->')[0]
        desc=find(descseg,r'<p[^>]*>(.*?)</p>','')
        sched=find(s,r'>\s*Horario\s*</p>\s*<p[^>]*>(.*?)</p>')
        freq=find(s,r'>\s*Frecuencia\s*</p>\s*<p[^>]*>(.*?)</p>')
        # Operator names, when actually stated, take precedence over an unknown gremio.
        if 'Suburbaja' in title:opid='op_suburbaja';opname='Suburbaja';mode='regional_bus'
        elif code=='ARBCI1':opid='op_sitt';opname='SITT';mode='trunk_bus'
        elif code.startswith('AV') and ('Violeta' in desc or color and 'violeta' in color.lower()):opid='op_violeta_imos';opname='Transporte Violeta / IMOS';mode='eligibility_bus'
        else:
            vm=re.search(r'data-vehicle-type="([^"]+)"',cards.get(code,''))
            typ=vm[1] if vm else ('taxi' if code.startswith('T') else 'calafia' if code.startswith('C') else 'autobus')
            mode='shared_taxi' if typ=='taxi' else 'calafia' if typ=='calafia' else 'local_bus'
            opid='op_unknown_tijuana_'+mode;opname='Operator / gremio unresolved — Tijuana '+mode.replace('_',' ')
        if opid not in opseen:
            bundle['operators'].append({'id':opid,'name':opname,'timezone':'America/Tijuana','operator_identity_status':'unresolved' if 'unknown' in opid else 'published_brand','source_ids':[sid]});opseen.add(opid)
        pub=None
        dm=re.search(r'Actualizado:\s*(\d{2})/(\d{2})/(\d{4})',desc)
        if dm:pub=f'{dm[3]}-{dm[2]}-{dm[1]}'
        bundle['sources'].append({'id':sid,'url':url,'title':title+' | Pasajero','retrieved_at':CUTOFF,'publication_date':pub,'status':'opened_full_content','evidence_type':'independent_catalog','rights':'All rights reserved; no reuse license identified. Factual route metadata retained; bulk polylines excluded.','sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'notes':'Retrieval date is not operating confirmation. Calendar and field reliability require corroboration.'})
        gm=re.search(r'data-geojson="([^"]+)"',s);sm=re.search(r'data-stops="([^"]+)"',s)
        geo=json.loads(html.unescape(gm[1])) if gm else None
        stoparr=json.loads(html.unescape(sm[1])) if sm else []
        mun=['Tijuana']
        if 'Rosarito' in title:mun.append('Playas de Rosarito')
        if 'Tecate' in title or 'Hongo' in title:mun.append('Tecate')
        rid='tj_'+code.lower();pid=rid+'_catalog_pattern'
        name=title
        ends=re.split(r'\s+-\s+',name,1)
        notes='Independent catalog report; no field observation. '+desc[:240]
        if len(desc)>240:notes+=' [Long description abridged; consult source.]'
        if freq and re.search(r'0:00\s*-\s*0:00',freq):freq=None
        if not sched and not freq:timing='unknown'
        else:timing='reported'
        r={'id':rid,'name':title,'source_route_id':code,'operator_id':opid,'mode':mode,'municipalities':mun,'origin':ends[0] if len(ends)==2 else None,'destination':ends[1] if len(ends)==2 else None,'source_ids':[sid],'service_status':'reported_current_unconfirmed','status_as_of':pub,'notes':notes,'geometry_class':'unknown','livery':color,'vehicle_type':vehicle,'schedule_evidence_type':timing,'schedule_summary':sched,'frequency_original':freq,'wheelchair_accessibility':'unknown','eligibility':'women and children up to 12; confirm program conditions' if mode=='eligibility_bus' else 'general public; specific restrictions unknown','geometry_available_at_source':bool(geo),'geometry_withheld_reason':'Proprietary independent catalog shape; no redistribution license found.' if geo else None,'raw_geometry_local_only':str(f.relative_to(HERE)) if geo else None,'fare_summary':None}
        bundle['routes'].append(r)
        pattern_stops=[]
        for st in stoparr:
            stid='pasajero_stop_'+str(st['id']);loc=st.get('lat') is not None and st.get('lng') is not None
            # Single factual coordinates are not copied geometries; do not infer absent coordinates.
            if stid not in stops:
                stops[stid]={'id':stid,'name':st['name'],'source_stop_id':str(st['id']),'lon':st.get('lng'),'lat':st.get('lat'),'location_precision':'catalog_point_unverified' if loc else 'unlocated','location_type':'named_boarding_or_landmark_unclassified','source_ids':[sid],'wheelchair_accessibility':'unknown','notes':'Catalog may mix a formal stop, street segment, locality and landmark; individual boarding status unverified.'}
            else:
                strec=stops[stid]
                if sid not in strec['source_ids']:strec['source_ids'].append(sid)
                if not strec['lat'] and loc:strec.update(lon=st['lng'],lat=st['lat'],location_precision='catalog_point_unverified')
                elif loc and (strec['lat'],strec['lon'])!=(st['lat'],st['lng']):
                    bundle['gaps'].append({'id':'gap_coord_'+stid+'_'+code.lower(),'scope':stid,'status':'conflict','missing':'Different coordinates published for same source stop ID.','action':'Independently verify boarding position.','source_ids':[sid]})
            pattern_stops.append({'stop_id':stid,'sequence':st.get('order'),'is_timepoint':False,'boarding_restrictions':'unknown'})
        bundle['patterns'].append({'id':pid,'route_id':rid,'direction':'source_order_direction_unspecified','geometry':None,'geometry_class':'unknown','source_ids':[sid],'stops':pattern_stops,'notes':'Ordered list from catalog; route-specific direction not reliably identified; do not reverse into an invented return pattern.'})
        if sched or freq:
            start=end=None
            if sched:
                hh=re.split(r'\s+-\s+',sched)
                if len(hh)==2:start,end=clock(hh[0]),clock(hh[1])
            lo=hi=None
            if freq:
                fm=re.fullmatch(r'(\d+):(\d+)\s*-\s*(\d+):(\d+)',freq)
                if fm:
                    lo=int(fm[1])*60+int(fm[2]);hi=int(fm[3])*60+int(fm[4]);lo=lo or None;hi=hi or None
            bundle['schedules'].append({'id':'sched_'+rid,'route_id':rid,'pattern_id':pid,'evidence_type':'reported','source_ids':[sid],'day_type':'unspecified','start_time':start,'end_time':end,'headway_min_minutes':lo,'headway_max_minutes':hi,'timezone':'America/Tijuana','schedule_original':sched,'frequency_original':freq,'notes':'Catalog report, without verified service dates/day calendar or endpoint direction. Zero frequency is unknown, not instantaneous service.'})
        fs=[]
        for label,key in [('Local','local'),('Ruta','route'),('Estudiante','student')]:
            amt=find(s,r'>\s*Tarifa\s+'+label+r'\s*</p>\s*<p[^>]*>\s*\$([0-9.,]+)\s*</p>')
            if amt is not None:
                value=float(amt.replace(',',''))
                if value==0 and mode!='eligibility_bus':continue
                bundle['fares'].append({'id':'fare_'+rid+'_'+key,'route_id':rid,'amount':value,'currency':'MXN','fare_type':key,'evidence_type':'reported','source_ids':[sid],'eligibility':'student status; conditions unverified' if key=='student' else r['eligibility'],'payment_method':'unknown','valid_from':None,'notes':'Undated independent catalog fare; check operator before travel.'})
                fs.append(f'{label}: {value:g} MXN (reported)')
        r['fare_summary']='; '.join(fs) if fs else None
        bundle['field_evidence'].append({'id':'ev_'+rid+'_catalog','entity_type':'route','entity_id':rid,'field_group':'identity; reported operating window/frequency; fare; ordered named stops','source_ids':[sid],'evidence_type':'reported','retrieved_at':CUTOFF,'interpretation':'Catalog publication checked; does not establish current operation or field observation.'})
    bundle['stops']=list(stops.values())
    bundle['gaps'].append({'id':'gap_pasajero_currentness','scope':'135 linked Pasajero route records','status':'unresolved','missing':'Operator identities, concession roster reconciliation, current operations, calendars, direction-specific timing, independent stop coordinates, reuse license for bulk shapes.','action':'Reconcile each catalog record with current IMOS/operator roster and obtain shape reuse permission or independent licensed/official shape.','source_ids':['src_pasajero_catalog']})
    (HERE/'pasajero_facts.json').write_text(json.dumps(bundle,ensure_ascii=False,indent=2))
    print(json.dumps({k:len(v) for k,v in bundle.items() if isinstance(v,list)}))
    print('located stops',sum(s['lat'] is not None for s in bundle['stops']))

if __name__=='__main__':main()
