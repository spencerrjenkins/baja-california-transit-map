import asyncio,json,hashlib,time
from pathlib import Path
from playwright.async_api import async_playwright
P=Path(__file__).resolve().parents[1];C=P/'cache'
URLS=[('busbud_sf_mxl','https://www.busbud.com/es-mx/autobus-san-felipe-mexicali/r/9mw26x-9mvcsg?outbound_date=2026-11-03&adults=1'),('12go_tij_paz','https://12go.asia/en/travel/tijuana/la-paz?date=2026-11-03&people=1')]
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True)
  for name,url in URLS:
   pg=await b.new_page();res=[]
   async def rr(r):
    if ('json' in r.headers.get('content-type','')) and any(h in r.url for h in ['busbud.com','12go.asia']) and not any(h in r.url.lower() for h in ['analytics','tracking','sentry','identify','experiment']):
     try:
      t=await r.text();fn=name+'_'+hashlib.sha256((r.url+str(time.time_ns())).encode()).hexdigest()[:14]+'.json';(C/fn).write_text(t);res.append({'url':r.url,'status':r.status,'file':fn,'method':r.request.method,'post_data':r.request.post_data})
     except:pass
   pg.on('response',rr)
   try:
    r=await pg.goto(url,wait_until='domcontentloaded',timeout=40000);await pg.wait_for_timeout(3500);text=await pg.locator('body').inner_text();(C/(name+'_body.txt')).write_text(text);print(name,r.status,text[:6000])
   except Exception as e:print(name,type(e).__name__,str(e)[:400])
   (C/(name+'_manifest.json')).write_text(json.dumps(res,indent=2));await pg.close()
  await b.close()
asyncio.run(main())
