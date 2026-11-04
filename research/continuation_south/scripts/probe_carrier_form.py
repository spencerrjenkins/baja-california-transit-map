import asyncio,json,hashlib,time
from pathlib import Path
from playwright.async_api import async_playwright
P=Path(__file__).resolve().parents[1];C=P/'cache'
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True)
  pg=await b.new_page();res=[]
  async def rr(r):
   if any(h in r.url for h in ['execute-api','strapi4-prod']):
    try:
     t=await r.text();fn='abc_form_'+hashlib.sha256((r.url+str(time.time_ns())).encode()).hexdigest()[:14]+'.json';(C/fn).write_text(t);res.append({'url':r.url,'status':r.status,'file':fn,'method':r.request.method,'post_data':r.request.post_data})
    except:pass
  pg.on('response',rr)
  try:
   await pg.goto('https://www.abc.com.mx/',wait_until='domcontentloaded',timeout=45000);await pg.wait_for_timeout(2000)
   print('INPUTS',await pg.locator('input').evaluate_all('(els)=>els.map(e=>({placeholder:e.placeholder,name:e.name,id:e.id,value:e.value,type:e.type}))'))
   print('TEXT',(await pg.locator('body').inner_text())[:1600])
   inp=pg.locator('input[placeholder]').first;await inp.fill('MEXICALI');await pg.wait_for_timeout(800)
   print('OPTIONS',await pg.locator('mat-option').all_inner_texts())
   print('TEXT2',(await pg.locator('body').inner_text())[:2000])
   await pg.screenshot(path=str(C/'abc_form.png'),full_page=False)
  except Exception as e:print(type(e).__name__,str(e)[:500])
  (C/'abc_form_manifest.json').write_text(json.dumps(res,indent=2));print('RESPONSES',[(x['url'][:200],x['status']) for x in res]);await b.close()
asyncio.run(main())
