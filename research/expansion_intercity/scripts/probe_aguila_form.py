import asyncio,json,pathlib,hashlib,time
from playwright.async_api import async_playwright
P=pathlib.Path(__file__).resolve().parents[1]/'cache'
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True)
  ctx=await b.new_context(ignore_https_errors=True);pg=await ctx.new_page();res=[]
  async def rr(r):
   if any(h in r.url for h in ['execute-api','strapi4-prod']):
    try:
     t=await r.text();fn='aguila_form_'+hashlib.sha256((r.url+str(time.time_ns())).encode()).hexdigest()[:14]+'.json';(P/fn).write_text(t);res.append({'url':r.url,'status':r.status,'file':fn,'method':r.request.method,'post_data':r.request.post_data,'headers':await r.request.all_headers()})
    except:pass
  pg.on('response',rr)
  try:
   await pg.goto('https://autobusesaguila.com/',wait_until='domcontentloaded',timeout=45000);await pg.wait_for_timeout(4000)
   print(await pg.locator('input').evaluate_all('(els)=>els.map(e=>({placeholder:e.placeholder,name:e.name,id:e.id,value:e.value,type:e.type}))'))
   inp=pg.locator('input').first;await inp.fill('TIJUANA');await pg.wait_for_timeout(1200);print((await pg.locator('body').inner_text())[:5000])
   print('OPTIONS',await pg.locator('mat-option').all_inner_texts())
   await pg.locator('mat-option').first.click();await pg.wait_for_timeout(1500)
   print('AFTER',await pg.locator('input').evaluate_all('(els)=>els.map(e=>({placeholder:e.placeholder,name:e.name,id:e.id,value:e.value,type:e.type}))'))
  except Exception as e:print(type(e).__name__,str(e)[:400])
  (P/'aguila_form_manifest.json').write_text(json.dumps(res,indent=2));print([(x['url'],x['status']) for x in res]);await b.close()
asyncio.run(main())
