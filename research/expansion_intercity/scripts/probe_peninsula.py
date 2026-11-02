import asyncio,json,pathlib,hashlib
from playwright.async_api import async_playwright
P=pathlib.Path(__file__).resolve().parents[1]/'cache'
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True)
  async def probe(n,u,cert=False):
   ctx=await b.new_context(ignore_https_errors=cert);pg=await ctx.new_page();res=[]
   async def rr(r):
    if ('json' in r.headers.get('content-type','')) and any(h in r.url for h in ['busbud','12go','abc','aguila','geb.']):
     try:
      t=await r.text();fn=n+'_'+hashlib.sha256(r.url.encode()).hexdigest()[:12]+'.json';(P/fn).write_text(t);res.append({'url':r.url,'status':r.status,'file':fn,'method':r.request.method,'post_data':r.request.post_data})
     except:pass
   pg.on('response',rr)
   try:
    await pg.goto(u,wait_until='domcontentloaded',timeout=45000);await pg.wait_for_timeout(7000);t=await pg.locator('body').inner_text();(P/(n+'_browser.txt')).write_text(t);print(n,t[:3000])
   except Exception as e:print(n,type(e).__name__,str(e)[:80])
   (P/(n+'_manifest.json')).write_text(json.dumps(res,indent=2));await ctx.close()
  await asyncio.gather(probe('busbud','https://www.busbud.com/es/autobus-tijuana-la-paz/r/9mubbj-9s51pv'),probe('12go','https://12go.asia/en/travel/tijuana/la-paz?date=2026-11-03&people=1'),probe('aguila','https://autobusesaguila.com/',True))
  await b.close()
asyncio.run(main())
