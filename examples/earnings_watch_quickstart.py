"""Quickstart: Query AI Layoffs Q4 2026 & January 2027 Earnings & Vendor-Risk Watch.

Live explorer (paste up to 200 tickers, domains, or company names):
  https://ailayoffs.org/data/earnings-watch

Full keyed API (/api/v1/earnings-watch, /api/v1/revops-feed, /api/v1/recruiting-feed):
  Self-serve CSV & API Data Pass ($99/mo Individual, $249/mo 5-seat Team):
  https://ailayoffs.org/pricing#pro-plans
"""
import os
import urllib.request
import json

# 1. Free 25-row S&P 500 live JSON preview (no key required)
url = "https://ailayoffs.org/api/earnings-watch?lens=analysts&window=q4-jan&sp500_only=true&limit=10"
with urllib.request.urlopen(url, timeout=20) as resp:
    data = json.loads(resp.read().decode("utf-8"))

print(f"As of {data['asOf']}: {data['total']} S&P 500 records, {data['workersStated']:,} workers stated")
for row in data["items"][:5]:
    print(f"  {row['companyName']} ({row['listingKey'] or 'Private'}) | {row['signalKind']} | {row['workersAffected']} workers | eff {row['effectiveDate']}")

# 2. Full keyed export (up to 1,000 rows JSON or CSV) when AILAYOFFS_API_KEY is set
api_key = os.environ.get("AILAYOFFS_API_KEY")
if api_key:
    req = urllib.request.Request(
        "https://ailayoffs.org/api/v1/earnings-watch?lens=analysts&window=q4-jan&format=csv&limit=1000",
        headers={"Authorization": f"Bearer {api_key}"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        csv_text = resp.read().decode("utf-8")
    print(f"Downloaded keyed CSV: {len(csv_text.splitlines()) - 1} rows")
