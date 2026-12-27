#!/usr/bin/env python3
"""Download the Q1 2027 US WARN CSV. Without a key this is a 25-row sample.
Set AILAYOFFS_API_KEY to request up to your plan's limit. If a response is
partial, use the JSON endpoint and filters to split it by reporting state.
https://ailayoffs.org/pricing?from=gh-q1-client#pro-plans
"""
import csv
import io
import os
from pathlib import Path
import urllib.request

key = os.environ.get("AILAYOFFS_API_KEY", "").strip()
headers = {"User-Agent": "AILayoffsQ1Client/1.1"}
endpoint = "https://ailayoffs.org/api/"
params = "window=q1-2027&stream=warn&format=csv"
if key:
    endpoint += "v1/"
    headers["Authorization"] = f"Bearer {key}"
    params += "&limit=1000"
url = f"{endpoint}sector-explorer?{params}"
with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=45) as response:
    text = response.read().decode("utf-8-sig")
    total = int(response.headers["X-Total-Matching"])
rows = list(csv.DictReader(io.StringIO(text)))
if len(rows) > total or not rows and total:
    raise ValueError("CSV count does not agree with the reported total")
if any(r["source_stream"] != "warn" or not "2027-01-01" <= r["effective_date"] <= "2027-03-31" for r in rows):
    raise ValueError("Unexpected notice type or effective date")
partial = "-sample" if len(rows) < total else ""
output = Path(f"q1-2027-us-warn{partial}.csv")
output.write_bytes(text.encode("utf-8"))
print(f"Saved {len(rows)} of {total} matching US notices to {output}")
