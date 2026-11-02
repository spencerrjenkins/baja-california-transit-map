import asyncio,json,pathlib,hashlib,time
from playwright.async_api import async_playwright
P=pathlib.Path(__file__).resolve().parents[1]/'cache'
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless=True);pg=await b.new_page(viewport={'width':1280,'height':1000});out=[]
  async def rr(r):
   if 'tap.com.mx' in r.url and (any(x in r.url for x in ['filtradoDestinos','corridas','itiner','salidas','compra','viajes','Corridas','Salidas']) or 'json' in r.headers.get('content-type','')):
    try:
     t=await r.text();f='tap_form_'+hashlib.sha256((r.url+str(time.time_ns())).encode()).hexdigest()[:12]+'.txt';(P/f).write_text(t);out.append(dict(url=r.url,status=r.status,file=f,method=r.request.method,post_data=r.request.post_data))
    except:pass
  pg.on('response',rr)
  try:
   await pg.goto('https://tap.com.mx/appTap5/odm.php',wait_until='domcontentloaded',timeout=40000);await pg.wait_for_timeout(2000);print('FORM',await pg.locator('input,select,button').evaluate_all('(els)=>els.map(e=>({tag:e.tagName,text:e.innerText,placeholder:e.placeholder,name:e.name,id:e.id,value:e.value,type:e.type}))'));print((await pg.locator('body').inner_text())[:5000]);
  except Exception as e:print(type(e).__name__,str(e)[:200])
  (P/'tap_form_manifest.json').write_text(json.dumps(out,indent=2));await b.close()
asyncio.run(main())
