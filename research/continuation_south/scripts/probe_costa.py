import asyncio,json,hashlib,time
from pathlib import Path
from playwright.async_api import async_playwright
P=Path(__file__).resolve().parents[1];C=P/'cache'
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True)
  pg=await b.new_page(viewport={'width':1280,'height':1000});res=[]
  async def rr(r):
   if 'json' in r.headers.get('content-type','') and not any(s in r.url for s in ['analytics','facebook','googletag','google-analytics','doubleclick']):
    try:
     t=await r.text();fn='costa_'+hashlib.sha256((r.url+str(time.time_ns())).encode()).hexdigest()[:14]+'.json';(C/fn).write_text(t);res.append({'url':r.url,'status':r.status,'file':fn,'method':r.request.method,'post_data':r.request.post_data})
    except:pass
  pg.on('response',rr)
  try:
   await pg.goto('https://autobusescostadeoro.com/',wait_until='domcontentloaded',timeout=40000);await pg.wait_for_timeout(2500)
   txt=await pg.locator('body').inner_text();(C/'costa_home.txt').write_text(txt);print(txt[:4500]);print('INPUTS',await pg.locator('input,select').evaluate_all('(els)=>els.map(e=>({tag:e.tagName,placeholder:e.placeholder,name:e.name,id:e.id,value:e.value,type:e.type,options:e.options?[...e.options].map(x=>({text:x.text,value:x.value})):null}))'))
   print('FRAMES',[(f.name,f.url) for f in pg.frames]);print('LINKS',await pg.locator('a').evaluate_all('(es)=>es.map(x=>[x.textContent,x.href]).filter(x=>x[0].includes("viaje")||x[0].includes("Taquilla"))'))
  except Exception as e:print(type(e).__name__,str(e)[:400])
  (C/'costa_manifest.json').write_text(json.dumps(res,indent=2));print('RESPONSES',[(x['url'],x['status']) for x in res]);await b.close()
asyncio.run(main())
