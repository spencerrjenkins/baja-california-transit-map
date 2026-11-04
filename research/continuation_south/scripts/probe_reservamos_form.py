import asyncio,json,hashlib,time
from pathlib import Path
from playwright.async_api import async_playwright
P=Path(__file__).resolve().parents[1];C=P/'cache'
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True);pg=await b.new_page();res=[];errors=[]
  pg.on('pageerror',lambda e:errors.append(str(e)))
  async def rr(r):
   if 'one-api.reservamos.mx' in r.url and 'json' in r.headers.get('content-type',''):
    try:
     t=await r.text();fn='reservamos_form_'+hashlib.sha256((r.url+str(time.time_ns())).encode()).hexdigest()[:14]+'.json';(C/fn).write_text(t);res.append({'url':r.url,'status':r.status,'file':fn,'method':r.request.method,'post_data':r.request.post_data,'request_headers':await r.request.all_headers()})
    except:pass
  pg.on('response',rr)
  try:
   await pg.goto('https://viaje.reservamos.mx/search/tijuana/ensenada/03-nov-26/p/A1/departures/tufesa-plus',wait_until='domcontentloaded',timeout=45000);await pg.wait_for_timeout(15000)
   txt=await pg.locator('body').inner_text();(C/'reservamos_form_body.txt').write_text(txt);print(txt[:4500]);print('INPUTS',await pg.locator('input').evaluate_all('(es)=>es.map(e=>({placeholder:e.placeholder,value:e.value,type:e.type}))'));print('ERRORS',errors)
  except Exception as e:print(type(e).__name__,str(e)[:400])
  (C/'reservamos_form_manifest.json').write_text(json.dumps(res,indent=2));print('RESPONSES',[(x['url'],x['status']) for x in res]);await b.close()
asyncio.run(main())
