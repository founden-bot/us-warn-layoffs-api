# Live Portfolio Watchlist Update Kit (WARN Lineage + SEC Form 8-K + PDF Letters)

Built for equity, credit, vendor-risk, and workforce analysts maintaining a live watchlist of employers across a portfolio. Unites three primary-source channels into one traceable, report-ready update:

1. **US WARN filing lineage diffs** (new filings, revised headcounts, moved layoff dates, duplicate merges, and withdrawals, suppressing cosmetic feed noise) resolved across **4,011 verified subsidiary and DBA owner patterns** (excluding namesakes) and joined to **employer WARN PDF letters** when published.
2. **SEC Form 8-K Item 2.05 restructuring disclosures** (which capture roughly 3 in 4 listed-company layoffs that never hit state WARN lists), with direct SEC EDGAR URLs and an explicit `sec_only_no_warn` flag.
3. **Corporate and AI-attributed register announcements**, keeping employer-confirmed AI attribution strictly separate from press claims.

- **Interactive portfolio workbench**: [ailayoffs.org/data/portfolio-watch](https://ailayoffs.org/data/portfolio-watch?utm_source=github&utm_medium=portfolio-kit)
- **Public preview API (up to 25 holdings)**: `POST https://ailayoffs.org/api/portfolio-watch`
- **Authenticated Data Pass API (up to 200 holdings + 90-day pinned `X-Warn-Snapshot` diffs)**: `GET / POST https://ailayoffs.org/api/v1/portfolio-watch`
- **MCP tool**: `check_portfolio_watchlist_updates` on `https://ailayoffs.org/mcp`

## Verified multi-source proof (12-holding institutional portfolio)

Included in this folder as runnable, report-ready files:

- [`weekly-portfolio-memo.md`](weekly-portfolio-memo.md): Copy-paste weekly briefing memo covering **8 of 12 changed holdings** (**+573 net WARN jobs** across 8 material WARN changes with **3 cosmetic edits suppressed**, **2 employer WARN PDF letters**, and **3 SEC Form 8-K Item 2.05 filings** including **2 SEC-only cuts** at GoPro and Beyond Meat that never appeared on state WARN lists).
- [`portfolio-deltas.csv`](portfolio-deltas.csv): Holding-by-holding Excel-summable reconciliation table.
- [`evidence-ledger.csv`](evidence-ledger.csv): Granular item-by-item citation ledger with `primary_source_url`, `letter_url`, `record_id`, and `matched_via`.
- [`portfolio.txt`](portfolio.txt): Sample 12-holding portfolio watchlist.
- [`update_portfolio.py`](update_portfolio.py): Zero-dependency Python 3 CLI that persists your latest 90-day `X-Warn-Snapshot` ID in `.portfolio-state.json`, verifies all Excel SUM invariants, emits Markdown + CSVs, and exits with status `2` on `--fail-on-change` whenever material changes hit your holdings.

## Automate weekly portfolio updates

```bash
# 1. Preview without a key (up to 25 holdings)
python3 update_portfolio.py --portfolio-file portfolio.txt --mode cycle --memo-out weekly-memo.md

# 2. Recurring Monday automation with a Data Pass key ($99/mo individual, $249/mo 5-seat team; up to 200 holdings)
export AILAYOFFS_API_KEY="ail_..."
python3 update_portfolio.py \
  --portfolio-file portfolio.txt \
  --state-file .portfolio-state.json \
  --memo-out weekly-portfolio-memo.md \
  --csv-out portfolio-deltas.csv \
  --evidence-csv-out evidence-ledger.csv \
  --fail-on-change
```

Get an instant Data Pass key at [ailayoffs.org/pricing#pro-plans](https://ailayoffs.org/pricing?utm_source=github&utm_medium=portfolio-kit#pro-plans).
