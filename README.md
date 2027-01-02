# US WARN notices

US employers must tell their state about 60 days before a mass layoff or a site closing. These filings are WARN notices. We read the official lists of **47 states and Washington DC** every day and normalize them into one schema. Here you find them as free CSV files, by REST API and MCP, and inside Excel, Google Sheets, Claude, Cursor, and ChatGPT.

## Supplier site wind-downs, closures & WARN amendments (procurement & vendor risk)

Primary-source US WARN audit distinguishing permanent supplier site closures (3,032 active 2025-2026 closures) from temporary shutdowns (61), verified stays-open transfers (22), partial layoffs (3,917), later amendments (22.4%), and closure-blind US states (27.3% across 18 states).

- **Interactive supplier checker (up to 12 suppliers free):** [ailayoffs.org/data/supplier-risk](https://ailayoffs.org/data/supplier-risk?utm_source=github&utm_medium=readme&utm_campaign=supplier-risk)
- **Morning supplier alerts ($49/mo, 30 days free):** [Customer & Supplier Watch](https://ailayoffs.org/customer-watch?utm_source=github&utm_medium=readme&utm_campaign=supplier-risk)
- **Files in `data/`:** `supplier_site_wind_downs.csv`, `supplier_amendments_and_rescissions.csv`, `supplier_closure_vs_reduction_summary.csv`, and `verify_supplier_sites.py`

| You want | Go to |
| --- | --- |
| All states in one spreadsheet, free | [The last 12 months as one CSV](https://github.com/founden-bot/us-warn-layoffs-api/releases/download/all-states/us-warn-notices-last-12-months.csv) |
| One state, such as California, Texas or Ohio | [A small CSV for every state](https://github.com/founden-bot/us-warn-layoffs-api/tree/main/data/us-warn-notices-by-state) |
| When each round starts in Ohio and Washington | [19 rounds at four sites](examples/layoff-rounds), [calendar](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/examples/layoff-rounds/layoff-rounds.ics) and [CSV](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/examples/layoff-rounds/layoff-rounds.csv) |
| Which Ohio jobs are affected in each round | [Two employers, 330 jobs by title and date](examples/ohio-layoffs-2027), Excel and CSV |
| Only layoffs that have not started yet | [Excel planner](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-layoff-planner.xlsx) or [The next 90 days](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/upcoming-us-layoffs.csv) (CSV) |
| Only factories, warehouses, stores and offices that close | [The closing sites](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-closing-sites.csv) |
| New notices every morning, by API | [WARN notices API](https://ailayoffs.org/data/warn-notices-api?utm_source=github&utm_medium=readme), free for 30 days |
| One company, or a list of companies | [Free, no key](#one-companys-layoffs-free-and-without-a-key) |
| An email when a company on your own list files a notice | [Nine alert services compared, with prices](WARN_NOTICE_ALERTS.md) |
| Detect meaningful changes in a WARN watchlist (revisions, moved dates, merges) | [Weekly watchlist change detector](examples/watchlist-change-detector) and [interactive Dec 19-26 proof](https://ailayoffs.org/data/warn-changes?utm_source=github&utm_medium=readme) |
| Defend a 2026 vs 2025 year-over-year layoff comparison across identical places and coverage | [January briefing YoY kit](examples/yoy-2026-briefing) and [interactive coverage stress test](https://ailayoffs.org/data/yoy-comparison?utm_source=github&utm_medium=readme) |
| Maintain a live portfolio watchlist with traceable WARN, SEC 8-K, and PDF letter updates | [Portfolio watchlist update kit](examples/portfolio-watchlist-update) and [interactive portfolio workbench](https://ailayoffs.org/data/portfolio-watch?utm_source=github&utm_medium=readme) |
| The job titles being cut and whom to contact | [The Data Pass](https://ailayoffs.org/pricing?utm_source=github&utm_medium=readme#pro-plans), $99 a month |

<!-- january-2027-warn-start -->
## January 2027 US WARN Restructuring Wave (2027-01-02)

As of **2027-01-02**, **191 US WARN notices** from **153 employers** across **31 states** take effect in January 2027 covering **18,877 workers** (**119 notices / 10,905 workers** in Jan 1 to 15; **75 site closures**; **72 public-company ticker matches**). Full Q1 2027 totals **328 notices** and **32,422 workers** (**145 ticker matches**), alongside **121 parsed California WARN employer letters** with role-level job titles.

- [`data/2027-warn-wave-brief.md`](data/2027-warn-wave-brief.md): Verifiable 2027-01-02 restructuring wave brief and buyer routing table
- [`data/us_warn_2027_by_state_and_month.csv`](data/us_warn_2027_by_state_and_month.csv): Complete 2027 WARN counts by state and month (2027-01-02)
- [`data/january_2027_top_employers_2027-01-02.csv`](data/january_2027_top_employers_2027-01-02.csv): Largest January 2027 filings with tickers, NAICS sector, closure flag, and primary state filing links
- [`data/january_2027_warn_sample.csv`](data/january_2027_warn_sample.csv) & [`data/recent_30d_warn_filings_sample.csv`](data/recent_30d_warn_filings_sample.csv): Production-schema sample CSVs
- [`data/january_2027_state_coverage.csv`](data/january_2027_state_coverage.csv) & [`data/verify_january_2027_warn.py`](data/verify_january_2027_warn.py): State coverage matrix and live API verifier

| Team tracking January 2027 layoffs | Free live workbench & sample | Full daily export / alerts (self-serve Stripe) |
| --- | --- | --- |
| **Executive Recruiters & Outplacement** | [January WARN Workbench](https://ailayoffs.org/data/january-warn-feed?utm_source=github&utm_medium=readme&utm_campaign=jan2027-wave) · [Recruiting Feed](https://ailayoffs.org/data/recruiters?utm_source=github&utm_medium=readme&utm_campaign=jan2027-wave) | [CSV & API Data Pass ($99/mo or $249/mo 5-seat Team)](https://ailayoffs.org/pricing?from=gh-jan27#pro-plans) |
| **Labor & Business Journalists** | [Newsroom Feeds & Free Embeds](https://ailayoffs.org/layoff-news/how-we-report?utm_source=github&utm_medium=readme&utm_campaign=jan2027-wave) · [2027 Wave Brief API](https://ailayoffs.org/api/briefs/2027-warn-wave) | [$49 One-Time Full 2025+ WARN CSV](https://ailayoffs.org/warn-notices/download?from=gh-jan27) · [$29/mo Pro Alerts](https://ailayoffs.org/layoff-alerts?from=gh-jan27#start) |
| **Workforce & HR/Comp Analysts** | [10-Sector Explorer](https://ailayoffs.org/data/sector-explorer?utm_source=github&utm_medium=readme&utm_campaign=jan2027-wave) · [SOC 2018 AI Exposure](https://ailayoffs.org/data/warn-occupations?utm_source=github&utm_medium=readme&utm_campaign=jan2027-wave) | [CSV & API Data Pass ($99/mo)](https://ailayoffs.org/pricing?from=gh-jan27#pro-plans) · [Academic Licence ($990/yr)](https://ailayoffs.org/data/research-licence?from=gh-jan27) |
| **Equity, Credit & Vendor-Risk Researchers** | [Earnings & S&P 500 Watch](https://ailayoffs.org/data/earnings-watch?utm_source=github&utm_medium=readme&utm_campaign=jan2027-wave) · [Portfolio Watch](https://ailayoffs.org/data/portfolio-watch?utm_source=github&utm_medium=readme&utm_campaign=jan2027-wave) | [Data Pass ($99/mo, 2019+ Ticker CSV)](https://ailayoffs.org/pricing?from=gh-jan27#pro-plans) · [Company Watch ($49/mo, 30d free)](https://ailayoffs.org/customer-watch?from=gh-jan27) |
<!-- january-2027-warn-end -->

## The same notices, by kind of work

Each list is free by email for 30 days, without a card.

| You are | What you get |
| --- | --- |
| A financial advisor | [401(k) rollover prospecting: layoffs with each employer's 401(k)](https://ailayoffs.org/data/wealth-advisors?utm_source=github&utm_medium=readme): the average account, the record keeper and employer stock. [The largest, in one file](guides/layoffs-with-401k-for-advisors.md), and [five of each state as a free data set](https://huggingface.co/datasets/ailayoffs/us-layoffs-with-employer-401k-form-5500) |
| An employment lawyer | [Less than 60 days' WARN notice: layoffs on short notice](https://ailayoffs.org/data/employment-lawyers?utm_source=github&utm_medium=readme): the days between the notice and the layoff, beside the 60 the law usually asks. [The largest, in one file](guides/layoffs-on-short-notice.md), and [five of each state as a free data set](https://huggingface.co/datasets/ailayoffs/us-layoffs-less-than-60-days-warn-notice) |
| A sales or RevOps team | [Layoffs as a sales trigger](https://ailayoffs.org/data/revops?utm_source=github&utm_medium=readme): companies cutting jobs or closing a site, by website, for a CRM. [The largest, in one file](guides/layoffs-as-a-sales-signal.md), and [the newest 25 as a free data set](https://huggingface.co/datasets/ailayoffs/companies-cutting-jobs-by-website-sales-trigger) |
| A credit manager or supplier | [Early warning for trade credit: which of your customers filed a notice](https://ailayoffs.org/customer-watch?utm_source=github&utm_medium=readme), and [how often a notice came before a bankruptcy](https://ailayoffs.org/data/layoffs-before-bankruptcy?utm_source=github&utm_medium=readme). [The newest cases, in one file](guides/early-warning-trade-credit.md) |
| A landlord, lender or purchasing team | [Watch your tenants, borrowers or suppliers by name](https://ailayoffs.org/customer-watch?utm_source=github&utm_medium=readme): paste up to 1,000, see free who filed a notice, and get an email the morning after the next one does. [Nine such services compared](WARN_NOTICE_ALERTS.md) |
| An investor or analyst | [WARN notices and job cuts by stock ticker](https://ailayoffs.org/data/earnings-watch?utm_source=github&utm_medium=readme), for this earnings season. [The largest, in one file](guides/warn-notices-by-stock-ticker.md) |
| A fund that tests signals | [The history by ticker, as it was known on each day](https://ailayoffs.org/data/investors?utm_source=github&utm_medium=readme), with a free trial. [What a desk asks first](guides/layoff-data-for-investment-research.md), and [layoffs told to the SEC in Form 8-K, Item 2.05](guides/layoffs-reported-to-the-sec-item-2-05.md) |
| A software company or data platform | [The feed to show in your own product](https://ailayoffs.org/data/for-platforms?utm_source=github&utm_medium=readme): samples, licence and price. [All of it in one file](guides/layoff-data-in-your-product.md) |
| A recruiter | [Layoffs ahead whose people fit your open roles](https://ailayoffs.org/data/recruiters?utm_source=github&utm_medium=readme), such as engineers or nurses. [The largest by kind of job, in one file](guides/find-laid-off-engineers-and-others.md) |
| A staffing agency | [Every new notice, by state, as a spreadsheet each Monday](https://ailayoffs.org/warn-notices/download?utm_source=github&utm_medium=readme). [This month's by state, and the largest](guides/weekly-layoff-list-by-state.md) |
| Hiring advisors or bankers | [Banks, lenders and wealth firms with a layoff ahead](https://ailayoffs.org/layoff-lists/banks-and-finance?utm_source=github&utm_medium=readme). [All of them in one file](guides/banks-and-wealth-firms-laying-off.md) |
| Working in a spreadsheet | [Check your company list in Excel or Google Sheets](guides/layoff-notices-in-excel-and-google-sheets.md), free |
| An outplacement firm | [Layoffs ahead with the official to contact](https://ailayoffs.org/data/outplacement-and-recruiting?utm_source=github&utm_medium=readme), and [employers likely to file again](guides/companies-likely-to-lay-off-again.md). [The largest, in one file](guides/leads-for-outplacement-firms.md) |
| A buyer of machinery or real estate | [Factories and warehouses closing in the next 90 days](guides/factories-and-warehouses-closing.md), with the street address where the state gives one |
| An affected worker checking a layoff or AI exposure | [January 2027 US layoffs](https://ailayoffs.org/layoffs/january-2027?utm_source=github&utm_medium=readme&utm_campaign=jan2027-worker-transition), [California SB 951 & CA WARN notices](https://ailayoffs.org/warn-notices/california?utm_source=github&utm_medium=readme&utm_campaign=jan2027-worker-transition), [what jobs AI is replacing](https://ailayoffs.org/what-jobs-will-ai-replace?utm_source=github&utm_medium=readme&utm_campaign=jan2027-worker-transition), [free 60-second severance & WARN check](https://ailayoffs.org/severance-check?utm_source=github&utm_medium=readme&utm_campaign=jan2027-worker-transition), and [paid remote AI-training bridge work](https://ailayoffs.org/laid-off/ai-training-work?utm_source=github&utm_medium=readme&utm_campaign=jan2027-worker-transition) |
| A researcher or reporter who needs the past | [WARN notices since 1988: counts by year and state, and the whole file](guides/historical-warn-notices-since-1988.md) |

<!-- all states in one file: written by integrations/huggingface/all-states.mjs -->
[Did Meta give a reason for cutting 1,395 jobs in Washington?](examples/layoff-reasons/) Compare seven original state letters with company statements and reporting. Includes a free spreadsheet and a Python example.

<!-- ai-vs-broader:start -->
## AI-Attributed vs. Broader Layoffs at the Same Employer

Workforce briefings often conflate an employer's total layoffs with AI displacement. Across **60 employers** in our live register (scanned through 2026-12-29), headlines tied **120,449 roles** to AI (**19,791** counted as primary-source AI-attributed) while those same employers also announced **99 separate non-AI rounds** covering **82,974 roles**.

- **Interactive workbench & Markdown citation memos:** [ailayoffs.org/data/ai-vs-broader-layoffs](https://ailayoffs.org/data/ai-vs-broader-layoffs?utm_source=github&utm_medium=readme&utm_campaign=ai-vs-broader)
- **Free files in `data/`:** [`employer_ai_vs_broader_summary.csv`](data/employer_ai_vs_broader_summary.csv) (382 employers), [`employer_ai_vs_broader_sources.csv`](data/employer_ai_vs_broader_sources.csv) (per-disclosure `source_url` verification), and [`verify_ai_vs_broader.py`](data/verify_ai_vs_broader.py) (zero-dependency Python 3 verifier)
- **Follow the next disclosure:** [Free email alerts](https://ailayoffs.org/data/ai-vs-broader-layoffs?utm_source=github&utm_medium=readme&utm_campaign=ai-vs-broader#follow) or RSS feed (`https://ailayoffs.org/data/ai-vs-broader-layoffs/feed.xml`)

| Employer | Explicit AI | Mixed AI | Press/Denied | Counted AI | Separate Non-AI |
|---|---:|---:|---:|---:|---:|
| [Amazon](https://ailayoffs.org/companies/amazon?utm_source=github&utm_medium=readme&utm_campaign=ai-vs-broader) | 0 (0) | 2 (14,000) | 2 (16,000) | 0 | 3 (250) |
| [UPS](https://ailayoffs.org/companies/ups?utm_source=github&utm_medium=readme&utm_campaign=ai-vs-broader) | 0 (0) | 0 (0) | 1 (0) | 0 | 1 (30,000) |
| [Intesa Sanpaolo](https://ailayoffs.org/companies/intesa-sanpaolo?utm_source=github&utm_medium=readme&utm_campaign=ai-vs-broader) | 0 (0) | 2 (21,400) | 0 (0) | 0 | 1 (6,800) |
| [Volkswagen](https://ailayoffs.org/companies/volkswagen?utm_source=github&utm_medium=readme&utm_campaign=ai-vs-broader) | 0 (0) | 1 (1,000) | 0 (0) | 0 | 2 (19,500) |
| [Verizon](https://ailayoffs.org/companies/verizon?utm_source=github&utm_medium=readme&utm_campaign=ai-vs-broader) | 0 (0) | 0 (0) | 2 (13,000) | 0 | 1 (500) |
| [Accenture](https://ailayoffs.org/companies/accenture?utm_source=github&utm_medium=readme&utm_campaign=ai-vs-broader) | 0 (0) | 1 (11,000) | 0 (0) | 0 | 1 (950) |
| [Dow Inc.](https://ailayoffs.org/companies/dow-inc?utm_source=github&utm_medium=readme&utm_campaign=ai-vs-broader) | 0 (0) | 1 (4,500) | 0 (0) | 4,500 | 3 (4,300) |
| [T-Mobile](https://ailayoffs.org/companies/t-mobile?utm_source=github&utm_medium=readme&utm_campaign=ai-vs-broader) | 0 (0) | 1 (5,000) | 0 (0) | 5,000 | 2 (77) |
| [Intel](https://ailayoffs.org/companies/intel?utm_source=github&utm_medium=readme&utm_campaign=ai-vs-broader) | 0 (0) | 1 (0) | 0 (0) | 0 | 3 (0) |
| [Block (Square)](https://ailayoffs.org/companies/block-square?utm_source=github&utm_medium=readme&utm_campaign=ai-vs-broader) | 0 (0) | 2 (4,000) | 0 (0) | 4,000 | 2 (931) |

<!-- ai-vs-broader:end -->

## All states in one free spreadsheet

**4,140 US layoff notices (WARN notices) from 44 states and Washington DC in one CSV file**, covering 365,819 workers where the state gives a number: every notice of the 12 months to December 29, 2026. 468 of these layoffs have not started yet, and 1,353 close the whole site. Free, no sign-up, renewed every week.

- **Download the CSV:** https://github.com/founden-bot/us-warn-layoffs-api/releases/download/all-states/us-warn-notices-last-12-months.csv
- **For a program or an assistant,** as plain text: https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-warn-notices-last-12-months.csv
- **One state only,** in Google Sheets: `=IMPORTDATA("https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-warn-notices-by-state/texas.csv")`, or [any other state's file](https://github.com/founden-bot/us-warn-layoffs-api/tree/main/data/us-warn-notices-by-state)
- **What the columns mean, and the count for every state:** [dataset card](https://huggingface.co/datasets/ailayoffs/us-warn-notices-all-states)

Each row has the employer, place, state, notice date, first day of the layoff, workers and whether the site closes. Not in it: Arkansas, Minnesota, Nevada, New Hampshire, West Virginia and Wyoming. Free for your own work, research and reporting with the credit "AI Layoffs (ailayoffs.org)"; in a product you sell it is a licence.
<!-- end of the all-states file -->

## Hiring by state and date in Excel

[**Download the Excel hiring planner**](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-layoff-planner.xlsx). For January 2027, choose Ohio and a minimum of 100 jobs. You’ll see 4 notices covering 599 stated jobs. A first layoff date can be just one round of cuts. The workbook links to weekly email updates for the whole state, free for 30 days without a card. [Six California entries added to the January file](https://github.com/founden-bot/us-warn-layoffs-api/tree/main/examples/january-2027-update) explain the increase of 778 listed jobs between December 26 and 30. Four sites had 2023 notice dates. [Follow daily changes by CSV or API for $99 a month](https://ailayoffs.org/data?utm_source=github&utm_medium=dataset&utm_campaign=ca-dates#pro-plans).

## Every US layoff still ahead, in Google Sheets with one formula

```
=IMPORTDATA("https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/upcoming-us-layoffs.csv")
```

**457 US WARN notices covering 43,215 stated jobs** have effective dates between December 30, 2026 and March 30, 2027.

Paste it in the first cell of an empty sheet. The columns are the start date, employer, place, state, people, whether the site closes, and the notice date. The file is renewed every week. For one state only:

```
=QUERY(IMPORTDATA("https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/upcoming-us-layoffs.csv"), "select * where Col4 = 'Texas' order by Col5 desc", 1)
```

[How to use the list for recruiting](https://ailayoffs.org/data/recruiters?utm_source=github&utm_medium=readme).

## US plants, warehouses and stores that are closing

These notices identify a site closure. The file excludes closures marked temporary, but some notices leave the duration open. The date is when layoffs are scheduled to start. A site may close later. We classify sites as factories, warehouses, stores, offices or other sites and refresh the list weekly.

```
=IMPORTDATA("https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-closing-sites.csv")
```

As a page: https://ailayoffs-us-warn-layoffs-tracker.static.hf.space/closings.html. As a dataset: [Hugging Face](https://huggingface.co/datasets/ailayoffs/us-plant-and-store-closings-list) and [Kaggle](https://www.kaggle.com/datasets/ailayoffs/us-plant-and-store-closings-list). New closings by email, free for 30 days: https://ailayoffs.org/layoff-lists/closing-sites

## One company's layoffs, free and without a key

```bash
curl "https://ailayoffs.org/api/layoffs?company=Intel"
```

A sentence you can show, how many US layoff notices the company has on file and for how many workers, how many of those layoffs have yet to start, the newest three with their source, and the page to credit. Ask by `company`, `domain` or `ticker`. Free in a product too, with a visible link to that page: https://ailayoffs.org/data/warn-notices-api#one-company

## A whole list of companies, free and without a key

```bash
npx warn-notices-api companies.txt
```

One company a line: a name, a web domain or a stock ticker, mixed as you have them. Or as one call, up to 100 at a time:

```bash
curl -X POST https://ailayoffs.org/api/v1/company-list \
  -H "Content-Type: application/json" \
  -d '{"companies":["Boeing","intel.com","NYSE:F","Tyson Foods"]}'
```

For each company: how many US layoff notices it has on file and for how many workers, the next layoff that has not started yet, its announced job cuts, and the page to credit. The list is not kept.

**To hear the morning one of them files,** send the same list with your address. We email you a button, and the watch starts once you press it: free for 30 days, no card, then $49 a month. It also finds notices filed under the name of a subsidiary or a plant.

```bash
curl -X POST https://ailayoffs.org/api/v1/watch \
  -H "Content-Type: application/json" \
  -d '{"email":"you@yourcompany.com","companies":["Boeing","Acme Supply, Toledo, Ohio"]}'
```

## WARN notices API: one call for the new layoff notices

```bash
curl "https://ailayoffs.org/api/v1/warn-notices?state=CA,TX&min_jobs=50" \
  -H "Authorization: Bearer $AILAYOFFS_KEY"
```

JSON or CSV, newest first, from 44 states and Washington DC. Each notice has a stable `id`, the employer as filed, the name people know it by, its website, its industry (NAICS), the notice date, the first day of the layoff, the number of jobs, whether the site closes, and the day we first saw it.

- **Filter by** `state`, `since`, `upcoming`, `closure`, `min_jobs`, `company`, `industry`, or `domain` (up to 200 company websites a call, to check the accounts in a CRM).
- **In JavaScript:** `npm install warn-notices-api` ([package](https://www.npmjs.com/package/warn-notices-api), [source](packages/warn-notices-api)).
- **Price:** the key is free for 30 days, no card. After that the notices call costs $29 a month, and $99 a month adds a year of history, the job titles being cut and the official to contact.
- **Get a key and read the fields:** https://ailayoffs.org/data/warn-notices-api
- [Compare the notice sources and their prices](https://ailayoffs.org/data/compare?utm_source=github&utm_medium=readme).

### Get the key by one command

```bash
curl -X POST https://ailayoffs.org/api/v1/keys \
  -H "Content-Type: application/json" \
  -d '{"email":"you@yourcompany.com"}'
```

We email you a button. Press it and the key follows: free for 30 days, no card, nothing renews by itself. The same on a page: https://ailayoffs.org/data/key

## Check the companies in your own spreadsheet

Select the names, websites or tickers in a sheet and press Check: a new sheet shows which of them filed a US layoff notice, for how many people, and when the next layoff starts. The check is free and needs no account.

- **Excel** (web, Windows, Mac): [how to add it](https://ailayoffs.org/data/excel)
- **Google Sheets**: [one script to paste](https://ailayoffs.org/data/google-sheets)
- **Superhuman Docs** (formerly Coda): the code of our add-on is in [`superhuman-docs/`](./superhuman-docs/)

## In Claude, ChatGPT, Cursor and other assistants

Connect `https://ailayoffs.org/mcp` and ask in your own words: "Which employers in Ohio filed a layoff notice this month?" Every tool only reads, and no key is needed. In the Official MCP Registry it is `org.ailayoffs/ai-layoffs`.

```bash
# Claude Code
claude mcp add --transport http ai-layoffs https://ailayoffs.org/mcp

# Gemini CLI
gemini extensions install https://github.com/founden-bot/us-warn-layoffs-api
```

Claude Desktop, Cursor and Windsurf:

```json
{
  "mcpServers": {
    "ai-layoffs": { "type": "http", "url": "https://ailayoffs.org/mcp" }
  }
}
```

Where a program can only start a local server: `npx -y @ailayoffs/mcp-server`. Without a key an assistant gets up to 40 answers an hour. With a key (as `AILAYOFFS_API_KEY`, or in the header `Authorization: Bearer YOUR_KEY`) there is no such limit, and the answers are longer. In Claude Code you can also add it as a plugin: `/plugin marketplace add founden-bot/us-warn-layoffs-api`, then `/plugin install ai-layoffs@ai-layoffs`.

The main pages of our site also answer in plain text: `curl -H "Accept: text/markdown" https://ailayoffs.org/warn-notices`.

## Python, R and Stata: `pip install ailayoffs`

Load US WARN notices keyed to stock ticker and **10-digit SEC CIK** (Compustat / EDGAR format), weekly state layoff series since 2016, and the AI Layoffs Register straight into **pandas**, **R**, or **Stata (`.dta`)** : free without a key for the open tables and last 60 days of listed notices:

```bash
pip install ailayoffs
```

```python
import ailayoffs as al

notices = al.listed_notices()                  # last 60 days, with ticker, exchange & 10-digit SEC cik
weeks   = al.weekly("TOTAL")                   # US WARN layoffs week by week since 2016
cuts    = al.register()                        # job cuts worldwide linked to AI
matches = al.companies(["Boeing", "intel.com", "NYSE:F"])

# Full panel since January 2019 (including delisted firms) with a free 30-day key or Data Pass / Research Licence:
al.request_key("you@organization.com")
panel = al.listed_notices(key="YOUR_KEY", delisted=True)
```

Save any table straight to a Stata 14+ `.dta` file from the command line:

```bash
ailayoffs weekly weekly.dta
ailayoffs listed-notices notices.dta
```

Full Python, R, and Stata guide: https://ailayoffs.org/data/python-r-stata · Package source: [`packages/python/`](./packages/python/) · SEC CIK + Compustat join example: [`examples/python_cik_compustat_join.py`](./examples/python_cik_compustat_join.py)

## Ready-made lists of layoffs that have not started yet

Each page shows the largest ones and sends the whole list as a spreadsheet to a work email, free for 30 days, no card.

- **All US layoffs ahead:** https://ailayoffs.org/layoff-lists/us
- **By state,** for example https://ailayoffs.org/layoff-lists/california or https://ailayoffs.org/layoff-lists/new-york
- **By month:** https://ailayoffs.org/layoff-lists/january-2027
- **By industry:** https://ailayoffs.org/layoff-lists/healthcare, https://ailayoffs.org/layoff-lists/manufacturing-and-energy and eight more
- **Closing sites:** https://ailayoffs.org/layoff-lists/closing-factories, https://ailayoffs.org/layoff-lists/closing-warehouses, https://ailayoffs.org/layoff-lists/closing-stores-and-restaurants, https://ailayoffs.org/layoff-lists/closing-offices

## US layoffs with each employer's 401(k), for financial advisors

Which employers are laying people off, and what stands in their 401(k): the notices of the last 90 days and ahead, with the average account, the record keeper and the company stock from the employer's own yearly report to the US Labor Department (Form 5500). The largest ones by state are free on [the page](https://ailayoffs.org/data/wealth-advisors) and by the MCP tool `query_layoffs_with_401k`. The whole list needs a key, free for 30 days:

```bash
curl "https://ailayoffs.org/api/v1/layoffs-401k?state=TX&min_average=100000" -H "Authorization: Bearer YOUR_KEY"
```

The estimate of what the people leaving hold is ours (people, times the share of staff with an account, times the average account), and every answer says so. No person who lost a job is named.

## US layoffs on short notice, for employment lawyers

US law asks larger employers for 60 days' notice before a big layoff, and a few states ask for more. This call lists the layoffs of the last 90 days and ahead with the days between the notice and the first day of the layoff, the days the law there usually asks, and the reason the employer's letter gives where we read it. The law has exceptions, so a short notice is a place to start reading, never a finding. Today's list: https://ailayoffs.org/data/employment-lawyers

```bash
curl "https://ailayoffs.org/api/v1/days-of-notice?state=NY,NJ&short=true" -H "Authorization: Bearer YOUR_KEY"
```

## US employers that keep filing layoff notices

US employers whose record of layoff notices was most often followed by another one: of earlier employers with the same record, at least 40 in 100 filed again within a year. Each row says how many. A count of the past, never a forecast. Today's list: https://ailayoffs.org/data/likely-to-lay-off-again

```bash
curl "https://ailayoffs.org/api/v1/likely-to-lay-off-again?state=CA" -H "Authorization: Bearer YOUR_KEY"
```

## A county's employers, and their layoffs in other states

```bash
curl "https://ailayoffs.org/api/v1/layoffs-elsewhere?county=26125" \
  -H "Authorization: Bearer $AILAYOFFS_KEY"
```

Takes a county (its five-digit FIPS code, up to 18 at once) or a state. Returns the employers with a workplace there that filed a layoff notice somewhere else in the last 180 days, with the sites and staff they reported in the county you asked about, and the notice. For business retention teams, workforce boards and local newsrooms. A cut in one state says nothing certain about another site. Every county as a page, with a list by email: https://ailayoffs.org/data/local-employers

<!-- SEC filings: written by integrations/huggingface/sec-layoffs.mjs -->
## Layoffs companies report to the SEC

US-listed companies filed **2,274 layoff and closing reports** with the SEC (Form 8-K, Item 2.05) from January 2019 to December 26, 2026. Of the 2,043 first reports old enough to judge, **76 in 100** have no layoff notice (WARN) of the same company on any US state's list near that day.

- [Every filing since 2019](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/sec-8k-layoff-filings-since-2019.csv) and [2024 with people, share of staff, cost and reason](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/sec-8k-layoffs-with-figures-2024.csv), as CSV
- [The 48 companies that went bankrupt within a year of their report](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/sec-8k-layoffs-then-bankrupt.csv)
- What the columns mean and what the filings do not show: [dataset card](https://huggingface.co/datasets/ailayoffs/sec-8k-layoffs-item-2-05)
- The other years with their figures, and new filings each day: [ailayoffs.org/data/sec-layoff-filings](https://ailayoffs.org/data/sec-layoff-filings?utm_source=github&utm_medium=dataset&utm_campaign=sec-8k-layoffs)
<!-- end of the SEC filings -->

<!-- weekly series: written by integrations/huggingface/weekly.mjs -->
## Weekly time series since 2016

Employers in 21 US states have given notice of layoffs that reach **26,572 workers in the next eight weeks**, 14% fewer than the 30,762 on file on the same day a year ago (as of December 28, 2026).

- [Total by week](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-weekly-layoff-notices-total.csv) and [every state by week](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-weekly-layoff-notices-by-state.csv): notices filed, workers in them, workers whose layoff starts, and workers scheduled for the next eight weeks
- In Google Sheets: `=IMPORTDATA("https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-weekly-layoff-notices-total.csv")`
- What the columns mean and how late the newest weeks are: [dataset card](https://huggingface.co/datasets/ailayoffs/us-weekly-layoff-notices)
<!-- end of the weekly series -->

<!-- occupation-exposure -->

## US WARN notices by occupation and observed AI exposure, Q1 2027

As of 2026-12-29, 37 employer letters from 9 US states list 4,390 positions in layoffs scheduled to start in January through March 2027. Of those, 3,627 have an exact match to an observed AI exposure score across 178 occupations. 763 lack a score. The letters cite AI or automation as a cause in 0 of 37 cases.

[Q1 CSV](data/warn_occupations_2027_q1.csv) · [2027 CSV](data/warn_occupations_2027.csv) · [2026 CSV](data/warn_occupations_2026.csv) · [Fields, coverage and credit](data/warn-occupations.md) · [Citable archive](https://doi.org/10.5281/zenodo.25734985)

[Run the analysis in Colab](https://colab.research.google.com/github/founden-bot/us-warn-layoffs-api/blob/main/data/warn-occupations.ipynb) or [read the notebook](data/warn-occupations.ipynb). The score describes tasks. A blank is missing and a zero is a measured value.

For title and ticker files, [join once per title locally](data/join_warn_titles.py). Try [sample rows](https://ailayoffs.org/api/downloads/job-titles-sample.csv?utm_source=github&utm_medium=dataset&utm_campaign=warn-soc27) or [request a 30-day key](https://ailayoffs.org/data/key?utm_source=github&utm_medium=dataset&utm_campaign=warn-soc27) for the latest 180 days of notices. [Investment use](https://ailayoffs.org/data/investors?utm_source=github&utm_medium=dataset&utm_campaign=warn-soc27#trial) has separate terms.
<!-- /occupation-exposure -->

## Layoffs already scheduled for January 2027

The [December 26 comparison file](data/january_2027_employers.csv) lists 178 notices for January, with 17,183 stated jobs. It added 19 notices since December 19 and merged one duplicate. Some added notices had been filed earlier. Use the [current January calendar](https://ailayoffs.org/layoffs/january-2027?utm_source=github&utm_medium=readme) for later changes.

## AI Layoffs Register

[Download the December 28 register](data/ai-layoffs-register.csv) or [get the current CSV](https://ailayoffs.org/api/register.csv). The snapshot contains 424 cut records and 41 workforce statements. Select `Kind = cut`, then use `What the employer said` to distinguish the 26 cuts explicitly linked to AI and the 267 citing AI among several reasons. Check `Execution` before describing a cut as completed.

[Field definitions](https://ailayoffs.org/data/dictionary?utm_source=github&utm_medium=readme) · [Register methodology](https://ailayoffs.org/methodology?utm_source=github&utm_medium=readme)

## Which source fits your need

There are about a dozen places to get US WARN notices, and several are free. We make one of them, so where another is the better choice, this says so. Prices were read on each source's own pages on December 23, 2026, Dooza's on December 29. All ten side by side: https://ailayoffs.org/data/compare

| You need | Use |
| --- | --- |
| The raw notices of the last 12 months as one file, free | [AI Layoffs](https://huggingface.co/datasets/ailayoffs/us-warn-notices-all-states), renewed weekly |
| The raw notices of every year, free, by API or as one file | WARN Index (API and weekly full file) or Kadoa's tracker (CSV) |
| New notices by API, matched to company websites or a CRM | [AI Layoffs](https://ailayoffs.org/data/warn-notices-api): free for 30 days, then $29 a month |
| An email when a customer, supplier or tenant on your own list files | [AI Layoffs](https://ailayoffs.org/customer-watch) for lists with subsidiaries and brands: free for 30 days, then $49 a month. CanaryWhistle, $5 a month, for many small companies with one name each |
| Notices around a zip code, by API | API Ninjas, from $59 a month |
| A free email when anyone files in your state | [AI Layoffs](https://ailayoffs.org/warn-notices), once a week, or Layoff Watch US in 20 states |
| Every layoff still ahead, as a list for recruiting or sales | [AI Layoffs](https://ailayoffs.org/layoff-lists/us): free by email for 30 days, then $99 a month |
| Which jobs are being cut | [AI Layoffs](https://ailayoffs.org/layoffs-by-job-title) at $99 a month, or Layoff IQ at $199.99. Both read the employers' own letters |
| Whom to call at the employer | [AI Layoffs](https://ailayoffs.org/data/outplacement-and-recruiting) opens the letter that names them, at $99 a month. Layoff IQ types the name out, at $199.99 |
| Factories, warehouses, stores or offices that are closing | [AI Layoffs](https://ailayoffs.org/data/site-closures) at $99 a month after 30 free days. Plant Closing Report, at $500, names a person for each plant |
| The whole history since 1988, each notice once | [AI Layoffs](https://ailayoffs.org/warn-notices/by-year), $149 once |
| Layoffs with less than 60 days' notice, for employment lawyers | [AI Layoffs](https://ailayoffs.org/data/employment-lawyers): every state it reads, every day, with the days given and the employer's letter where there is one; free for 30 days, then $99 a month. Dooza, $299 a month, sends California's as a weekly sheet |
| Layoffs with the employer's 401(k), for rollover prospecting | [AI Layoffs](https://ailayoffs.org/data/wealth-advisors): free for 30 days, then $99 a month |
| Companies cutting jobs, by website, as a sales trigger for Clay or a CRM | [AI Layoffs](https://ailayoffs.org/data/revops): free for 30 days, then $99 a month |
| Notices beside visa petitions and bankruptcies | LaborCurrent, from $49 a month |

## Plans and prices

Activate an instant Bearer API key and Stripe business invoice at https://ailayoffs.org/pricing#pro-plans:

| Plan | Price | Included Access |
| --- | --- | --- |
| **One-Time 2025+ US WARN CSV** | **$49** once | Every filing since January 2025 (9,000+) across 44 states + DC (30-day download link) |
| **One-Time Full History US WARN CSV** | **$149** once | Every filing on record since 1988 (74,000+), one row per notice; coverage starts in a different year per state (30-day download link, also included in the Data Pass). [Free counts by year and state](https://ailayoffs.org/warn-notices/by-year) |
| **Daily Pro Layoff Alerts** | **$29/mo** (14-day free trial) | Filtered daily email alerts by state, employer, or closure + automation triggers |
| **Customer Watch** | **$49/mo** ($490/yr, 30-day free trial, no card) | An email the morning after a company on [your own list of up to 1,000](https://ailayoffs.org/customer-watch?utm_source=github&utm_medium=readme) files, also under a subsidiary's name. Checking the list once is free |
| **CSV & API Data Pass** | **$99/mo** ($990/yr) | Full 2025+ all-employer filterable CSV (`/api/licensed/warn-notices.csv`), 2019+ stock-ticker WARN CSV (`/api/licensed/warn-notices-by-ticker.csv`), 1,000-row / 365-day REST API, and daily Pro alerts |
| **5-Seat Team CSV & API Data Pass** | **$249/mo** ($2,490/yr) | Full Data Pass + self-serve Team Seat Manager for up to 5 teammates on one Stripe invoice |
| **Academic Research Licence** | **$990/yr** | University replication package, ticker-keyed history, and 12-month research licence |

### The Data Pass files by command

```bash
export AILAYOFFS_API_KEY="your_data_pass_key"

# 1. All California & New York filings affecting 50+ workers
curl -H "Authorization: Bearer $AILAYOFFS_API_KEY"   "https://ailayoffs.org/api/licensed/warn-notices.csv?state=CA,NY&min_jobs=50"   -o warn-ca-ny.csv

# 2. Upcoming closure notices, which can include temporary closures
curl -H "Authorization: Bearer $AILAYOFFS_API_KEY"   "https://ailayoffs.org/api/licensed/warn-notices.csv?closure=true&upcoming=true"   -o warn-upcoming-closures.csv

# 3. Full 2019+ stock-ticker-keyed WARN file for quantitative event studies
curl -H "Authorization: Bearer $AILAYOFFS_API_KEY"   "https://ailayoffs.org/api/licensed/warn-notices-by-ticker.csv"   -o warn-by-ticker-2019-2026.csv
```

## Pay per call for AI agents (no API key or signup)

Autonomous AI agents can query full WARN history since 2019 or filtered US WARN feeds per request via HTTP `402 Payment Required`, paying with **Stripe Machine Payments (MPP USDC.e on Tempo)** or **x402 (USDC on Base)**:

- **OpenAPI 3.1 discovery:** `https://ailayoffs.org/openapi.json`
- **x402 manifest:** `https://ailayoffs.org/.well-known/x402`
- **`GET https://ailayoffs.org/api/pay/company?ticker=AMZN` ($0.05/call):** complete company WARN history since 2019, global job cuts graded for AI attribution, employer AI statements, tickers, and domains.
- **`GET https://ailayoffs.org/api/pay/warn-notices?state=CA,NY&upcoming=true` ($0.15/call):** up to 250 enriched US WARN notices (up to 365 days), filterable by state, metro, NAICS industry, domain, closure, or upcoming effective date.
- **Runnable Node.js (MPP) and Python (x402) examples:** [`examples/agent-pay/`](./examples/agent-pay/)

## More

- **For newsrooms and HR teams:** [how to reprint, state feeds and a tracker to embed](./NEWSROOMS_HR_GUIDE.md)
- **For sales teams:** the layoffs by company website for [Clay, HubSpot and Salesforce](https://ailayoffs.org/data/revops), a [playbook](examples/clay-revops-signal-playbook.md) and workflows for n8n ([one](examples/n8n-revops-layoff-signals.json), [two](examples/n8n-revops-warn-workflow.json))
- **For recruiters:** [upcoming layoffs by kind of job and city](https://ailayoffs.org/data/recruiters)
- **For stock research:** [layoffs around earnings dates](https://ailayoffs.org/data/earnings-watch), a [sample](dataset/earnings-watch-sp500-q4-jan-sample.csv) and a [first script](examples/earnings_watch_quickstart.py)
- **Free snapshot of the next 90 days (457 notices, 43,215 stated jobs, as of December 30, 2026, CSV):** [Kaggle](https://www.kaggle.com/datasets/ailayoffs/upcoming-us-layoffs-2027-warn-notices) | [Hugging Face](https://huggingface.co/datasets/ailayoffs/upcoming-us-layoffs-2027-warn-notices)
- **State by state in your feed reader:** `https://ailayoffs.org/warn-notices/<state>/feed.xml`, or [all of them at once](https://ailayoffs.org/warn-notices/feeds.opml)
- **2027 so far by state and month:** [CSV](data/us_warn_2027_by_state_and_month.csv), [by industry](data/sector-summary-2026-2027.json), [a sample with both](data/warn-ai-layoffs-2026-2027-sector-sample.csv) and [the first quarter in short](Q1_2027_WARN_BRIEF.md)
- **For people who lost their job:** [what notice and severance you can count on in your state](https://ailayoffs.org/severance-check), free
- **Packages:** [`warn-notices-api`](https://www.npmjs.com/package/warn-notices-api), [`@ailayoffs/warn-cli`](https://www.npmjs.com/package/@ailayoffs/warn-cli), [`@ailayoffs/ai-tools`](https://www.npmjs.com/package/@ailayoffs/ai-tools), [`@ailayoffs/mcp-server`](https://www.npmjs.com/package/@ailayoffs/mcp-server), [`n8n-nodes-ailayoffs`](https://www.npmjs.com/package/n8n-nodes-ailayoffs), [Activepieces](https://www.npmjs.com/package/@ailayoffs/piece-ai-layoffs)
- **For developers:** [OpenAPI file](https://ailayoffs.org/api/v1/openapi.json), [examples in Python, R, Excel and Slack](./examples/), [`AGENTS.md`](./AGENTS.md)
- **Archives with a DOI:** [the AI Layoffs Register](https://doi.org/10.5281/zenodo.22759361), [January 2027 notices](https://doi.org/10.5281/zenodo.25677671), [totals by state, month and industry](https://doi.org/10.5281/zenodo.25677672)
- **Follow:** [Bluesky](https://bsky.app/profile/ailayoffs.org), one post per notice, and the [weekly newsletter](https://ailayoffs.substack.com)

## License

For the open register endpoints (`/api/index`, `/api/register.csv`), [credit the AI Layoffs Index and each underlying source](https://ailayoffs.org/license). Include the as-of date and methodology version when citing the index. Code examples in this repository are MIT licensed.
