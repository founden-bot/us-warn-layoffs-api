#!/usr/bin/env python3
"""Count January US WARN notices in the December 26 snapshot or in a paid live feed.
For a first quarter export see scripts/pull_q1_2027_warn_csv.py.
https://ailayoffs.org/layoffs/january-2027
https://ailayoffs.org/pricing?from=github-jan27#pro-plans
"""
import csv
import io
import os
import urllib.request
from collections import Counter

API_KEY = os.environ.get("AILAYOFFS_API_KEY", "").strip()

if API_KEY:
    # Full upcoming file includes future dates only.
    url = "https://ailayoffs.org/api/licensed/warn-notices.csv?upcoming=true"
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {API_KEY}"})
    source_label = "AI Layoffs licensed feed (remaining upcoming notices)"
else:
    url = "https://huggingface.co/datasets/ailayoffs/upcoming-us-layoffs-2027-warn-notices/resolve/9943a532b305b3c07a391b5d8e9cd0fc2c6197f7/upcoming_us_layoffs_warn_notices_2026-12-26_to_2027-03-26.csv"
    req = urllib.request.Request(url)
    source_label = "AI Layoffs December 26, 2026 snapshot (CC BY 4.0)"

with urllib.request.urlopen(req, timeout=20) as r:
    rows = list(csv.DictReader(io.StringIO(r.read().decode("utf-8"))))

jan = [row for row in rows if (row.get("effective_date") or "").startswith("2027-01")]
jan_workers = sum(int(row["workers"]) for row in jan if (row.get("workers") or "").isdigit())
states = Counter(row.get("state") or "?" for row in jan)

print(f"Source: {source_label}")
print(f"Total scheduled notices loaded: {len(rows):,}")
print(f"January 2027 effective dates: {len(jan):,} notices covering {jan_workers:,} stated workers")
print("Top 5 states in January 2027:", states.most_common(5))
