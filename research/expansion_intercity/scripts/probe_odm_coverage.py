import asyncio,json,pathlib,hashlib,time
from playwright.async_api import async_playwright
P=pathlib.Path(__file__).resolve().parents[1]/'cache'
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True);pg=await b.new_page(viewport={'width':1280,'height':1000});out=[]
  async def rr(r):
   if 'odm.com.mx' in r.url and not any(x in r.url for x in ['.js','.css','.png','.jpg','.svg','.gif','.woff','analytics']):
    try:
     t=await r.text();f='odm_coverage_'+hashlib.sha256((r.url+str(time.time_ns())).encode()).hexdigest()[:12]+'.txt';(P/f).write_text(t);out.append(dict(url=r.url,status=r.status,file=f,method=r.request.method,post_data=r.request.post_data))
    except:pass
  pg.on('response',rr)
  try:
   await pg.goto('https://www.odm.com.mx/cobertura-odm.php',wait_until='domcontentloaded',timeout=40000);await pg.wait_for_timeout(5000);print((await pg.locator('body').inner_text())[:5000]);print('SELECT',await pg.locator('select').evaluate_all('(els)=>els.map(e=>({id:e.id,options:[...e.options].map(x=>({value:x.value,text:x.textContent}))}))'))
  except Exception as e:print(type(e).__name__,str(e)[:200])
  (P/'odm_coverage_manifest.json').write_text(json.dumps(out,indent=2));print([(r['url'],r['status']) for r in out]);await b.close()
asyncio.run(main())
