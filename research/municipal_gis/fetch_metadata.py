import pathlib,subprocess,concurrent.futures,xml.etree.ElementTree as E,json
D=pathlib.Path(__file__).parent;root=E.parse(D/'capabilities.xml');wanted=['rutas_masivo26','rutas_taxi26','rutas_suburbanas26','mxli_rutas_suburbanas','rutas_trans_pub_urb_oct25','mxli_rutas_taxi','ruta_tsu_vallemxl22','transporte_25'];urls={}
for t in root.iter():
 if t.tag.split('}')[-1]!='FeatureType':continue
 d={x.tag.split('}')[-1]:x.text for x in t};name=d.get('Name','').split(':')[-1]
 if name not in wanted:continue
 for x in t:
  if x.tag.split('}')[-1]=='MetadataURL':
   url=list(x.attrib.values())[0]
   if 'outputschema=http%3A%2F%2Fwww.isotc211.org' in url:urls[name]=url.replace('/geovisorcatalogue/','/geovisor/catalogue/');break
def f(pair):
 n,u=pair;p=D/(n+'_metadata.xml');subprocess.run(['curl','-Ls','--max-time','40',u,'-o',str(p)],capture_output=True)
 dates=[];terms=[]
 try:
  rr=E.parse(p)
  for x in rr.iter():
   if x.tag.split('}')[-1]=='CI_Date':dates.append(' '.join(y.text.strip() for y in x.iter() if y.text and y.text.strip()))
   if x.tag.split('}')[-1]=='CharacterString' and x.text and ('license' in x.text.lower() or 'copyright' in x.text.lower()):terms.append(x.text.strip())
 except:pass
 return {'layer':n,'url':u,'publication_date_and_type':dates,'rights':terms}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as e:rows=list(e.map(f,urls.items()))
(D/'metadata_summary.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));print(json.dumps(rows,ensure_ascii=False,indent=2))
