import asyncio,json,pathlib
from playwright.async_api import async_playwright
P=pathlib.Path(__file__).resolve().parents[1]/'private_cache'
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True)
  pg=await b.new_page(viewport={'width':1280,'height':1000})
  await pg.goto('https://www.abc.com.mx/',wait_until='networkidle',timeout=90000)
  print(await pg.get_by_text('De',exact=True).evaluate('(e)=>e.parentElement.outerHTML'))
  await pg.get_by_text('De',exact=True).click()
  await pg.wait_for_timeout(1000)
  print((await pg.locator('body').inner_text())[-14000:])
  print('inputs',await pg.locator('input').evaluate_all('(els)=>els.map(e=>({placeholder:e.placeholder,name:e.name,id:e.id,type:e.type}))'))
  await pg.screenshot(path=str(P/'abc_origin_open.png'),full_page=False)
  await b.close()
asyncio.run(main())
