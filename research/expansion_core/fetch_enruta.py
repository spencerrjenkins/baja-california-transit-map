#!/usr/bin/env python3
"""Read route facts delivered to ordinary public route-detail pages.

No login, private data query, source-code extraction or rate-limit bypass.
Only relevant route/timing/fare/geometry facts are retained; user profiles,
reviews, vehicle positions, photographs and creator identifiers are omitted.
"""
import asyncio
import json
import re
import unicodedata
from pathlib import Path
from playwright.async_api import async_playwright

HERE=Path(__file__).resolve().parent
CACHE=HERE/"cache"
FIELDS={"id","name","start_point","end_point","transport_type","description","created_at","distance_km","duration_hours","start_lat","start_lng","end_lat","end_lng","normal_price","preferential_price","color","is_women_only","is_kids_only","is_free","active","city","schedule_ranges","schedules","route_stops","route_coordinates"}

async def main():
    rows=json.loads((CACHE/"enruta_routes.routes.json").read_text())
    target=CACHE/"enruta_route_facts.json"
    found=json.loads(target.read_text()) if target.exists() else {}
    async with async_playwright() as p:
        browser=await p.chromium.launch(executable_path="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",headless=True)
        context=await browser.new_context(locale="es-MX")
        page=await context.new_page()
        for row in rows:
            rid=row["id"]
            if rid in found:continue
            name=unicodedata.normalize("NFKD",row["name"]).encode("ascii","ignore").decode().lower()
            slug=re.sub("[^a-z0-9]+","-",name).strip("-")
            url=f"https://tijuanaenruta.com/es/rutas/{slug}-{rid}"
            async def capture(response):
                if "/rest/v1/routes?" not in response.url or f"id=eq.{rid}" not in response.url:return
                try:
                    body=await response.json()
                    if isinstance(body,dict) and body.get("id")==rid:
                        found[rid]=dict(url=url,http_status=response.status,facts={k:v for k,v in body.items() if k in FIELDS})
                        target.write_text(json.dumps(found,ensure_ascii=False,indent=2))
                except Exception:pass
            page.on("response",capture)
            try:
                await page.goto(url,wait_until="domcontentloaded",timeout=35000)
                for _ in range(30):
                    if rid in found:break
                    await page.wait_for_timeout(500)
                print(json.dumps(dict(id=rid,found=rid in found,count=len(found))),flush=True)
            except Exception as e:print(json.dumps(dict(id=rid,error=type(e).__name__)),flush=True)
            page.remove_listener("response",capture)
            await page.wait_for_timeout(1200)
        await browser.close()

if __name__=="__main__":asyncio.run(main())
