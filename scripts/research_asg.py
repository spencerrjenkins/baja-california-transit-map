#!/usr/bin/env python3
"""Read-only, seat-availability probes of ASG's public booking search.

SaveData1 stores the search parameters in a session, exactly as the public search
form does. No passenger details, flight selection, hold, or purchase is submitted.
Each origin/destination task owns its own session. Zero price or an empty result
means unavailable online in that query, not proven non-operation.
"""
import concurrent.futures
import hashlib
import json
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "research/core/cache/asg"
CACHE.mkdir(parents=True, exist_ok=True)
START = date(2026, 11, 1)
PAIRS = [(a,b) for a in ["ENS", "ICD", "GRN"] for b in ["ENS", "ICD", "GRN"] if a != b]


def probe_pair(pair):
    origin, destination = pair
    session = requests.Session()
    results = []
    for delta in range(28):
        day = (START + timedelta(days=delta)).isoformat()
        file = CACHE / f"{origin}_{destination}_{day}.json"
        if file.exists():
            results.append(json.loads(file.read_text()))
            continue
        record = {"origin": origin, "destination": destination, "query_date": day,
                  "retrieved_at": datetime.now(timezone.utc).isoformat(),
                  "url": "https://www.asg.com.mx/api/api.php",
                  "method": "public search form / BuscarVuelosSemanaSession"}
        try:
            first = session.get(record["url"], params={"cmd":"SaveData1", "Tipo":0,
                "Origen":origin, "Destino":destination, "FechaSalida":day,
                "FechaRegreso":day, "ADTs":1, "CHDs":0, "INFs":0}, timeout=35)
            first.raise_for_status()
            response = session.get(record["url"], params={"cmd":"BuscarVuelosSemanaSession", "Salida":1}, timeout=45)
            response.raise_for_status()
            record.update(response=response.json(), http_status=response.status_code,
                          sha256=hashlib.sha256(response.content).hexdigest())
        except (requests.RequestException, ValueError) as exc:
            record["error"] = str(exc)
        file.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
        results.append(record)
        time.sleep(0.12)
    return results


if __name__ == "__main__":
    records = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        for rows in executor.map(probe_pair, PAIRS):
            records.extend(rows)
            flights = sum(len(r.get("response",{}).get("data",{}).get("ida",{}).get("vuelos",[])) for r in rows)
            print(rows[0]["origin"], rows[0]["destination"], len(rows), "queries", flights, "offers", flush=True)
    (ROOT / "research/core/asg_booking_queries.json").write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding="utf-8")
