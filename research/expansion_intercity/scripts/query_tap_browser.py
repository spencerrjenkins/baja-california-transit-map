import asyncio,json,pathlib,hashlib,time
from playwright.async_api import async_playwright
P=pathlib.Path(__file__).resolve().parents[1]/'cache'
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True);pg=await b.new_page(viewport={'width':1280,'height':1000});out=[]
  async def rr(r):
   if any(h in r.url for h in ['tap.com.mx','venta.odm.com.mx']) and not any(x in r.url for x in ['.js','.css','.png','.jpg','.svg','.woff','.gif']):
    try:
     t=await r.text();f='tap_form_'+hashlib.sha256((r.url+str(time.time_ns())).encode()).hexdigest()[:12]+'.txt';(P/f).write_text(t);out.append(dict(url=r.url,status=r.status,file=f,method=r.request.method,post_data=r.request.post_data))
    except:pass
  pg.on('response',rr)
  try:
   await pg.goto('https://tap.com.mx/appTap5/odm.php',wait_until='domcontentloaded',timeout=40000);await pg.wait_for_timeout(2000);await pg.locator('#origen').select_option(label='Tijuana B.c.'); await pg.wait_for_timeout(3000); print('DESTS',await pg.locator('#destino option').evaluate_all('(els)=>els.map(e=>({value:e.value,text:e.textContent}))')); await pg.locator('#destino').select_option(label='Mexico Cdmx'); await pg.locator('#abreSalida').click(); await pg.locator('.ui-datepicker-calendar a').get_by_text('3',exact=True).click(); print('BEFORE',await pg.locator('input').evaluate_all('(els)=>els.map(e=>({id:e.id,name:e.name,value:e.value}))')); await pg.screenshot(path=str(P/'tap_before_click.png')); await pg.mouse.click(775,175); print('ROUNDTRIP',await pg.locator('input[name=viajeredondo]').get_attribute('value')); await pg.get_by_text('COMPRAR',exact=True).click(); await pg.wait_for_timeout(8000); text=await pg.locator('body').inner_text(); (P/'tap_dated_tijuana_mexico_2026-11-03.txt').write_text(text);print('RESULTURL',pg.url); print(text[:12000]); await pg.screenshot(path=str(P/'tap_dated_result.png'));
  except Exception as e:print(type(e).__name__,str(e)[:2000]); await pg.screenshot(path=str(P/'tap_failure.png'));(P/'tap_failure_dom.html').write_text(await pg.content())
  (P/'tap_dated_manifest.json').write_text(json.dumps(out,indent=2));await b.close()
asyncio.run(main())
