import asyncio,json,pathlib,hashlib
from playwright.async_api import async_playwright
P=pathlib.Path(__file__).resolve().parents[1]/'cache'
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True)
  pg=await b.new_page(viewport={'width':1280,'height':1000});res=[]
  async def rr(r):
   if 'one-api.reservamos.mx' in r.url and 'json' in r.headers.get('content-type',''):
    try:
     t=await r.text();f='seller_response_'+hashlib.sha256((r.url+str(__import__('time').time_ns())).encode()).hexdigest()[:14]+'.json';(P/f).write_text(t);res.append(dict(url=r.url,status=r.status,file=f,size=len(t),method=r.request.method,post_data=r.request.post_data,request_headers=await r.request.all_headers()))
    except:pass
  pg.on('response',rr)
  try:
   await pg.goto('https://viaje.reservamos.mx/search/tijuana/ensenada/03-nov-26/p/A1/departures/tufesa-plus',wait_until='domcontentloaded',timeout=45000);await pg.wait_for_timeout(10000);t=await pg.locator('body').inner_text();(P/'seller_browser_text.txt').write_text(t);print(t[:7000])
  except Exception as e:print(type(e).__name__,str(e)[:200])
  (P/'seller_browser_manifest.json').write_text(json.dumps(res,indent=2));print(json.dumps([{k:v for k,v in x.items() if k in ['url','status','file','method','post_data']} for x in res],indent=2));await b.close()
asyncio.run(main())
