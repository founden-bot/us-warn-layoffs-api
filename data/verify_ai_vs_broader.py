#!/usr/bin/env python3
"""Verify AI-attributed job cuts vs. broader layoffs at the same employer.

Zero-dependency Python 3 CLI backed by live primary-source records at:
  https://ailayoffs.org/data/ai-vs-broader-layoffs
  RSS disclosure feed: https://ailayoffs.org/data/ai-vs-broader-layoffs/feed.xml

Usage:
  python3 verify_ai_vs_broader.py --preset both
  python3 verify_ai_vs_broader.py --company amazon
  python3 verify_ai_vs_broader.py --company dow-inc --markdown
  python3 verify_ai_vs_broader.py --preset explicit --events-csv explicit_sources.csv
"""

import argparse
import json
import sys
import urllib.parse
import urllib.request

BASE = "https://ailayoffs.org/api/ai-vs-broader"


def fetch(params: dict) -> bytes:
    url = BASE + "?" + urllib.parse.urlencode({k: v for k, v in params.items() if v})
    req = urllib.request.Request(url, headers={"User-Agent": "ailayoffs-briefing-verify/1.0"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        return resp.read()


def main() -> int:
    parser = argparse.ArgumentParser(description="Check AI-attributed vs. broader layoffs by employer.")
    parser.add_argument("--company", help="Employer name, slug, or ticker (e.g. amazon, AMZN, dow-inc)")
    parser.add_argument("--preset", default="both", help="Preset: both, explicit, big-tech, finance-consulting, industrial-telecom, denied-vs-broader, all")
    parser.add_argument("--q", help="Search filter across employer names, sectors, or countries")
    parser.add_argument("--limit", type=int, default=20, help="Max employers to display (default 20)")
    parser.add_argument("--markdown", action="store_true", help="Print copy-ready Markdown briefing memo")
    parser.add_argument("--csv", dest="csv_out", help="Write employer summary CSV to file")
    parser.add_argument("--events-csv", dest="events_csv_out", help="Write per-disclosure primary-source CSV to file")
    args = parser.parse_args()

    base_params = {
        "company": args.company,
        "preset": None if args.company else args.preset,
        "q": args.q,
        "limit": None if (args.csv_out or args.events_csv_out) else str(args.limit),
    }

    if args.csv_out:
        data = fetch({**base_params, "format": "csv"})
        with open(args.csv_out, "wb") as f:
            f.write(data)
        print(f"Wrote employer summary CSV to {args.csv_out} ({len(data)} bytes)")
        return 0

    if args.events_csv_out:
        data = fetch({**base_params, "format": "events-csv"})
        with open(args.events_csv_out, "wb") as f:
            f.write(data)
        print(f"Wrote primary-source events CSV to {args.events_csv_out} ({len(data)} bytes)")
        return 0

    if args.markdown:
        sys.stdout.write(fetch({**base_params, "format": "markdown"}).decode("utf-8"))
        return 0

    payload = json.loads(fetch({**base_params, "format": "json"}).decode("utf-8"))
    stats = payload.get("stats", {})
    employers = payload.get("employers", [])
    print(f"AI Layoffs Reconciliation (scanned through {stats.get('scannedThrough')})")
    print(f"Employers with BOTH AI-linked and separate non-AI cuts: {stats.get('bothAiAndNonAiEmployers')}")
    print(f"Returned: {len(employers)} employer(s)\n")
    for e in employers:
        exp = e["explicitAi"]
        mix = e["mixedAi"]
        prs = e["pressOrDeniedAi"]
        non = e["broaderNonAi"]
        warn = e.get("warnSummary") or {}
        sec = e.get("secFilings") or {}
        print(f"{e['company']} ({e.get('ticker') or 'private'}) [{e['patternLabel']}]")
        print(
            f"  Explicit AI: {exp['cuts']} ({exp['jobsReported']:,}) | "
            f"Mixed AI: {mix['cuts']} ({mix['jobsReported']:,}) | "
            f"Press/Denied: {prs['cuts']} ({prs['jobsReported']:,}) | "
            f"Separate Non-AI: {non['cuts']} ({non['roles']:,}) | "
            f"WARN: {warn.get('notices', 0)} | SEC 8-K: {sec.get('count', 0)}"
        )
        print(f"  Verify: https://ailayoffs.org{e['companyHref']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
