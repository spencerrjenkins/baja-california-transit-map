"""Inspect only the ordinary Aguila public form; stop on publisher limits."""
import asyncio,json,hashlib,time
from pathlib import Path
from playwright.async_api import async_playwright
P=Path(__file__).resolve().parents[1];C=P/'cache'
async def main():
 async with async_playwright() as p:
  browser=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True)
  pg=await browser.new_page();events=[];stop=False
  async def capture(r):
   nonlocal stop
   if any(h in r.url for h in ['execute-api','strapi4-prod']):
    try:
     body=await r.body();fn='aguila_ordinary_'+hashlib.sha256((r.url+str(time.time_ns())).encode()).hexdigest()[:14]+'.json';(C/fn).write_bytes(body)
     if r.status in [401,403,429] or b'retry later' in body.lower():stop=True
     events.append(dict(url=r.url,status=r.status,file=fn,method=r.request.method,post_data=r.request.post_data))
    except Exception:pass
  pg.on('response',capture)
  try:
   r=await pg.goto('https://autobusesaguila.com/',wait_until='domcontentloaded',timeout=40000);await pg.wait_for_timeout(4000)
   text=await pg.locator('body').inner_text();print('STATUS',r.status,'BODY',text[:2500]);print('INPUTS',await pg.locator('input').evaluate_all('(els)=>els.map(e=>({placeholder:e.placeholder,name:e.name,id:e.id,value:e.value,type:e.type}))'))
   if stop or any(w in text.lower() for w in ['waf block','access denied','retry later']):print('PUBLISHER_STOP');return
   origin=pg.locator('input').first;await origin.fill('MEXICALI');await pg.wait_for_timeout(1000);print('ORIGIN OPTIONS',await pg.locator('mat-option').all_inner_texts())
   if stop:return
   await pg.locator('mat-option').filter(has_text='MEXICALI, BC').first.click(timeout=5000);await pg.wait_for_timeout(1200)
   print('AFTER ORIGIN',await pg.locator('input').evaluate_all('(els)=>els.map(e=>({placeholder:e.placeholder,name:e.name,id:e.id,value:e.value,type:e.type}))'))
   print('BODY2',(await pg.locator('body').inner_text())[:3000]);print('BUTTONS',await pg.locator('button').all_inner_texts())
   await pg.screenshot(path=str(C/'aguila_ordinary.png'),full_page=False)
  except Exception as e:print(type(e).__name__,str(e)[:600])
  finally:
   (C/'aguila_ordinary_manifest.json').write_text(json.dumps(events,indent=2));print('EVENTS',[{k:v for k,v in e.items() if k!='post_data'} for e in events]);await browser.close()
asyncio.run(main())
