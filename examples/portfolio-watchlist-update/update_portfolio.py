#!/usr/bin/env python3
"""
AI Layoffs Portfolio Watchlist Update CLI (zero external dependencies)
======================================================================
Pulls traceable multi-source layoff updates for a portfolio watchlist (up to
200 tickers, corporate domains, or employer names with a Data Pass key; up to
25 in the public preview), uniting:
  - US WARN filing diffs across parent, subsidiary, and DBA names + PDF letters
  - SEC Form 8-K Item 2.05 restructuring disclosures (including SEC-only cuts)
  - Corporate and AI-attributed register announcements

Examples:
  # Public preview on the verified Dec 19-26 reporting cycle + SEC 8-K
  python3 update.py --preset sp500-credit --mode cycle --memo-out weekly-memo.md

  # Custom portfolio file (one ticker, domain, or company name per line)
  python3 update.py --portfolio-file portfolio.txt --memo-out memo.md --csv-out deltas.csv --evidence-csv-out evidence.csv

  # Recurring Monday automation with Data Pass (auto-saves & diffs 90-day X-Warn-Snapshot)
  export AILAYOFFS_API_KEY="ail_..."
  python3 update.py --portfolio-file portfolio.txt --state-file .portfolio-state.json --memo-out weekly-memo.md --fail-on-change
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

DEFAULT_BASE_URL = "https://ailayoffs.org"


def post_json(url: str, payload: dict, api_key: str | None) -> tuple[bytes, dict[str, str]]:
    headers = {
        "User-Agent": "ailayoffs-portfolio-watch-cli/1.0",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read()
            resp_headers = {k.lower(): v for k, v in resp.headers.items()}
            return raw, resp_headers
    except urllib.error.HTTPError as err:
        detail = err.read().decode("utf-8", errors="replace")[:500]
        sys.stderr.write(f"HTTP {err.code} from {url}: {detail}\n")
        sys.exit(1)
    except urllib.error.URLError as err:
        sys.stderr.write(f"Network error calling {url}: {err.reason}\n")
        sys.exit(1)


def verify_excel_sum_invariants(payload: dict) -> None:
    holdings = payload.get("holdings", [])
    totals = payload.get("totals", {})
    before_sum = sum(int(h.get("warn_before_jobs", 0)) for h in holdings)
    after_sum = sum(int(h.get("warn_after_jobs", 0)) for h in holdings)
    delta_sum = sum(int(h.get("warn_jobs_delta", 0)) for h in holdings)
    sec_sum = sum(int(h.get("sec_8k_new", 0)) for h in holdings)
    reg_sum = sum(int(h.get("register_new", 0)) for h in holdings)

    if before_sum != int(totals.get("warn_before_jobs", -1)):
        raise ValueError(f"warn_before_jobs SUM mismatch: rows={before_sum}, totals={totals.get('warn_before_jobs')}")
    if after_sum != int(totals.get("warn_after_jobs", -1)):
        raise ValueError(f"warn_after_jobs SUM mismatch: rows={after_sum}, totals={totals.get('warn_after_jobs')}")
    if delta_sum != int(totals.get("warn_jobs_delta", -1)):
        raise ValueError(f"warn_jobs_delta SUM mismatch: rows={delta_sum}, totals={totals.get('warn_jobs_delta')}")
    if delta_sum != after_sum - before_sum:
        raise ValueError(f"Delta identity failed: {delta_sum} != {after_sum} - {before_sum}")
    if sec_sum != int(totals.get("sec_8k_filings_new", -1)):
        raise ValueError(f"sec_8k_new SUM mismatch: rows={sec_sum}, totals={totals.get('sec_8k_filings_new')}")
    if reg_sum != int(totals.get("register_events_new", -1)):
        raise ValueError(f"register_new SUM mismatch: rows={reg_sum}, totals={totals.get('register_events_new')}")


def read_portfolio_file(path: str) -> list[str]:
    out = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            out.append(s)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Repeatable portfolio watchlist layoff updates with traceable primary-source evidence"
    )
    parser.add_argument("--base-url", default=os.environ.get("AILAYOFFS_BASE_URL", DEFAULT_BASE_URL))
    parser.add_argument("--api-key", default=os.environ.get("AILAYOFFS_API_KEY", ""))
    parser.add_argument("--portfolio-file", default="", help="Path to text file with one ticker, domain, or employer name per line")
    parser.add_argument("--portfolio", default="", help="Comma-separated tickers, domains, or employer names")
    parser.add_argument("--preset", default="", help="Optional built-in preset (sp500-credit, healthcare-biotech, industrials-defense, tech-ai-exposure)")
    parser.add_argument("--mode", default="", choices=["", "live_window", "cycle"], help="Public preview mode (ignored when --api-key is set)")
    parser.add_argument("--from-snapshot", default="", help="Explicit prior 90-day X-Warn-Snapshot ID (Data Pass)")
    parser.add_argument("--to-snapshot", default="", help="Optional pinned target snapshot ID for replay (Data Pass)")
    parser.add_argument("--since", default="", help="Optional YYYY-MM-DD start date")
    parser.add_argument("--state-file", default="", help="JSON state file that loads/saves the latest X-Warn-Snapshot automatically")
    parser.add_argument("--json-out", default="", help="Write full JSON update packet to this path")
    parser.add_argument("--memo-out", default="", help="Write report-ready Markdown briefing memo to this path")
    parser.add_argument("--csv-out", default="", help="Write Excel-summable holding delta CSV to this path")
    parser.add_argument("--evidence-csv-out", default="", help="Write granular traceable evidence CSV to this path")
    parser.add_argument(
        "--fail-on-change",
        action="store_true",
        help="Exit with status 2 when one or more material portfolio updates are detected",
    )
    args = parser.parse_args()

    api_key = args.api_key.strip() or None
    base = args.base_url.rstrip("/")
    endpoint = f"{base}/api/v1/portfolio-watch" if api_key else f"{base}/api/portfolio-watch"

    body: dict = {}
    if args.portfolio_file:
        body["watchlist"] = read_portfolio_file(args.portfolio_file)
    elif args.portfolio:
        body["watchlist"] = [x.strip() for x in args.portfolio.split(",") if x.strip()]
    elif args.preset:
        body["preset"] = args.preset
    else:
        body["preset"] = "sp500-credit"

    prior_from = args.from_snapshot.strip()
    if not prior_from and args.state_file and os.path.exists(args.state_file):
        with open(args.state_file, "r", encoding="utf-8") as f:
            st = json.load(f)
            prior_from = (st.get("last_snapshot") or "").strip()

    if api_key and prior_from:
        body["from"] = prior_from
    if api_key and args.to_snapshot.strip():
        body["to"] = args.to_snapshot.strip()
    if args.since.strip():
        body["since"] = args.since.strip()
    if not api_key and args.mode:
        body["mode"] = args.mode

    raw, headers = post_json(endpoint, body, api_key)
    payload = json.loads(raw.decode("utf-8"))
    verify_excel_sum_invariants(payload)

    t = payload["totals"]
    snap = headers.get("x-warn-snapshot") or payload.get("to_snapshot", "")
    print(f"Portfolio Watch Update ({payload['window_from']} -> {payload['window_to']}) | As of {payload['as_of']}")
    print(f"Snapshots: {payload.get('from_snapshot') or 'baseline'} -> {snap} | Receipt: {payload['receipt_hash']}")
    print(
        f"Holdings: {t['holdings_tracked']} tracked | {t['holdings_with_material_changes']} changed | "
        f"{t['holdings_unchanged_with_exposure']} unchanged w/ exposure | {t['holdings_no_activity']} quiet"
    )
    print(
        f"Updates: {t['material_updates_total']} total "
        f"({t['warn_material_changes']} WARN [{t['warn_jobs_delta']:+,} jobs, {t['warn_with_pdf_letter']} PDF letters], "
        f"{t['sec_8k_filings_new']} SEC 8-K [{t['sec_8k_without_warn']} SEC-only], "
        f"{t['register_events_new']} register; {t['warn_noise_suppressed']} cosmetic edits suppressed)"
    )

    for u in payload.get("updates", [])[:12]:
        sub = f" [subsidiary: {u['filed_as']}]" if u.get("is_subsidiary_match") else ""
        print(f"  * {u['holding']} ({u['channel']} / {u['change_label']} / {u['event_date']}){sub}: {u['summary'][:140]}")
        print(f"    Source: {u['primary_source_url']}")
        if u.get("letter_url"):
            print(f"    WARN Letter PDF: {u['letter_url']}")

    if args.json_out:
        with open(args.json_out, "wb") as f:
            f.write(raw)
        print(f"Wrote JSON: {args.json_out}")

    if args.memo_out:
        md_raw, _ = post_json(endpoint, dict(body, format="markdown"), api_key)
        with open(args.memo_out, "wb") as f:
            f.write(md_raw)
        print(f"Wrote Markdown memo: {args.memo_out}")

    if args.csv_out:
        csv_raw, _ = post_json(endpoint, dict(body, format="csv"), api_key)
        with open(args.csv_out, "wb") as f:
            f.write(csv_raw)
        print(f"Wrote Holdings CSV: {args.csv_out}")

    if args.evidence_csv_out:
        ev_raw, _ = post_json(endpoint, dict(body, format="evidence_csv"), api_key)
        with open(args.evidence_csv_out, "wb") as f:
            f.write(ev_raw)
        print(f"Wrote Evidence CSV: {args.evidence_csv_out}")

    if args.state_file and snap and not snap.startswith("public-cycle-") and not snap.startswith("live-"):
        with open(args.state_file, "w", encoding="utf-8") as f:
            json.dump(
                {
                    "last_snapshot": snap,
                    "last_receipt": payload.get("receipt_hash"),
                    "updated_at": payload.get("as_of"),
                },
                f,
                indent=2,
            )
        print(f"Saved next baseline snapshot to {args.state_file}: {snap}")

    if args.fail_on_change and t["material_updates_total"] > 0:
        sys.stderr.write(f"Material portfolio updates detected ({t['material_updates_total']}).\n")
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
