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
    # The structured brief has a state-month table in the current edition.
    brief = json.loads(fetch_text(f"{BASE}/api/briefs/2027-warn-wave?format=json"))
    for entry in brief.get("monthly_by_state", []):
        if entry["month"] == "2027-01":
            print(entry["state"], entry["warn_notices"], entry["workers_stated"])

    # 2. Sector explorer (public 20-row preview or keyed feed, subject to plan limit)
    if API_KEY:
        sec_url = f"{BASE}/api/v1/sector-explorer?window=jan-2027&stream=warn&limit=1000"
        sec_headers = {"Authorization": f"Bearer {API_KEY}"}
    else:
        sec_url = f"{BASE}/api/sector-explorer?window=jan-2027&stream=warn"
        sec_headers = {}
    data = json.loads(fetch_text(sec_url, sec_headers))
    items = data["records"] if API_KEY else data["items"]
    total = data["total_matching"] if API_KEY else data["totalMatching"]
    print(f"January 2027 US WARN notices ({len(items)} shown of {total})")
    for row in items[:5]:
        if API_KEY:
            fields = row["company"], row["state"], row["workers_affected"], row["effective_date"]
        else:
            fields = row["companyName"], row["state"], row["workersAffected"], row["effectiveDate"]
        print(" | ".join("unknown" if x is None else str(x) for x in fields))
    print()

    # 3. Parse live California WARN RSS 2.0 feed (see the available states in /warn-notices/feeds.opml)
    rss_xml = fetch_text(f"{BASE}/warn-notices/california/feed.xml")
    root = ET.fromstring(rss_xml)
    print("=== LATEST CALIFORNIA WARN RSS ITEMS ===")
    for item in root.findall("./channel/item")[:5]:
        print(f"- {item.findtext('title')} ({item.findtext('pubDate')})")


if __name__ == "__main__":
    main()
