# Weekly WARN Watchlist Change Detector

A one-time US WARN spreadsheet goes stale within days as states post late notices, revise headcounts, shift layoff dates across months and clean up duplicate filings.

This folder gives workforce analysts, credit/vendor-risk teams and labor economists a repeatable, zero-dependency Python workflow that detects **meaningful changes** across an existing employer watchlist (up to 200 employer names, web domains or stock tickers per call) via `POST https://ailayoffs.org/api/v1/warn-changes`.

Interactive browser proof: [ailayoffs.org/data/warn-changes](https://ailayoffs.org/data/warn-changes?utm_source=github&utm_medium=watchlist-kit)

## Proof on a real 7-day public reporting cycle (Dec 19 to Dec 26, 2026)

Both extracts cover the exact same scheduled layoff window (December 26, 2026 through March 19, 2027), so every diff is a genuine state update rather than a rolling window change:

- **391 notices (35,202 jobs) -> 462 notices (42,915 jobs)**: **+7,713 net stated jobs** in 7 days
- **80 meaningful changes** vs **267 cosmetic or source-feed updates** (0 jobs affected, cleanly suppressed with `meaningful: true`)
- **2 duplicate merges** removing **46 double-counted jobs** (Amentum CO `-41`, CNH Industrial IA `-5`)
- **1 cross-month layoff shift** moving **42 jobs** from December 31, 2026 to February 28, 2027 (Morrison Child and Family Services OR, also renamed from `HS/PRS - Morrison Home Study` across snapshots without inventing phantom layoffs)

Running `watchlist.txt` (8 employers) against that cycle returns **+452 net stated jobs across 7 meaningful changes** (with 7 cosmetic or source-feed updates suppressed):

- **6 changed**: Amentum (`-41` CO duplicate merge + `+69` KY notice = `+28` net), Thermo Fisher Scientific (`+423` NC), Owens & Minor (revised VA closure), CNH Industrial (`-5` IA duplicate merge), Morrison Child and Family Services (`42` jobs moved Dec -> Feb, `0` net across quarter), Kroger (`+6` OH)
- **2 unchanged in window**: General Motors (`source_changed`, `0` jobs affected), Wells Fargo (location formatting update only, `0` jobs affected)

## Quickstart

### 1. Run the real Dec 19 to Dec 26 proof locally (no key required)

```bash
python3 detect_changes.py --watchlist watchlist.txt --demo
```

### 2. Automate every reporting cycle with a CSV & API Data Pass ($99/mo)

Get your Bearer key at [ailayoffs.org/pricing#pro-plans](https://ailayoffs.org/pricing?utm_source=github&utm_medium=watchlist-kit#pro-plans) (self-serve Stripe Checkout, no account required, 90-day snapshot retention).

```bash
export WARN_KEY="your_data_pass_key"

# First run: captures your baseline snapshot ID in .warn_snapshot_id
python3 detect_changes.py --watchlist watchlist.txt

# Weekly cron / Monday pull: diffs only meaningful changes and advances .warn_snapshot_id
python3 detect_changes.py --watchlist watchlist.txt --csv weekly-watchlist-changes.csv
```

Your watchlist travels inside the private JSON `POST` body (never in URL logs) and accepts employer names, corporate domains (`gm.com`, `thermofisher.com`) or stock tickers (`TMO`, `NYSE:GM`, `OMI`).
