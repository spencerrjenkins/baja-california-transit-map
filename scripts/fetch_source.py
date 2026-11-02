#!/usr/bin/env python3
"""Retrieve public research inputs with a persistent, append-only manifest.

Raw input caches are intentionally excluded from the release archive. A fresh
retrieval is an update operation; it must not silently change the cutoff.
"""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]


def fetch(url, name=None, timeout=50):
    key = name or hashlib.sha256(url.encode()).hexdigest()[:16]
    cache = ROOT / "research/core/cache"
    cache.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).isoformat()
    record = {"url": url, "retrieved_at": stamp, "cache_key": key}
    try:
        response = requests.get(url, timeout=timeout,
                                headers={"User-Agent": "BCTransitResearch/1.0 (public-source audit)"})
        record.update(http_status=response.status_code, final_url=response.url,
                      sha256=hashlib.sha256(response.content).hexdigest(),
                      bytes=len(response.content), content_type=response.headers.get("Content-Type"))
        (cache / key).write_bytes(response.content)
    except requests.RequestException as exc:
        record.update(http_status=None, error=str(exc))
        response = None
    with (cache / "manifest.jsonl").open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    return response, record


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--name")
    args = parser.parse_args()
    _, metadata = fetch(args.url, args.name)
    print(json.dumps(metadata, ensure_ascii=False, indent=2))
