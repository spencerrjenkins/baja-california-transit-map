"""Inspect only the ordinary public initial trip listing; never select a trip."""
import asyncio,json,pathlib,hashlib,time
from playwright.async_api import async_playwright
P=pathlib.Path(__file__).resolve().parents[1]/'cache'
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True);pg=await b.new_page(viewport={'width':1280,'height':1000});out=[]
  async def rr(r):
   if any(h in r.url for h in ['clickbus','clickonbus']) and ('json' in r.headers.get('content-type','') or any(x in r.url.lower() for x in ['search','trips','availab','depart','route'])) and not any(k in r.url.lower() for k in ['.js','analytics','tracking','.css','datadog']):
    try:
     t=await r.text();f='clickbus_public_'+hashlib.sha256((r.url+str(time.time_ns())).encode()).hexdigest()[:12]+'.txt';(P/f).write_text(t);out.append(dict(url=r.url,status=r.status,file=f,method=r.request.method,post_data=r.request.post_data,request_headers=await r.request.all_headers()))
    except:pass
  pg.on('response',rr)
  try:
   await pg.goto('https://www.clickbus.com.mx/trips?arrival_place=ensenada-bc-%28todas-las-terminales%29&departure_place=tijuana',wait_until='domcontentloaded',timeout=40000);await pg.wait_for_timeout(5000); await pg.get_by_text('SEARCH',exact=True).first.click(); await pg.wait_for_timeout(9000);t=await pg.locator('body').inner_text();(P/'clickbus_searched_text.txt').write_text(t);print(t[:8500]);print('INPUTS',await pg.locator('input,select').evaluate_all('(els)=>els.map(e=>({id:e.id,name:e.name,value:e.value,placeholder:e.placeholder,type:e.type}))'));await pg.screenshot(path=str(P/'clickbus_public.png'))
  except Exception as e:print(type(e).__name__,str(e)[:400])
  (P/'clickbus_searched_manifest.json').write_text(json.dumps(out,indent=2));print([(x['url'],x['status']) for x in out]);await b.close()
asyncio.run(main())
