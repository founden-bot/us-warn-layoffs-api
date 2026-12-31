#!/usr/bin/env python3
"""
AI Layoffs Year-over-Year WARN Comparison Rerun CLI (zero external dependencies)
================================================================================
Defends a year-over-year comparison of US WARN layoffs across identical places
and continuous reporting coverage, verifies exact Excel SUM invariants, and
re-runs cleanly whenever late December/January filings arrive.

Examples:
  # Public keyless check for 2026 vs 2025 (All US, full year + settled Jan-Oct lag check)
  python3 rerun.py --base-year 2025 --compare-year 2026

  # Save a JSON briefing receipt and Excel-summable audit CSV
  python3 rerun.py --base-year 2025 --compare-year 2026 --out jan-briefing.json --csv-out yoy-audit.csv

  # Re-run next Monday and check if late state postings changed the verdict (exit code 2 on change)
  python3 rerun.py --base-year 2025 --compare-year 2026 --baseline jan-briefing.json --fail-on-change

  # Test a regional subset or date-basis constraint (notice_date drops NJ, PA, SC, MI automatically)
  python3 rerun.py --region northeast --date-basis notice_date --md-out northeast-memo.md

  # Authenticated Data Pass run with 90-day pinned snapshot ID + server-side baseline snapshot diff
  export AILAYOFFS_API_KEY="ail_..."
  python3 rerun.py --base-year 2025 --compare-year 2026 --baseline-snapshot 2026-12-30-... --out jan-refresh.json
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

DEFAULT_BASE_URL = "https://ailayoffs.org"


def fetch_bytes(url: str, api_key: str | None) -> tuple[bytes, dict[str, str]]:
    headers = {
        "User-Agent": "ailayoffs-yoy-rerun-cli/1.0",
        "Accept": "application/json",
    }
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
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
    rows = payload.get("rows", [])
    stages = payload.get("stages", {})
    raw = stages.get("raw", {})
    cont = stages.get("continuous", {})

    raw_base_w = sum(int(r.get("raw_base_workers", 0)) for r in rows)
    raw_comp_w = sum(int(r.get("raw_compare_workers", 0)) for r in rows)
    cont_base_w = sum(int(r.get("continuous_base_workers", 0)) for r in rows)
    cont_comp_w = sum(int(r.get("continuous_compare_workers", 0)) for r in rows)
    cont_delta_w = sum(int(r.get("continuous_workers_delta", 0)) for r in rows)

    if raw_base_w != int(raw.get("base_workers", -1)):
        raise ValueError(f"Raw base workers SUM mismatch: rows={raw_base_w}, stage={raw.get('base_workers')}")
    if raw_comp_w != int(raw.get("compare_workers", -1)):
        raise ValueError(f"Raw compare workers SUM mismatch: rows={raw_comp_w}, stage={raw.get('compare_workers')}")
    if cont_base_w != int(cont.get("base_workers", -1)):
        raise ValueError(f"Continuous base workers SUM mismatch: rows={cont_base_w}, stage={cont.get('base_workers')}")
    if cont_comp_w != int(cont.get("compare_workers", -1)):
        raise ValueError(f"Continuous compare workers SUM mismatch: rows={cont_comp_w}, stage={cont.get('compare_workers')}")
    if cont_delta_w != cont_comp_w - cont_base_w:
        raise ValueError(f"Continuous delta SUM mismatch: rows={cont_delta_w}, expected={cont_comp_w - cont_base_w}")


def fmt_pct(val) -> str:
    if val is None:
        return "n/a"
    return f"{'+' if val > 0 else ''}{val:.1f}%"


def diff_local_baseline(prior: dict, current: dict) -> dict:
    p_cont = prior.get("stages", {}).get("continuous", {})
    c_cont = current.get("stages", {}).get("continuous", {})
    prior_rows = {r["state"]: r for r in prior.get("rows", [])}
    state_shifts = []
    for row in current.get("rows", []):
        prev = prior_rows.get(row["state"])
        if not prev:
            continue
        dw = int(row.get("raw_compare_workers", 0)) - int(prev.get("raw_compare_workers", 0))
        dn = int(row.get("raw_compare_notices", 0)) - int(prev.get("raw_compare_notices", 0))
        status_changed = row.get("status") != prev.get("status")
        if dw != 0 or dn != 0 or status_changed:
            state_shifts.append(
                {
                    "state": row["state"],
                    "state_name": row.get("state_name", row["state"]),
                    "notices_added": dn,
                    "workers_added": dw,
                    "prior_status": prev.get("status"),
                    "current_status": row.get("status"),
                }
            )
    state_shifts.sort(key=lambda x: abs(x["workers_added"]), reverse=True)
    return {
        "prior_as_of": prior.get("as_of"),
        "current_as_of": current.get("as_of"),
        "prior_receipt": prior.get("receipt_hash"),
        "current_receipt": current.get("receipt_hash"),
        "verdict_changed": prior.get("verdict", {}).get("code") != current.get("verdict", {}).get("code"),
        "compare_workers_added": int(c_cont.get("compare_workers", 0)) - int(p_cont.get("compare_workers", 0)),
        "compare_notices_added": int(c_cont.get("compare_notices", 0)) - int(p_cont.get("compare_notices", 0)),
        "states_changed": state_shifts,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Reproducible year-over-year WARN layoff comparison with coverage controls"
    )
    parser.add_argument("--base-year", type=int, default=2025, help="Base year (default: 2025)")
    parser.add_argument("--compare-year", type=int, default=2026, help="Comparison year (default: 2026)")
    parser.add_argument(
        "--window",
        default="full_year",
        choices=["full_year", "settled_ytd", "q4", "h2", "h1", "custom"],
        help="Month window (default: full_year)",
    )
    parser.add_argument("--start-month", type=int, default=0, help="Custom start month 1-12 (requires --window custom)")
    parser.add_argument("--end-month", type=int, default=0, help="Custom end month 1-12 (requires --window custom)")
    parser.add_argument(
        "--region",
        default="all",
        choices=["all", "northeast", "midwest", "south", "west", "top10", "custom"],
        help="Region scope (default: all)",
    )
    parser.add_argument("--states", default="", help="Comma-separated 2-letter state codes (sets custom region)")
    parser.add_argument(
        "--date-basis",
        default="either",
        choices=["either", "notice_date", "effective_date"],
        help="Date column consistency rule (default: either)",
    )
    parser.add_argument("--base-url", default=os.environ.get("AILAYOFFS_BASE_URL", DEFAULT_BASE_URL))
    parser.add_argument("--api-key", default=os.environ.get("AILAYOFFS_API_KEY", ""))
    parser.add_argument("--snapshot", default="", help="Pinned 90-day Data Pass snapshot ID to replay")
    parser.add_argument("--baseline-snapshot", default="", help="Prior Data Pass snapshot ID for live server diff")
    parser.add_argument("--baseline", default="", help="Local JSON receipt from an earlier run to diff against")
    parser.add_argument("--out", default="", help="Write full JSON receipt to this path")
    parser.add_argument("--csv-out", default="", help="Download Excel-summable audit CSV to this path")
    parser.add_argument("--md-out", default="", help="Download Markdown briefing memo to this path")
    parser.add_argument(
        "--fail-on-change",
        action="store_true",
        help="Exit with status 2 if late filings changed the receipt hash, continuous workers, or verdict vs baseline",
    )
    args = parser.parse_args()

    api_key = args.api_key.strip() or None
    base = args.base_url.rstrip("/")
    endpoint = f"{base}/api/v1/yoy-comparison" if api_key else f"{base}/api/warn-yoy"

    params: dict[str, str] = {
        "base_year": str(args.base_year),
        "compare_year": str(args.compare_year),
        "window": args.window,
        "region": "custom" if args.states.strip() else args.region,
        "date_basis": args.date_basis,
    }
    if args.states.strip():
        params["states"] = args.states.strip().upper()
    if args.window == "custom":
        if args.start_month:
            params["start_month"] = str(args.start_month)
        if args.end_month:
            params["end_month"] = str(args.end_month)
    if args.snapshot:
        if not api_key:
            sys.stderr.write("--snapshot replay requires --api-key (Data Pass licence).\n")
            return 1
        params["snapshot"] = args.snapshot
    if args.baseline_snapshot:
        if not api_key:
            sys.stderr.write("--baseline-snapshot diff requires --api-key (Data Pass licence).\n")
            return 1
        params["baseline_snapshot"] = args.baseline_snapshot

    json_url = f"{endpoint}?{urllib.parse.urlencode(params)}"
    raw, headers = fetch_bytes(json_url, api_key)
    payload = json.loads(raw.decode("utf-8"))

    verify_excel_sum_invariants(payload)

    sc = payload["scope"]
    st = payload["stages"]
    verdict = payload["verdict"]
    snap = headers.get("x-warn-snapshot") or payload.get("snapshot_id", "")
    receipt = payload.get("receipt_hash", "")

    print(f"Comparison: {sc['compare_year']} vs {sc['base_year']} | {sc['window_label']} | {sc['region_label']}")
    print(f"As of: {payload['as_of']} | Snapshot: {snap} | Receipt: {receipt}")
    print(f"Verdict: [{verdict['code'].upper()}] {verdict['headline']}")
    print("")
    for key in ("raw", "same_places", "continuous"):
        s = st[key]
        print(
            f"  - {s['label']} ({s['states_count']} states): "
            f"{s['base_workers']:,} -> {s['compare_workers']:,} workers "
            f"({fmt_pct(s['workers_yoy_pct'])}, {s['workers_delta']:+,})"
        )
    settled = st.get("settled")
    if settled:
        print(
            f"  - {settled['label']} ({settled['states_count']} states): "
            f"{settled['base_workers']:,} -> {settled['compare_workers']:,} workers "
            f"({fmt_pct(settled['workers_yoy_pct'])}, {settled['workers_delta']:+,})"
        )

    excl = payload.get("exclusions", {})
    if excl.get("total_excluded_states", 0) > 0:
        print(
            f"\nExcluded {excl['total_excluded_states']} states "
            f"(removed {excl['excluded_base_workers']:,} -> {excl['excluded_compare_workers']:,} workers from raw total)."
        )

    if args.out:
        with open(args.out, "wb") as f:
            f.write(raw)
        print(f"Wrote JSON receipt: {args.out}")

    if args.csv_out:
        csv_params = dict(params, format="csv")
        csv_raw, _ = fetch_bytes(f"{endpoint}?{urllib.parse.urlencode(csv_params)}", api_key)
        with open(args.csv_out, "wb") as f:
            f.write(csv_raw)
        print(f"Wrote Excel-summable CSV: {args.csv_out}")

    if args.md_out:
        md_params = dict(params, format="markdown")
        md_raw, _ = fetch_bytes(f"{endpoint}?{urllib.parse.urlencode(md_params)}", api_key)
        with open(args.md_out, "wb") as f:
            f.write(md_raw)
        print(f"Wrote Markdown briefing memo: {args.md_out}")

    changed = False
    if payload.get("briefing_refresh"):
        br = payload["briefing_refresh"]
        print(
            f"\nServer snapshot refresh ({br['prior_snapshot_id']} -> {br['current_snapshot_id']}): "
            f"{br['added_compare_workers']:+,} workers, {br['added_compare_notices']:+,} notices "
            f"across {len(br['state_shifts'])} states."
        )
        if br["changed"]:
            changed = True

    if args.baseline:
        with open(args.baseline, "r", encoding="utf-8") as f:
            prior = json.load(f)
        diff = diff_local_baseline(prior, payload)
        print(
            f"\nLocal baseline diff ({diff['prior_as_of']} -> {diff['current_as_of']}): "
            f"{diff['compare_workers_added']:+,} continuous workers, "
            f"{diff['compare_notices_added']:+,} notices, "
            f"verdict_changed={diff['verdict_changed']}"
        )
        for shift in diff["states_changed"][:10]:
            print(
                f"  * {shift['state']} ({shift['state_name']}): "
                f"{shift['workers_added']:+,} workers, {shift['notices_added']:+,} notices "
                f"[{shift['prior_status']} -> {shift['current_status']}]"
            )
        if (
            diff["prior_receipt"] != diff["current_receipt"]
            or diff["compare_workers_added"] != 0
            or diff["verdict_changed"]
        ):
            changed = True

    if args.fail_on_change and changed:
        sys.stderr.write("Changes detected since baseline (--fail-on-change active).\n")
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
