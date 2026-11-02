"""Public-read source acquisition. Raw caches are not redistribution deliverables."""
import concurrent.futures, subprocess, pathlib, json, hashlib, re
D=pathlib.Path(__file__).parent
base='https://www.mexicali.gob.mx/sitioimip/geovisor/geoserver/'
urls={
 'state_mobility.pdf':'https://www.bajacalifornia.gob.mx/Documentos/coplade/planeacion/programas/Programa%20Sectorial%20de%20Movilidad%20Sustentable.pdf',
 'ensenada_pdu.pdf':'https://copladem.ensenada.gob.mx/planesyprogramas/docs/20240726_PDUCPE_2024-2036_Publicado_POE.pdf',
}
for layer in ['rutas_masivo26','rutas_taxi26','rutas_suburbanas26','mxli_rutas_suburbanas','rutas_trans_pub_urb_oct25','mxli_rutas_taxi','ruta_tsu_vallemxl22','transporte_25']:
 urls[layer+'.geojson']=base+'ows?service=WFS&version=1.0.0&request=GetFeature&typeName='+layer+'&outputFormat=application%2Fjson&srsName=EPSG%3A4326'
s=(D/'rutea.html').read_text()
for slug in re.findall('href="/rutas/([^\"]+)"',s):urls['rutea_'+slug+'.html']='https://ruteamx.app/rutas/'+slug

def f(x):
 n,u=x;p=D/n
 r=subprocess.run(['curl','-Ls','--max-time','80',u,'-o',str(p)],capture_output=True)
 return {'file':n,'url':u,'retrieved_at':'2026-11-01','return_code':r.returncode,'bytes':p.stat().st_size if p.exists() else 0,'sha256':hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None}
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as e:
 rows=list(e.map(f,urls.items()))
(D/'acquisition_log.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));print(json.dumps(rows,ensure_ascii=False,indent=2))
