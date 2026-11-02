import asyncio,json,pathlib
from playwright.async_api import async_playwright
P=pathlib.Path(__file__).resolve().parents[1]/'cache'
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True)
  pg=await b.new_page(viewport={'width':1280,'height':1000});res=[]
  async def rr(r):
   if 'wsrestweb' in r.url.lower():
    try:
     t=await r.text();f='storefront_response_'+str(len(res))+'.json';(P/f).write_text(t);res.append(dict(url=r.url,status=r.status,file=f))
    except:pass
  pg.on('response',rr)
  try:
   await pg.goto('https://store.tufesa.com.mx/v3/',wait_until='domcontentloaded',timeout=45000);await pg.wait_for_timeout(5000);t=await pg.locator('body').inner_text();(P/'storefront_text.txt').write_text(t);print(t[:4000]);print(await pg.locator('input').evaluate_all('(els)=>els.map(e=>({placeholder:e.placeholder,name:e.name,id:e.id,value:e.value,type:e.type}))'))
  except Exception as e:print(type(e).__name__,str(e)[:200])
  (P/'storefront_manifest.json').write_text(json.dumps(res,indent=2));await b.close()
asyncio.run(main())
