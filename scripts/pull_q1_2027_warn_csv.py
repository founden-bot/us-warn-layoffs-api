#!/usr/bin/env python3
"""Pull live Q1 2027 US WARN & corporate restructuring CSVs from AI Layoffs.

Free 25-row samples require no key. Set AILAYOFFS_API_KEY (free 30-day key at
https://ailayoffs.org/data/key or full Data Pass at https://ailayoffs.org/pricing#pro-plans)
for up to 1,000 rows per call from /api/v1/sector-explorer and /api/v1/recruiting-feed.
"""
import os, urllib.request

KEY = os.environ.get("AILAYOFFS_API_KEY", "").strip()
HEADERS = {"User-Agent": "AILayoffsQ1Client/1.0"}
if KEY:
    HEADERS["Authorization"] = f"Bearer {KEY}"
    URL = "https://ailayoffs.org/api/v1/sector-explorer?window=jan-2027&format=csv"
else:
    URL = "https://ailayoffs.org/api/sector-explorer?window=jan-2027&format=csv"

req = urllib.request.Request(URL, headers=HEADERS)
with urllib.request.urlopen(req, timeout=20) as resp:
    csv_text = resp.read().decode("utf-8")

out = "jan-2027-warn-wave.csv"
with open(out, "w", encoding="utf-8") as f:
    f.write(csv_text)
lines = [l for l in csv_text.splitlines() if l.strip()]
print(f"Saved {len(lines)-1} rows to {out} from {URL}")
