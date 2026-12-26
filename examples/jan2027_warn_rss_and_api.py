#!/usr/bin/env python3
"""Fetch the live January 2027 US WARN wave brief, sector explorer preview, and state RSS feed.

Zero external dependencies (Python 3 stdlib only). Works free without a key for public previews
and RSS feeds, or pass AILAYOFFS_API_KEY (free 30-day key via POST https://ailayoffs.org/api/v1/keys
or self-serve $99/mo CSV & API Data Pass at https://ailayoffs.org/pricing#pro-plans) for full
keyed /api/v1/sector-explorer and /api/v1/recruiting-feed access (up to 1,000 rows/call).
"""

import json
import os
import urllib.request
import xml.etree.ElementTree as ET

BASE = "https://ailayoffs.org"
API_KEY = os.environ.get("AILAYOFFS_API_KEY", "").strip()
UA = {"User-Agent": "ailayoffs-jan2027-example/1.0"}


def fetch_text(url: str, headers: dict | None = None) -> str:
    req = urllib.request.Request(url, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8")


def main() -> None:
    # 1. Live 2026-2027 WARN wave brief (Markdown, free, CC BY 4.0)
    brief = fetch_text(f"{BASE}/api/briefs/2027-warn-wave")
    print("=== LIVE 2027 WARN WAVE BRIEF (TOP LINES) ===")
    print("\n".join(brief.splitlines()[:10]))
    print()

    # 2. Sector explorer (public 20-row preview or keyed 200-row feed)
    if API_KEY:
        sec_url = f"{BASE}/api/v1/sector-explorer?window=jan-2027&limit=200"
        sec_headers = {"Authorization": f"Bearer {API_KEY}"}
    else:
        sec_url = f"{BASE}/api/sector-explorer?window=jan-2027"
        sec_headers = {}
    data = json.loads(fetch_text(sec_url, sec_headers))
    items = data.get("items", [])
    print(f"=== JANUARY 2027 SECTOR EXPLORER ({len(items)} shown / {data.get('totalMatching', len(items))} matching) ===")
    for row in items[:5]:
        print(f"- {row.get('companyName')} | {row.get('state') or row.get('country')} | workers={row.get('workersAffected')} | date={row.get('effectiveDate') or row.get('filedDate') or row.get('recordedDate')}")
    print()

    # 3. Parse live California WARN RSS 2.0 feed (all 48 states available in /warn-notices/feeds.opml)
    rss_xml = fetch_text(f"{BASE}/warn-notices/california/feed.xml")
    root = ET.fromstring(rss_xml)
    print("=== LATEST CALIFORNIA WARN RSS ITEMS ===")
    for item in root.findall("./channel/item")[:5]:
        print(f"- {item.findtext('title')} ({item.findtext('pubDate')})")


if __name__ == "__main__":
    main()
