import asyncio,json,pathlib
from playwright.async_api import async_playwright
R=pathlib.Path(__file__).resolve().parents[1];P=R/'private_cache'
async def main():
 async with async_playwright() as p:
  browser=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True)
  context=await browser.new_context(ignore_https_errors=False,viewport={'width':1280,'height':1000})
  page=await context.new_page()
  captures=[]
  async def resp(r):
   # Only public passenger data response, never auth/account/payment payloads.
   if any(s in r.url for s in ['/catalogs/origins','/catalogs/destinations','/itinerary/itinerary','commGetDestinosByOrg','commsalidascnsV3','commsucgeo']):
    try:
     body=await r.text();n='browser_response_'+str(len(captures));(P/(n+'.json')).write_text(body);captures.append({'url':r.url,'status':r.status,'file':n+'.json','bytes':len(body)})
    except Exception:pass
  page.on('response',resp)
  try:
   await page.goto('https://www.abc.com.mx/',wait_until='networkidle',timeout=90000)
   await page.wait_for_timeout(5000)
   (P/'abc_browser_text.txt').write_text(await page.locator('body').inner_text())
   print((await page.locator('body').inner_text())[:14000])
   print('inputs',await page.locator('input').evaluate_all('(els)=>els.map(e=>({placeholder:e.placeholder,name:e.name,type:e.type,id:e.id,value:e.value}))'))
   await page.screenshot(path=str(P/'abc_booking_browser.png'),full_page=False)
  except Exception as e:print(type(e).__name__,str(e)[:200])
  (P/'browser_capture_manifest.json').write_text(json.dumps(captures,indent=2));await browser.close()
asyncio.run(main())
