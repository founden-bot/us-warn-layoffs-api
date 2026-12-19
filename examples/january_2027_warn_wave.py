#!/usr/bin/env python3
"""
Pull scheduled Q1 2027 US WARN Act layoff notices (zero API key required) or
the full 43-state + DC daily CSV with an AI Layoffs Data Pass Bearer key.

Resources:
  - Live January 2027 schedule: https://ailayoffs.org/layoffs/january-2027
  - Live February 2027 schedule: https://ailayoffs.org/layoffs/february-2027
  - Interactive Hugging Face Space: https://huggingface.co/spaces/ailayoffs/us-warn-layoffs-tracker
  - Permanent Zenodo Archive (DOI): https://doi.org/10.5281/zenodo.25416835
  - B2B CSV & API Data Pass ($99/mo Individual, $249/mo 5-Seat Team): https://ailayoffs.org/pricing#pro-plans
"""
import csv
import io
import os
import urllib.request
from collections import Counter

API_KEY = os.environ.get("AILAYOFFS_API_KEY", "").strip()

if API_KEY:
    # Full live 43-state + DC feed with upcoming=true filter (CSV & API Data Pass)
    url = "https://ailayoffs.org/api/licensed/warn-notices.csv?upcoming=true"
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {API_KEY}"})
    source_label = "AI Layoffs Licensed API (live 43 states + DC)"
else:
    # Open CC BY 4.0 Q1 2027 snapshot (412 scheduled filings, Dec 2026 to Mar 2027)
    url = "https://huggingface.co/datasets/ailayoffs/upcoming-us-layoffs-2027-warn-notices/resolve/main/upcoming_us_layoffs_warn_notices_2026-12-19_to_2027-03-19.csv"
    req = urllib.request.Request(url)
    source_label = "CC BY 4.0 Q1 2027 Snapshot (Hugging Face / Zenodo DOI 10.5281/zenodo.25416835)"

with urllib.request.urlopen(req, timeout=20) as r:
    rows = list(csv.DictReader(io.StringIO(r.read().decode("utf-8"))))

jan = [row for row in rows if (row.get("effective_date") or "").startswith("2027-01")]
jan_workers = sum(int(row["workers"]) for row in jan if (row.get("workers") or "").isdigit())
states = Counter(row.get("state") or "?" for row in jan)

print(f"Source: {source_label}")
print(f"Total scheduled notices loaded: {len(rows):,}")
print(f"January 2027 wave: {len(jan):,} notices covering {jan_workers:,} stated workers")
print("Top 5 states in January 2027:", states.most_common(5))
