import asyncio,json,pathlib
from playwright.async_api import async_playwright
P=pathlib.Path(__file__).resolve().parents[1]/'cache'
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True);pg=await b.new_page();await pg.goto('https://tap.com.mx/appTap5/odm.php',wait_until='domcontentloaded',timeout=40000);await pg.wait_for_timeout(2000);q=await pg.locator('#origen option').evaluate_all('(els)=>els.map(e=>({code:e.value,name:e.textContent}))');(P/'tap_current_origin_options.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print(len(q));await b.close()
asyncio.run(main())
