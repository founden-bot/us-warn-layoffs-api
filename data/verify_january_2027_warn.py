#!/usr/bin/env python3
"""Verify live January 2027 US WARN filings and state coverage from AI Layoffs.

Runs against the public keyless endpoint https://ailayoffs.org/api/fresh-warn
(no API key required for the 25-row filtered sample; upgrade to the $99/mo CSV & API
Data Pass at https://ailayoffs.org/data/january-warn-feed for all rows and daily Bearer API access).
"""

import json
import sys
import urllib.request

BASE = "https://ailayoffs.org/api/fresh-warn"


def fetch_window(window: str, extra: str = "") -> dict:
    url = f"{BASE}?window={window}&limit=25{extra}"
    req = urllib.request.Request(url, headers={"User-Agent": "ai-layoffs-january-2027-verify/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    jan = fetch_window("january-2027")
    recent = fetch_window("filed-30d")
    t = jan["totals"]
    r = recent["totals"]
    print(f"As of: {jan['asOf']}")
    print(
        f"January 2027 scheduled wave: {t['notices']} notices, {t['jobs']:,} workers, "
        f"{t['employers']} employers across {t['statesActive']} states "
        f"({t['withTicker']} with stock ticker, {t['sp500Notices']} S&P 500, "
        f"{t['closures']} permanent closures, {t['withDomain']} verified domains, "
        f"{t['withContact']} HR contacts, {t['withTitles']} with job titles)"
    )
    print(
        f"Newly filed in last 30 days: {r['notices']} notices, {r['jobs']:,} workers across {r['statesActive']} states"
    )
    print("\nTop states by January 2027 scheduled notices:")
    for st in (jan.get("stateCoverage") or [])[:10]:
        print(
            f"  {st['state']} ({st['stateName']}): {st['notices']} notices, "
            f"{st['jobs']:,} workers, {st['withTicker']} tickers, {st['closures']} closures"
        )
    print("\nFull daily CSV & Bearer API ($99/mo Data Pass): https://ailayoffs.org/data/january-warn-feed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
