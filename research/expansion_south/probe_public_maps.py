import asyncio,pathlib,json
from playwright.async_api import async_playwright
D=pathlib.Path(__file__).parent/'cache'
async def main():
 async with async_playwright() as p:
  browser=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True)
  results=[]
  for name,url in [('wikim393','https://wikiroutes.info/es/ensenada?routes=42393'),('wikim401','https://wikiroutes.info/es/ensenada?routes=42401')]:
   page=await browser.new_page(viewport={'width':1440,'height':1000});responses=[]
   async def record(resp):
    if resp.request.resource_type in ['xhr','fetch'] and 'wikiroutes.info' in resp.url:
     try:
      body=await resp.text();i=len(responses);fn=f'{name}_response_{i}.txt';(D/fn).write_text(body);responses.append({'url':resp.url,'status':resp.status,'path':fn,'size':len(body)})
     except Exception:pass
   page.on('response',record)
   try:
    await page.goto(url,wait_until='domcontentloaded',timeout=45000);await page.wait_for_timeout(1500)
    if await page.get_by_text('Mostrar mapa',exact=True).count():
     await page.get_by_text('Mostrar mapa',exact=True).click()
    await page.wait_for_timeout(10000)
    body=await page.locator('body').inner_text();(D/(name+'_body.txt')).write_text(body);await page.screenshot(path=str(D/(name+'_browser.png')))
    print(name,body[:4000],responses)
   except Exception as e:print(name,str(e))
   results.append({'name':name,'url':url,'responses':responses});await page.close()
  (D/'public_map_responses.json').write_text(json.dumps(results,indent=2));await browser.close()
asyncio.run(main())
