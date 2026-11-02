#!/usr/bin/env python3
"""Read-only dated searches reproducing TAP's ordinary public booking form.
Stops at the first schedule/price listing. Never opens a trip, selects seats,
reserves, buys, enters traveler details, or uses a personal browser profile.
"""
import requests,json,hashlib,datetime,time,concurrent.futures,threading
LOCAL=threading.local()
from urllib.parse import parse_qsl
from zoneinfo import ZoneInfo
from pathlib import Path
P=Path(__file__).resolve().parents[1];C=P/'cache';URL='https://venta.odm.com.mx/odm/PASO1/'
# Exact field order and duplicate brand fields came from the normal public UI.
TEMPLATE=parse_qsl('origenCode=TIJ&destinoCode=MEX&fechSalida=03%2F11%2F2026&fechRegreso=_&adultos=1&menores=0&senectud=&estudiantes=&profesores=0&origenText=Tijuana+B.c.&destinoText=Mexico+Cdmx&viajeredondo=1&promociones=1&marca=ODM&version=escritorio&reservacionText=_&version=&marca=TAP&reservacionText=_',keep_blank_values=True)
def go(job):
 o,d,dt,oname,dname=job
 if not __import__('re').fullmatch('[A-Z0-9]{2,4}',o) or not __import__('re').fullmatch('[A-Z0-9]{2,4}',d):raise ValueError('Invalid public city code; do not execute')
 key=hashlib.sha256('|'.join([o,d,dt]).encode()).hexdigest()[:16];stem='tap_query_'+key;mf=C/(stem+'_meta.json')
 if mf.exists():return json.loads(mf.read_text())
 date=datetime.date.fromisoformat(dt).strftime('%d/%m/%Y');start=datetime.datetime.now(datetime.timezone.utc);m=dict(id='ei_'+stem,origin_code=o,destination_code=d,origin=oname,destination=dname,service_date=dt,public_frontend='https://tap.com.mx/',public_query_endpoint=URL+'RecuperaCorridas.aspx',request_start_utc=start.isoformat(),retrieved_at=start.astimezone(ZoneInfo('America/Los_Angeles')).date().isoformat(),evidence_type='dated_booking_query')
 try:
  s=getattr(LOCAL,'session',None)
  if s is None:
   s=requests.Session();s.headers.update({'User-Agent':'Baja California public transit research / anonymous schedule queries','Referer':'https://tap.com.mx/'});LOCAL.session=s
  vals={'origenCode':o,'destinoCode':d,'fechSalida':date,'origenText':oname,'destinoText':dname};fields=[(k,vals.get(k,v)) for k,v in TEMPLATE]
  sid=getattr(LOCAL,'search_session',None)
  if sid is None:
   a=s.post(URL+'paso1.aspx',data=fields,timeout=35);m['initial_status']=a.status_code
   if not a.ok:raise ValueError('Public initial search page unavailable')
   cs=s.get(URL+'CreaSesion.aspx',timeout=35);sid=cs.text.strip();m['session_status']=cs.status_code;LOCAL.search_session=sid
  if sid:
   if not sid.isdigit():raise ValueError('Ordinary anonymous search session unavailable')
   body={'salidaCode':o,'regresoCode':d,'salida':date,'adultos':'1','senectud':'','menores':'0','estudiantes':'','profesores':'0','V1_V2':'V1','consecutivo':sid,'modo':'1','claveServico':''}
   z=s.post(URL+'RecuperaCorridas.aspx',data=body,timeout=35);m['results_status']=z.status_code;m['result_file']=stem+'_results.json';(C/m['result_file']).write_bytes(z.content)
   try:
    raw=z.json();rows=[r for r in raw if __import__('re').fullmatch(r'\d{2}:\d{2}',str(r.get('HoraSalida','')).strip()) and str(r.get('DescripcionEmpresaCorrida','')).strip() not in ['', '0']] if isinstance(raw,list) else [];m['trip_count']=len(rows);m['raw_row_count']=len(raw) if isinstance(raw,list) else 0;m['actual_operator_names']=sorted(set(r.get('DescripcionEmpresaCorrida','').strip() for r in rows))
   except ValueError:m['trip_count']=0;m['parse_status']='not_json'
  m['outcome']='dated_schedule_price_offers_returned_seat_availability_not_verified' if m.get('trip_count') else 'no_result_or_search_failed_not_no_service'
 except Exception as e:m['outcome']='search_error_not_operating_status';m['error']=str(e)
 m['request_end_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();mf.write_text(json.dumps(m,ensure_ascii=False,indent=2));print(o,d,dt,m.get('trip_count'),m.get('actual_operator_names'),flush=True);time.sleep(.25);return m
if __name__=='__main__':
 print(go(('TIJ','MEX','2026-11-03','Tijuana B.c.','Mexico Cdmx')))
