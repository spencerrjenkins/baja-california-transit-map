import asyncio,json,hashlib
from pathlib import Path
from playwright.async_api import async_playwright
P=Path(__file__).resolve().parents[1];C=P/'cache'
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True);page=await b.new_page(viewport={'width':1280,'height':1000})
  url='https://viaje.reservamos.mx/search/tijuana/oaxaca-de-juarez/03-nov-26/p/A1/departures/cdo'
  try:
   r=await page.goto(url,wait_until='domcontentloaded',timeout=45000);await page.wait_for_timeout(15000);text=await page.locator('body').inner_text();(C/'costa_offer_browser.txt').write_text(text);await page.screenshot(path=str(C/'costa_offer_browser.png'),full_page=True);print(text[:6000]);(P/'costa_display_check.json').write_text(json.dumps({'url':url,'retrieved_at':'2026-11-03','http_status':r.status,'text_sha256':hashlib.sha256(text.encode()).hexdigest(),'screenshot':'cache/costa_offer_browser.png','notes':'Normal initial listing only; no trip or seat selected.'},indent=2))
  except Exception as e:print(type(e).__name__,str(e)[:200])
  await b.close()
asyncio.run(main())
