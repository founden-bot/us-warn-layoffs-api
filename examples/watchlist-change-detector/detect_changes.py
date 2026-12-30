#!/usr/bin/env python3
"""
Weekly WARN Watchlist Change Detector (zero third-party dependencies).

Detects meaningful changes (new filings, revised headcounts, moved layoff dates,
duplicate merges, withdrawals) across your existing employer watchlist using
POST https://ailayoffs.org/api/v1/warn-changes.

Usage:
  # 1. Try the real Dec 19 -> Dec 26, 2026 public reporting cycle proof (no key needed)
  python3 detect_changes.py --watchlist watchlist.txt --demo

  # 2. Run weekly against live 90-day US WARN snapshots with a Data Pass key ($99/mo)
  export WARN_KEY="your_data_pass_key"
  python3 detect_changes.py --watchlist watchlist.txt --state-file .warn_snapshot_id
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

BASE_URL = os.environ.get("AILAYOFFS_BASE_URL", "https://ailayoffs.org").rstrip("/")
UA = "WarnWatchlistDetector/1.0 (+https://ailayoffs.org/data/warn-changes)"


def load_watchlist(path: Path | None, inline: list[str]) -> list[str]:
    entries: list[str] = []
    if path is not None:
        for line in path.read_text(encoding="utf-8").splitlines():
            clean = line.strip()
            if clean and not clean.startswith("#"):
                entries.append(clean)
    entries.extend(x.strip() for x in inline if x.strip())
    seen: set[str] = set()
    out: list[str] = []
    for item in entries:
        key = item.lower()
        if key not in seen:
            seen.add(key)
            out.append(item)
    return out[:200]


def post_json(url: str, payload: dict, headers: dict[str, str]) -> tuple[int, dict, dict]:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST", headers={
        "Content-Type": "application/json",
        "User-Agent": UA,
        **headers,
    })
    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            raw = resp.read().decode("utf-8")
            resp_headers = {k.lower(): v for k, v in resp.headers.items()}
            return resp.status, resp_headers, raw
    except urllib.error.HTTPError as err:
        raw = err.read().decode("utf-8", errors="replace")
        return err.code, {k.lower(): v for k, v in err.headers.items()}, raw


def run_demo(watchlist: list[str], state: str | None, month: str | None, meaningful: bool) -> int:
    args: dict = {"meaningful_only": meaningful, "limit": 50}
    if watchlist:
        args["watchlist"] = watchlist
    if state:
        args["state"] = state
    if month:
        args["month"] = month
    status, _, raw = post_json(
        f"{BASE_URL}/mcp",
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {"name": "detect_warn_watchlist_changes", "arguments": args},
        },
        {"Accept": "application/json, text/event-stream"},
    )
    if status != 200:
        print(f"Demo call failed (HTTP {status}): {raw}", file=sys.stderr)
        return 1
    data_line = next((ln for ln in raw.splitlines() if ln.startswith("data:")), raw)
    rpc = json.loads(data_line.removeprefix("data:").strip())
    result = rpc.get("result", {}).get("structuredContent") or json.loads(
        rpc.get("result", {}).get("content", [{}])[0].get("text", "{}")
    )
    print(f"Cycle: {result.get('from')} -> {result.get('to')} ({result.get('mode')})")
    totals = result.get("totals", {})
    print(
        f"Net stated jobs delta: {totals.get('stated_jobs_delta'):+d} "
        f"| Meaningful changes: {totals.get('meaningful_changes')} "
        f"| Cosmetic noise suppressed: {totals.get('noise_suppressed')}"
    )
    summary = result.get("watchlist_summary")
    if summary:
        print(
            f"Watchlist ({summary['entries']}): "
            f"{len(summary['changed'])} changed, "
            f"{len(summary['unchanged'])} unchanged, "
            f"{len(summary['no_filings_in_scope'])} no filings in window"
        )
        if summary["unchanged"]:
            print("Unchanged:", ", ".join(summary["unchanged"]))
    for ch in result.get("changes", []):
        print(
            f"  [{ch['kind']}] {ch['employer']} ({ch['state']}) "
            f"delta={ch['stated_jobs_delta']:+d} eff={ch.get('after_effective_date') or 'removed'} "
            f"-- {ch['reason']}"
        )
    return 0


def run_live(
    key: str,
    watchlist: list[str],
    state: str | None,
    month: str | None,
    meaningful: bool,
    state_file: Path,
    csv_out: Path | None,
) -> int:
    previous_id = state_file.read_text(encoding="utf-8").strip() if state_file.exists() else None
    payload: dict = {"meaningful": meaningful}
    if previous_id:
        payload["from"] = previous_id
    if watchlist:
        payload["watchlist"] = watchlist
    if state:
        payload["state"] = state
    if month:
        payload["month"] = month
    if csv_out and previous_id:
        payload["format"] = "csv"

    status, headers, raw = post_json(
        f"{BASE_URL}/api/v1/warn-changes",
        payload,
        {"Authorization": f"Bearer {key}"},
    )
    if status != 200:
        print(f"API error (HTTP {status}): {raw}", file=sys.stderr)
        return 1

    new_id = headers.get("x-warn-snapshot")
    if csv_out and previous_id:
        csv_out.write_text(raw, encoding="utf-8")
        print(f"Wrote {headers.get('x-row-count', '?')} change rows to {csv_out}")
    else:
        data = json.loads(raw)
        new_id = new_id or data.get("to")
        if data.get("from") is None:
            after = data.get("after", {})
            print(
                f"Baseline captured: {new_id} "
                f"({after.get('notices', 0)} notices, {after.get('stated_jobs', 0):,} stated jobs in scope)"
            )
        else:
            print(
                f"Diff {data['from']} -> {data['to']}: "
                f"{data['stated_jobs_delta']:+d} net jobs, "
                f"{len(data['changes'])} changes "
                f"({data.get('noise_suppressed', 0)} cosmetic updates suppressed)"
            )
            summary = data.get("watchlist_summary")
            if summary:
                print(
                    f"Watchlist ({summary['entries']}): "
                    f"{len(summary['changed'])} changed, "
                    f"{len(summary['unchanged'])} unchanged, "
                    f"{len(summary['no_filings_in_scope'])} no filings"
                )
            for ch in data.get("changes", []):
                filing = ch.get("after") or (ch.get("before") or [{}])[0]
                print(
                    f"  [{ch['kind']}] {filing.get('employer')} ({filing.get('state')}) "
                    f"delta={ch['stated_jobs_delta']:+d} -- {ch['reason']}"
                )

    if new_id:
        state_file.write_text(new_id + "\n", encoding="utf-8")
        print(f"Saved snapshot ID to {state_file}: {new_id}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Detect meaningful changes in a US WARN watchlist.")
    parser.add_argument("--watchlist", type=Path, help="Path to newline-separated employer names, domains or tickers")
    parser.add_argument("--employer", action="append", default=[], help="Add a single employer/domain/ticker")
    parser.add_argument("--state", help="Optional two-letter US state code (e.g. CA, OH)")
    parser.add_argument("--month", help="Optional effective month YYYY-MM (e.g. 2027-01)")
    parser.add_argument("--all-changes", action="store_true", help="Include cosmetic detail and source-feed updates")
    parser.add_argument("--state-file", type=Path, default=Path(".warn_snapshot_id"), help="File storing the last snapshot ID")
    parser.add_argument("--csv", type=Path, help="Write live changes to a CSV file")
    parser.add_argument("--demo", action="store_true", help="Run against the public Dec 19 -> Dec 26 reporting cycle (no key)")
    args = parser.parse_args()

    watchlist = load_watchlist(args.watchlist, args.employer)
    key = os.environ.get("WARN_KEY", "").strip()
    if args.demo or not key:
        if not key and not args.demo:
            print("WARN_KEY not set; running real Dec 19 -> Dec 26 public reporting cycle proof.", file=sys.stderr)
        return run_demo(watchlist, args.state, args.month, not args.all_changes)
    return run_live(key, watchlist, args.state, args.month, not args.all_changes, args.state_file, args.csv)


if __name__ == "__main__":
    raise SystemExit(main())
