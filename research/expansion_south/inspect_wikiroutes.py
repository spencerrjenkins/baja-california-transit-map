import asyncio,pathlib,json
from playwright.async_api import async_playwright
D=pathlib.Path(__file__).parent/'cache'
async def main():
 async with async_playwright() as p:
  browser=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True)
  page=await browser.new_page()
  responses=[]
  async def record(resp):
   if any(t in resp.url for t in ['api.wikiroutes','/api/','getRoutes','routes/get']):
    try:
     body=await resp.text(); i=len(responses); fn='wikiroutes_response_'+str(i)+'.txt';(D/fn).write_text(body);responses.append({'url':resp.url,'status':resp.status,'path':fn,'size':len(body)});print(resp.status,resp.url[:200],len(body))
    except Exception:pass
  page.on('response',record)
  await page.goto('https://wikiroutes.info/es/ensenada',wait_until='domcontentloaded',timeout=60000)
  await page.wait_for_timeout(12000)
  print((await page.locator('body').inner_text())[-5000:])
  await page.screenshot(path=str(D/'wikiroutes_map.png'),full_page=False)
  (D/'wikiroutes_responses.json').write_text(json.dumps(responses,indent=2));await browser.close()
asyncio.run(main())
