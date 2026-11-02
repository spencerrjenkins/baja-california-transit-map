import asyncio,json,pathlib,hashlib,time
from playwright.async_api import async_playwright
P=pathlib.Path(__file__).resolve().parents[1]/'cache'
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True)
  pg=await b.new_page(viewport={'width':1280,'height':1000});out=[]
  async def rr(r):
   if ('json' in r.headers.get('content-type','')) and 'busbud' in r.url and not any(a in r.url.lower() for a in ['analytics','tracking','sentry','experiment','identify']):
    try:
     t=await r.text();f='busbud_correct_'+hashlib.sha256((r.url+str(time.time_ns())).encode()).hexdigest()[:12]+'.json';(P/f).write_text(t);out.append(dict(url=r.url,status=r.status,file=f,method=r.request.method,post_data=r.request.post_data))
    except:pass
  pg.on('response',rr)
  try:
   await pg.goto('https://www.busbud.com/es-419/autobus-tijuana-la-paz/r/9muc14-9s393w?outbound_date=2026-11-03&adults=1',wait_until='domcontentloaded',timeout=40000);await pg.wait_for_timeout(8000);t=await pg.locator('body').inner_text();(P/'busbud_correct_browser.txt').write_text(t);print(t[:7000])
  except Exception as e:print(type(e).__name__,str(e)[:200])
  (P/'busbud_correct_manifest.json').write_text(json.dumps(out,indent=2));print([(x['url'],x['status']) for x in out]);await b.close()
asyncio.run(main())
