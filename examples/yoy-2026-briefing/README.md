# January 2027 Briefing Kit: Defensible Year-over-Year US WARN Layoff Comparison

Planners preparing their first January briefing are routinely asked whether US layoffs actually rose or fell year-over-year, or whether the change is an artifact of states joining or stopping their portals, missing worker counts, inconsistent date columns, or the 60-day year-end state posting lag.

This folder gives analysts and workforce planners a zero-dependency, reproducible stress test that holds **identical places, worker-count completeness, continuous active reporting coverage, date-basis rules, and settled months** constant, with a one-command refresh whenever late December or January filings arrive.

- **Interactive stress test**: [ailayoffs.org/data/yoy-comparison](https://ailayoffs.org/data/yoy-comparison?utm_source=github&utm_medium=yoy-kit)
- **Public API (JSON / CSV / Markdown)**: `https://ailayoffs.org/api/warn-yoy?base_year=2025&compare_year=2026`
- **Authenticated repeatable snapshots (Data Pass)**: `GET / POST https://ailayoffs.org/api/v1/yoy-comparison` (90-day pinned `X-Warn-Snapshot` IDs + `baseline_snapshot` live briefing refresh diffs)
- **MCP tool**: `compare_warn_yoy` on `https://ailayoffs.org/mcp`

## Live 2026 vs 2025 Proof (as of 2026-12-28, receipt `168e9748a592584f`)

| Stage | States | Window | 2025 workers | 2026 workers | Delta | YoY |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| 1. Raw total (all states on file) | 48 | Full year (Jan-Dec) | 426,726 | 370,288 | -56,438 | -13.2% |
| 2. Same places with worker counts | 40 | Full year (Jan-Dec) | 417,056 | 366,901 | -50,155 | -12.0% |
| 3. Same places + continuous active coverage | 36 | Full year (Jan-Dec) | 393,699 | 347,596 | -46,103 | -11.7% |
| 4. Lag-controlled settled months (>=60d settled) | 36 | Jan-Oct | 345,548 | 307,745 | -37,803 | -10.9% |

- **Verdict (`survives`)**: Holding the exact same 36 continuously active states constant and checking settled Jan-Oct preserves both direction and magnitude within 2.3 percentage points (-13.2% raw -> -10.9% controlled).
- **12 states excluded from headline totals** (removing 33,027 base-year and 22,692 comparison-year workers, net -10,335 workers):
  - **4 stopped or Q4-stale feeds**: `GA, MS, NV, UT`
  - **8 missing or incomplete worker headcounts**: `AZ, DE, HI, KS, ME, OK, SD, VT`
- **Independent reporting-lag check**: Across 1,361 recent filings (May to Nov 2026), 73% appeared within 3 days, 92% within 7 days, 96% within 14 days, 98% within 28 days, and 100% within 60 days. On the 21 continuous states tracked weekly since 2016, 20,254 workers are scheduled for the next eight weeks vs 24,421 on the same day a year earlier (-17.1%).
- **Why coverage controls matter on other slices**:
  - **2025 vs 2024 (All US)**: Raw 48-state jump of **+29.3%** drops nearly in half to **+15.9%** across 35 continuous states once missing-year (`NC`) and zero-worker (`NY`) archive breaks are removed.
  - **Northeast with `date_basis=notice_date`**: Raw 8-state total is **+6.0%**, but excluding `NJ` and `PA` (which publish layoff dates without filing dates) **reverses** the Northeast comparison to **-12.8%**.

## Files in this folder

- [`yoy-2026-vs-2025-audit.csv`](yoy-2026-vs-2025-audit.csv): Excel-summable state-by-state audit table where `SUM(continuous_base_workers)` = 393,699, `SUM(continuous_compare_workers)` = 347,596, and `SUM(continuous_workers_delta)` = -46,103 reconcile to the exact integer.
- [`rerun_yoy.py`](rerun_yoy.py): Zero-dependency Python 3 CLI that verifies all Excel SUM invariants, saves a JSON receipt and CSV, and diffs against an earlier briefing baseline (`--fail-on-change` exits with status 2 whenever late state filings change totals or verdict).

## Repeat as late December and January filings arrive

```bash
# 1. Save your initial January briefing baseline and Excel audit table
python3 rerun_yoy.py --base-year 2025 --compare-year 2026 --out jan-briefing.json --csv-out yoy-audit.csv

# 2. Next Monday: re-run and see exact states that added late 2026 filings (exit code 2 on change)
python3 rerun_yoy.py --base-year 2025 --compare-year 2026 --baseline jan-briefing.json --fail-on-change

# 3. With a Data Pass key ($99/mo individual or $249/mo 5-seat team), pin 90-day server snapshots
export AILAYOFFS_API_KEY="ail_..."
python3 rerun_yoy.py --base-year 2025 --compare-year 2026 --out jan-briefing.json
# Later: diff directly against the server-pinned X-Warn-Snapshot ID
python3 rerun_yoy.py --base-year 2025 --compare-year 2026 --baseline-snapshot 2026-12-31-... --fail-on-change
```

Get an instant Data Pass key at [ailayoffs.org/pricing#pro-plans](https://ailayoffs.org/pricing?utm_source=github&utm_medium=yoy-kit#pro-plans).
