# US layoff data for hedge funds and analysts: point-in-time WARN notices by stock ticker

[Samples and a free 30-day trial](https://ailayoffs.org/data/investors?utm_source=github&utm_medium=guide). [The test against share prices](https://ailayoffs.org/data/warn-stock-returns?utm_source=github&utm_medium=guide), with what it did not find. This season's list, free: [WARN notices by stock ticker](warn-notices-by-stock-ticker.md).

13,705 US WARN notices for 1,510,097 jobs at 1,654 listed companies since January 2019, 340 of them in the S&P 500, each with the ticker of the company that owned the employer on that day. Beside them, 880 job cuts announced worldwide since January 2023, 571 with a ticker, each marked for what the employer said about AI. Updated every day.

- **Page to cite:** https://ailayoffs.org/data/investors
- **Price of a licence for investment research:** From $20,000 a year per firm, after the free 30-day trial. Ask for a quote: https://ailayoffs.org/data/investors#quote
- **Free for 30 days, with a work address:** the newest 180 days of notices by ticker, same columns as the whole file: https://ailayoffs.org/data/investors#trial
- **Without an email:** [notices of the last 60 days](https://ailayoffs.org/api/warn-listed.csv), [job cuts linked to AI](https://ailayoffs.org/api/register.csv), [job cuts not linked to AI](https://ailayoffs.org/api/checked-cuts.csv) and [what every column holds](https://ailayoffs.org/data/dictionary)

## What an investment desk asks first

**Does the history show what was known on the day?** From May 2022 on, yes: each notice carries the day it first appeared in the data, beside the notice's own date and the first day of the layoff. Earlier rows leave that day blank, so test those from the notice date with care. For Texas, Florida, Washington, California and Illinois it is the day the state received the notice, which can be a few days before its list showed it. Announced job cuts carry the day they were first published here, from Sep 16, 2026. Rows are corrected in place when a source changes a figure.

**Are companies that left the market in it?** Yes, on request, for US listings. Add &delisted=true to the address for the notices of companies that were listed on the day and have left the market since, such as Yellow or Nordstrom, with the day each listing ended. Add &cik=true for the number each US-listed company files under at the SEC, to join the file to Compustat or to the filings. Foreign listings that have ended are not in it.

**Whose ticker does a subsidiary's notice carry?** That of the company that owned the employer on that day, never one that sold it earlier or bought it later. It matters: of 3,649 notices at listed companies since January 2025, 641 (18 in 100) carry a name that doesn't say whose they are. How we counted: https://ailayoffs.org/data/warn-notice-alerts

**Does a notice predict the share price?** Across 2,838 WARN filing episodes at 1,091 companies listed on the New York Stock Exchange or Nasdaq, 2019 to 2026, the shares lagged the S&P 500 by 3.9% on average in the three months before the notice date, a measurable move (95% range −6.2 to −1.7 points). In the three trading days around it they lagged the S&P 500 by 0.1%, within chance (95% range −0.4 to +0.3 points). In the three months after it they beat the S&P 500 by 0.6%, within chance (95% range −1.5 to +2.6 points). Measured from the first trading day after each notice first appeared in the data (1,389 episodes at 692 companies, 2022 to 2026), the shares had already lagged the S&P 500 by 3.0% in the three months before, a measurable move (95% range −4.4 to −1.4 points); around that day they lagged the S&P 500 by 0.3%, a measurable move (95% range −0.61 to −0.01 points), and over the next three months they lagged the S&P 500 by 2.2%, a measurable move (95% range −3.6 to −0.8 points). The risk factors account for that move: a portfolio that held those filers for the same three months earned −1.3% a year after the Fama-French five factors and momentum (t = −0.43), no measurable alpha. The whole test: https://ailayoffs.org/data/warn-stock-returns

**How is it delivered?** As CSV at an address of your own, updated every day, for a scheduled job: add since=YYYY-MM-DD for the rows new since a day. One company at a time by web domain or ticker, as JSON. A file of the week's changes comes by email.

**What is missing?** A few states publish no list, and employers with fewer than 100 people need not file. Notices dated 2019 to 2024 come from 40 to 44 states a year.

## What the licence opens

- Written licence terms for use in investment research, including in models and internal products
- Both files with the ticker, exchange and listed parent of every listed employer, and the day each row first appeared
- Every US WARN notice at a listed company since January 2019, each carrying its ticker (10,167 dated 2019 to 2024 at 1406 listed companies, and every one since), with the day it was first seen where that is known (from May 2022)
- Both files updated at the same addresses as new cuts are recorded, and a file of the week's changes by email
- The WARN file at a keyed address of your own, updated every day, for your own job to pull, with the rows new since any day
- An extract of the history for your list of tickers, every row with its source
- Notes of what changed at each update, and direct answers about any row

## Announced job cuts by year

| Announced in | Cuts | Linked to AI | With a ticker |
|---|---|---|---|
| 2023 | 18 | 12 | 12 |
| 2024 | 34 | 29 | 26 |
| 2025 | 113 | 86 | 71 |
| 2026 | 715 | 297 | 462 |

Not for investment research? The same notices for sales, recruiting, risk or journalism are in the CSV & API Data Pass, $99 a month, or $990 a year: https://ailayoffs.org/pricing?from=assistant-investors#pro-plans

More free files of US layoff notices: [the front page of this repository](../README.md).
