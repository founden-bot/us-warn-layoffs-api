#!/usr/bin/env python3
"""
AI Layoffs - Supplier Site Wind-Down & Closure Evidence Verifier
Zero-dependency Python 3 CLI for procurement and vendor-risk teams.

Usage:
  python3 verify_supplier_sites.py --preset mixed-suppliers
  python3 verify_supplier_sites.py --suppliers "Thermo Fisher Scientific,Owens & Minor,Jabil,DHL Supply Chain"
  python3 verify_supplier_sites.py --file suppliers.txt --csv supplier_audit.csv
  AILAYOFFS_API_KEY=al_live_... python3 verify_supplier_sites.py --file tier1_250_suppliers.txt --csv audit.csv

Source workbench: https://ailayoffs.org/data/supplier-risk
Morning supplier alerts ($49/mo, 30 days free): https://ailayoffs.org/customer-watch
CSV & API Data Pass ($99/mo, up to 250 suppliers/call): https://ailayoffs.org/pricing#pro-plans
"""

import argparse
import csv
import json
import os
import sys
import urllib.error
import urllib.request

PUBLIC_ENDPOINT = "https://ailayoffs.org/api/supplier-risk"
V1_ENDPOINT = "https://ailayoffs.org/api/v1/supplier-risk"


def fetch_report(args):
    suppliers = []
    if args.suppliers:
        suppliers.extend([s.strip() for s in args.suppliers.split(",") if s.strip()])
    if args.file:
        with open(args.file, "r", encoding="utf-8") as fh:
            for line in fh:
                name = line.strip()
                if name and not name.startswith("#"):
                    suppliers.append(name)

    api_key = os.environ.get("AILAYOFFS_API_KEY", "").strip()
    endpoint = V1_ENDPOINT if api_key else PUBLIC_ENDPOINT
    payload = {
        "preset": args.preset,
        "q": args.q,
        "suppliers": suppliers or None,
        "verdict": args.verdict,
        "state": args.state,
        "upcoming_only": args.upcoming_only,
        "amended_only": args.amended_only,
        "limit": args.limit,
    }
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "ai-layoffs-supplier-verifier/1.0",
    }
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    req = urllib.request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        body = err.read().decode("utf-8", errors="replace")
        sys.stderr.write(f"HTTP {err.code} from {endpoint}: {body}\n")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Verify US WARN site closures vs. partial reductions and amendments for your suppliers.")
    parser.add_argument("--preset", default="mixed-suppliers", help="mixed-suppliers | false-positive-traps | amended-corrected | closure-blind-states | upcoming-factories-warehouses | all")
    parser.add_argument("--suppliers", default=None, help="Comma-separated supplier names, domains, or tickers")
    parser.add_argument("--file", default=None, help="Path to newline-delimited supplier list")
    parser.add_argument("--q", default=None, help="Filter text (employer, city, or industry)")
    parser.add_argument("--verdict", default=None, help="permanent_closure | temporary_shutdown | continues_operating | partial_reduction | rescinded | closure_unspecified")
    parser.add_argument("--state", default=None, help="Two-letter US state code (e.g. VA, CA, TX)")
    parser.add_argument("--upcoming-only", action="store_true", help="Only sites with future effective dates")
    parser.add_argument("--amended-only", action="store_true", help="Only amended, corrected, or rescinded notices")
    parser.add_argument("--limit", type=int, default=60, help="Max site rows to return")
    parser.add_argument("--csv", default=None, help="Write audit-ready site CSV to this path")
    args = parser.parse_args()

    data = fetch_report(args)
    stats = data.get("stats", {})
    print(f"As of {data.get('asOf')} | Receipt: {data.get('receiptHash')}")
    print(
        f"US WARN 2025+ baseline: {stats.get('totalActiveNotices')} active notices | "
        f"{stats.get('permanentClosures')} permanent closures | "
        f"{stats.get('temporaryShutdowns')} temporary shutdowns | "
        f"{stats.get('continuesOperatingOverrides')} stays-open overrides | "
        f"{stats.get('partialReductions')} partial reductions | "
        f"{stats.get('closureUnspecified')} state-omitted ({stats.get('closureUnspecifiedPct')}%) | "
        f"{stats.get('amendedNotices')} amended ({stats.get('amendedPct')}%)"
    )

    watchlist = data.get("watchlistSummary") or []
    if watchlist:
        print("\nSupplier Watchlist Summary:")
        for w in watchlist:
            print(
                f"  - {w['query']}: {w['status']} | closures={w['permanentClosures']} "
                f"reductions={w['partialReductions']} temp={w['temporaryShutdowns']} "
                f"stays_open={w['continuesOperating']} unspec={w['closureUnspecified']} "
                f"amended={w['amendedCount']} latest_eff={w['latestEffectiveDate'] or 'none'}"
            )

    sites = data.get("sites") or []
    print(f"\nShowing {len(sites)} of {data.get('totalMatchedSites')} matching supplier site records:")
    for s in sites[:25]:
        amd = " [AMENDED]" if (s.get("amendment") or {}).get("isAmendment") else ""
        print(
            f"  [{s['verdict'].upper()}{amd}] {s['employer']} | {s.get('location') or s['stateName']}, {s['state']} "
            f"| jobs={s.get('jobs')} | eff={s.get('effectiveDate') or 'n/a'} | provenance={s.get('closureProvenance')}"
        )
        note = (s.get("amendment") or {}).get("note")
        if note:
            print(f"      Correction: {note}")

    if args.csv:
        cols = [
            "id", "employer", "knownAs", "domain", "state", "location", "siteKind",
            "industryTitle", "verdict", "closureProvenance", "jobs", "noticeDate",
            "effectiveDate", "daysUntilEffective", "isAmendment", "amendmentNote", "sourceUrl",
        ]
        with open(args.csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            for s in sites:
                amd = s.get("amendment") or {}
                w.writerow({
                    "id": s.get("id", ""),
                    "employer": s.get("employer", ""),
                    "knownAs": s.get("knownAs") or "",
                    "domain": s.get("domain") or "",
                    "state": s.get("state", ""),
                    "location": s.get("location") or "",
                    "siteKind": s.get("siteKind") or "",
                    "industryTitle": s.get("industryTitle") or "",
                    "verdict": s.get("verdict", ""),
                    "closureProvenance": s.get("closureProvenance", ""),
                    "jobs": "" if s.get("jobs") is None else s.get("jobs"),
                    "noticeDate": s.get("noticeDate") or "",
                    "effectiveDate": s.get("effectiveDate") or "",
                    "daysUntilEffective": "" if s.get("daysUntilEffective") is None else s.get("daysUntilEffective"),
                    "isAmendment": "yes" if amd.get("isAmendment") else "no",
                    "amendmentNote": amd.get("note") or "",
                    "sourceUrl": s.get("sourceUrl", ""),
                })
        print(f"\nWrote {len(sites)} site rows to {args.csv}")


if __name__ == "__main__":
    main()
