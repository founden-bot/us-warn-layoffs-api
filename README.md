# WARN notices API: US layoff notices, and the AI Layoffs Register

**January 2027 US WARN notices** · [178 US WARN notices](data/january_2027_employers.csv) with 17,183 stated jobs across 29 states as of December 26. [See the weekly changes](data/january_2027_by_state.csv) or [reproduce them](scripts/compare_january.py).

**First quarter of 2027** · [307 notices, 29,925 stated jobs and 141 notices matched to tickers](Q1_2027_WARN_BRIEF.md) as of December 27. [Download a current Q1 CSV sample](scripts/pull_q1_2027_warn_csv.py) or [get the daily CSV & API Data Pass for $99 per month](https://ailayoffs.org/pricing?from=gh-jan27-revisions&utm_source=github&utm_medium=dataset&utm_campaign=jan27-revisions#pro-plans).

For affected workers · [60-day WARN & Severance Checker](https://ailayoffs.org/severance-check) · [Paid Remote AI Training Work](https://ailayoffs.org/laid-off/ai-training-work)


[![AI Layoffs MCP connector](https://glama.ai/mcp/connectors/org.ailayoffs/ai-layoffs/badges/score.svg)](https://glama.ai/mcp/connectors/org.ailayoffs/ai-layoffs)

Daily normalized **US WARN Act layoff and facility closure filings** across **47 states and Washington DC** (more than 9,000 notices covering 766,000 workers at 4,900+ listed and private employers since January 2025, each counted once however often its state lists it), **7,000+ stock-ticker-keyed US WARN filings since 2019**, and the [AI Layoffs Register](https://ailayoffs.org/api/register.csv), with a source for each record.

## Python, R & Stata SDK (`pip install ailayoffs`)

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

<!-- SEC filings: written by integrations/huggingface/sec-layoffs.mjs -->
<!-- occupation-exposure -->
<!-- all states in one file: written by integrations/huggingface/all-states.mjs -->
## All states in one free spreadsheet

**4,140 US layoff notices (WARN notices) from 44 states and Washington DC in one CSV file**, covering 365,819 workers where the state gives a number: every notice dated from December 29, 2025 to December 29, 2026. 468 of these layoffs have not started yet, and 1,353 close the whole site. Free, no sign-up, renewed every week.

- **Download the CSV:** https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-warn-notices-last-12-months.csv
- **One state only,** in Google Sheets: `=IMPORTDATA("https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-warn-notices-by-state/texas.csv")`, or [any other state's file](https://github.com/founden-bot/us-warn-layoffs-api/tree/main/data/us-warn-notices-by-state)
- **What the columns mean, and the count for every state:** [dataset card](https://huggingface.co/datasets/ailayoffs/us-warn-notices-all-states)

Each row has the employer, place, state, notice date, first day of the layoff, workers and whether the site closes. Not in it: Arkansas, Minnesota, Nevada, New Hampshire, West Virginia and Wyoming. Free for your own work, research and reporting with the credit "AI Layoffs (ailayoffs.org)"; in a product you sell it is a licence.
<!-- end of the all-states file -->

## US WARN notices by occupation and observed AI exposure, Q1 2027

As of 2026-12-29, 37 employer letters from 9 US states list 4,390 positions in layoffs scheduled to start in January through March 2027. Of those, 3,627 have an exact match to an observed AI exposure score across 178 occupations. 763 lack a score. The letters cite AI or automation as a cause in 0 of 37 cases.

[Q1 CSV](data/warn_occupations_2027_q1.csv) · [2027 CSV](data/warn_occupations_2027.csv) · [2026 CSV](data/warn_occupations_2026.csv) · [Fields, coverage and credit](data/warn-occupations.md) · [Citable archive](https://doi.org/10.5281/zenodo.25734985)

[Run the analysis in Colab](https://colab.research.google.com/github/founden-bot/us-warn-layoffs-api/blob/main/data/warn-occupations.ipynb) or [read the notebook](data/warn-occupations.ipynb). The score describes tasks. A blank is missing and a zero is a measured value.

For title and ticker files, [join once per title locally](data/join_warn_titles.py). Try [sample rows](https://ailayoffs.org/api/downloads/job-titles-sample.csv?utm_source=github&utm_medium=dataset&utm_campaign=warn-soc27) or [request a 30-day key](https://ailayoffs.org/data/key?utm_source=github&utm_medium=dataset&utm_campaign=warn-soc27) for the latest 180 days of notices. [Investment use](https://ailayoffs.org/data/investors?utm_source=github&utm_medium=dataset&utm_campaign=warn-soc27#trial) has separate terms.
<!-- /occupation-exposure -->

## Layoffs companies report to the SEC

US-listed companies filed **2,274 layoff and closing reports** with the SEC (Form 8-K, Item 2.05) from January 2019 to December 26, 2026. Of the 2,043 first reports old enough to judge, **76 in 100** have no layoff notice (WARN) of the same company on any US state's list near that day.

- [Every filing since 2019](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/sec-8k-layoff-filings-since-2019.csv) and [2024 with people, share of staff, cost and reason](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/sec-8k-layoffs-with-figures-2024.csv), as CSV
- [The 48 companies that went bankrupt within a year of their report](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/sec-8k-layoffs-then-bankrupt.csv)
- What the columns mean and what the filings do not show: [dataset card](https://huggingface.co/datasets/ailayoffs/sec-8k-layoffs-item-2-05)
- The other years with their figures, and new filings each day: [ailayoffs.org/data/sec-layoff-filings](https://ailayoffs.org/data/sec-layoff-filings?utm_source=github&utm_medium=dataset&utm_campaign=sec-8k-layoffs)
<!-- end of the SEC filings -->

## Check the companies in your own spreadsheet

Select the names, websites or tickers in a sheet and press Check: a new sheet shows which of them filed a US layoff notice, for how many people, and when the next layoff starts. The check is free and needs no account.

- **Excel** (web, Windows, Mac): [how to add it](https://ailayoffs.org/data/excel)
- **Google Sheets**: [one script to paste](https://ailayoffs.org/data/google-sheets)
- **Superhuman Docs** (formerly Coda): the code of our add-on is in [`superhuman-docs/`](./superhuman-docs/)

## US layoffs with each employer's 401(k), for financial advisors

Which employers are laying people off, and what stands in their 401(k): the notices of the last 90 days and ahead, with the average account, the record keeper and the company stock from the employer's own yearly report to the US Labor Department (Form 5500). The largest ones by state are free on [the page](https://ailayoffs.org/data/wealth-advisors) and by the MCP tool `query_layoffs_with_401k`. The whole list needs a key, free for 30 days:

```bash
curl "https://ailayoffs.org/api/v1/layoffs-401k?state=TX&min_average=100000" -H "Authorization: Bearer YOUR_KEY"
```

The estimate of what the people leaving hold is ours (people, times the share of staff with an account, times the average account), and every answer says so. No person who lost a job is named.

## Newsrooms, HR, Recruiting & Analyst Quick Links (January 2027 Wave)

- **Newsrooms, HR & Recruiting Guide:** [`NEWSROOMS_HR_GUIDE.md`](./NEWSROOMS_HR_GUIDE.md) (free republication policy, state RSS/Atom feeds, all-states OPML bundle at `https://ailayoffs.org/warn-notices/feeds.opml`, zero-script embed at `https://ailayoffs.org/embed/warn-2027`, and live wave brief at `https://ailayoffs.org/api/briefs/2027-warn-wave`).
- **Stdlib Python Starter (RSS + Sector Explorer + Keyed API):** [`examples/jan2027_warn_rss_and_api.py`](./examples/jan2027_warn_rss_and_api.py)
- **Instant Free 30-Day API & Keyed MCP Key (no card):** `POST https://ailayoffs.org/api/v1/keys` or https://ailayoffs.org/data/key
- **Self-Serve Production Data Pass ($99/mo Individual · $249/mo 5-Seat Team on Stripe):** https://ailayoffs.org/pricing#pro-plans

## Keyed Tiered MCP Server (v1.6.0) & `@ailayoffs/mcp-server`

Interactive AI assistant sessions work free without a key (up to 40 tool calls/hour, up to 50 WARN rows or 20 B2B feed rows per call). For automated agents, recruiting pipelines, or batch watchlists, pass your API key via `Authorization: Bearer YOUR_KEY` (or `AILAYOFFS_API_KEY` with the stdio npm bridge) to unlock unthrottled calls, up to 100 rows per tool call, 200-company watchlists, and employer WARN letter links & people-search queries on `query_recruiting_feed`:

```json
{
  "mcpServers": {
    "ai-layoffs": {
      "command": "npx",
      "args": ["-y", "@ailayoffs/mcp-server"],
      "env": {
        "AILAYOFFS_API_KEY": "optional-free-trial-or-data-pass-key"
      }
    }
  }
}
```

- **Python Streamable HTTP MCP starter:** [`examples/mcp_keyed_agent.py`](examples/mcp_keyed_agent.py)
- **Free 30-day evaluation key (1 command):** `curl -X POST https://ailayoffs.org/api/v1/keys -H "Content-Type: application/json" -d '{"email":"you@company.com"}'`
- **Self-serve CSV & API Data Pass ($99/mo individual, $249/mo 5-seat Team):** https://ailayoffs.org/pricing?from=github-mcp#pro-plans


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

## B2B Sales, RevOps & Outbound Signal Feed (Clay, HubSpot, Salesforce, n8n)

Domain-keyed US WARN notices and verified AI-replacement corporate restructurings formatted for Clay HTTP API columns, CRM account scoring, and webhook triggers:

```bash
# Domain-matched restructuring & AI-replacement signals (JSON or ?format=csv)
curl "https://ailayoffs.org/api/v1/revops-feed?window=recent-30d&has_domain=true&min_jobs=50" \
  -H "Authorization: Bearer $AILAYOFFS_KEY"

# Enrich any Clay table row by Company Domain
curl "https://ailayoffs.org/api/v1/company?domain=salesforce.com" \
  -H "Authorization: Bearer $AILAYOFFS_KEY"
```

- **Interactive explorer, target-account matcher & free 25-row Clay CSV sample:** https://ailayoffs.org/data/revops
- **Clay, HubSpot & Salesforce GTM playbook:** [examples/clay-revops-signal-playbook.md](examples/clay-revops-signal-playbook.md)
- **Ready-to-import n8n workflow (RevOps feed to Clay Webhook):** [examples/n8n-revops-layoff-signals.json](examples/n8n-revops-layoff-signals.json)
- **Self-serve Stripe Data Pass:** $99/mo Individual or $249/mo 5-Seat Team (or free 30-day API key, no card).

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

## A key by one command

```bash
curl -X POST https://ailayoffs.org/api/v1/keys \
  -H "Content-Type: application/json" \
  -d '{"email":"you@yourcompany.com"}'
```

We email you a button. Press it and the key follows: free for 30 days, no card, nothing renews by itself. The same on a page: https://ailayoffs.org/data/key

## A county's employers, and their layoffs in other states

```bash
curl "https://ailayoffs.org/api/v1/layoffs-elsewhere?county=26125" \
  -H "Authorization: Bearer $AILAYOFFS_KEY"
```

Takes a county (its five-digit FIPS code, up to 18 at once) or a state. Returns the employers with a workplace there that filed a layoff notice somewhere else in the last 180 days, with the sites and staff they reported in the county you asked about, and the notice. For business retention teams, workforce boards and local newsrooms. A cut in one state says nothing certain about another site. Every county as a page, with a list by email: https://ailayoffs.org/data/local-employers

<!-- weekly series: written by integrations/huggingface/weekly.mjs -->
## Weekly time series since 2016

Employers in 21 US states have given notice of layoffs that reach **26,572 workers in the next eight weeks**, 14% fewer than the 30,762 on file on the same day a year ago (as of December 28, 2026).

- [Total by week](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-weekly-layoff-notices-total.csv) and [every state by week](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-weekly-layoff-notices-by-state.csv): notices filed, workers in them, workers whose layoff starts, and workers scheduled for the next eight weeks
- In Google Sheets: `=IMPORTDATA("https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-weekly-layoff-notices-total.csv")`
- What the columns mean and how late the newest weeks are: [dataset card](https://huggingface.co/datasets/ailayoffs/us-weekly-layoff-notices)
<!-- end of the weekly series -->

## Which source fits your need

There are about a dozen places to get US WARN notices, and several are free. We make one of them, so where another is the better choice, this says so. Prices were read on each source's own pages on December 23, 2026. All ten side by side: https://ailayoffs.org/data/compare

| You need | Use |
| --- | --- |
| The raw notices, free, by API or as one file | WARN Index (API and weekly full file) or Kadoa's tracker (CSV) |
| New notices by API, matched to company websites or a CRM | [AI Layoffs](https://ailayoffs.org/data/warn-notices-api): free for 30 days, then $29 a month |
| Notices around a zip code, by API | API Ninjas, from $59 a month |
| A free email when anyone files in your state | [AI Layoffs](https://ailayoffs.org/warn-notices), once a week, or Layoff Watch US in 20 states |
| Every layoff still ahead, as a list for recruiting or sales | [AI Layoffs](https://ailayoffs.org/layoff-lists/us): free by email for 30 days, then $99 a month |
| Which jobs are being cut | [AI Layoffs](https://ailayoffs.org/layoffs-by-job-title) at $99 a month, or Layoff IQ at $199.99. Both read the employers' own letters |
| Whom to call at the employer | [AI Layoffs](https://ailayoffs.org/data/outplacement-and-recruiting) opens the letter that names them, at $99 a month. Layoff IQ types the name out, at $199.99 |
| Factories, warehouses, stores or offices that are closing | [AI Layoffs](https://ailayoffs.org/data/site-closures) at $99 a month after 30 free days. Plant Closing Report, at $500, names a person for each plant |
| The whole history since 1988, each notice once | [AI Layoffs](https://ailayoffs.org/warn-notices/by-year), $149 once |
| Notices beside visa petitions and bankruptcies | LaborCurrent, from $49 a month |

## Every upcoming US layoff in Google Sheets, with one formula

```
=IMPORTDATA("https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/upcoming-us-layoffs.csv")
```

**462 US WARN notices covering 42,978 stated jobs** have effective dates between December 28, 2026 and March 28, 2027.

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

## Ready-made lists of layoffs that have not started yet

Each page shows the largest ones and sends the whole list as a spreadsheet to a work email, free for 30 days, no card.

- **All US layoffs ahead:** https://ailayoffs.org/layoff-lists/us
- **By state,** for example https://ailayoffs.org/layoff-lists/california or https://ailayoffs.org/layoff-lists/new-york
- **By month:** https://ailayoffs.org/layoff-lists/january-2027
- **By industry:** https://ailayoffs.org/layoff-lists/healthcare, https://ailayoffs.org/layoff-lists/manufacturing-and-energy and eight more
- **Closing sites:** https://ailayoffs.org/layoff-lists/closing-factories, https://ailayoffs.org/layoff-lists/closing-warehouses, https://ailayoffs.org/layoff-lists/closing-stores-and-restaurants, https://ailayoffs.org/layoff-lists/closing-offices

## Links

- **Rolling US layoff schedule:** https://ailayoffs.org/upcoming-layoffs
- **Layoffs in January 2027 (every scheduled WARN notice, by day):** https://ailayoffs.org/layoffs/january-2027
- **Free snapshot of the next 90 days (462 notices, 42,978 stated jobs, as of December 28, 2026, CSV):** [Kaggle](https://www.kaggle.com/datasets/ailayoffs/upcoming-us-layoffs-2027-warn-notices) | [Hugging Face](https://huggingface.co/datasets/ailayoffs/upcoming-us-layoffs-2027-warn-notices)
- **2027 WARN Data & API Comparison:** https://ailayoffs.org/data/compare
- **January 2027 US WARN Layoff Wave Report:** https://ailayoffs.org/blog/january-2027-us-warn-layoff-wave-report
- **OpenAPI 3.1 Spec:** https://ailayoffs.org/api/v1/openapi.json
- **Streamable-HTTP MCP Server (Keyless):** https://ailayoffs.org/mcp
- **Live RSS 2.0 Feed (Slack / Teams / Feedly):** https://ailayoffs.org/warn-notices/feed.xml
- **Self-Serve Data Plans ($99/mo Individual, $249/mo 5-Seat Team):** https://ailayoffs.org/pricing#pro-plans
- **Affected Workers (Free 50-State Severance & WARN Rights Checker + $39 Audit):** https://ailayoffs.org/severance-check

## Live Recruiting & Outplacement Feed (Role Family, US Metro & Headcount)

Built for recruiting agencies, executive search firms, and outplacement providers preparing for the January corporate restructuring wave:

- **Interactive Explorer & Free 25-Row Sample CSV:** [ailayoffs.org/data/recruiters](https://ailayoffs.org/data/recruiters#structured-feed) and [ailayoffs.org/data/outplacement-and-recruiting](https://ailayoffs.org/data/outplacement-and-recruiting#structured-feed)
- **Public preview & filtered sample CSV (no key):** `GET https://ailayoffs.org/api/recruiting-feed?window=jan-2027&role_family=software-it&metro=sf-bay-area&min_jobs=50&format=csv`
- **Full keyed JSON & CSV API (up to 1,000 rows + signed employer HR letter links):** `GET https://ailayoffs.org/api/v1/recruiting-feed` (also supports `metro=` on `/api/v1/warn-notices` and `role_family=` / `min_jobs=` on `/api/v1/layoffs`)
- **Self-serve Stripe Checkout ($99/mo individual or $249/mo 5-seat Team):** [ailayoffs.org/data/recruiters#pro-plans](https://ailayoffs.org/data/recruiters#pro-plans)

## Layoffs already scheduled for January 2027

The [December 26 comparison file](data/january_2027_employers.csv) lists 178 notices for January, with 17,183 stated jobs. It added 19 notices since December 19 and merged one duplicate. Some added notices had been filed earlier. Use the [current January calendar](https://ailayoffs.org/layoffs/january-2027?utm_source=github&utm_medium=readme) for later changes.

## AI Layoffs Register

[Download the December 28 register](data/ai-layoffs-register.csv) or [get the current CSV](https://ailayoffs.org/api/register.csv). The snapshot contains 424 cut records and 41 workforce statements. Select `Kind = cut`, then use `What the employer said` to distinguish the 26 cuts explicitly linked to AI and the 267 citing AI among several reasons. Check `Execution` before describing a cut as completed.

[Field definitions](https://ailayoffs.org/data/dictionary?utm_source=github&utm_medium=readme) · [Register methodology](https://ailayoffs.org/methodology?utm_source=github&utm_medium=readme)

## Quickstart (Keyless, Zero Signup)

### Terminal / Node.js 18+ (`@ailayoffs/warn-cli`)

```bash
# Live 0-100 AI job-loss index (JSON)
npx @ailayoffs/warn-cli index

# Search US WARN notices by employer, state, or city (JSON)
npx @ailayoffs/warn-cli search "california"

# Download the source-cited AI Layoffs Register CSV (credit the index and the sources)
npx @ailayoffs/warn-cli register > ai-layoffs-register.csv
```

### curl

```bash
# Live AI Layoffs Index & register JSON
curl -s https://ailayoffs.org/api/index | jq .meta

# Search US WARN filings by employer or state
curl -s "https://ailayoffs.org/api/warn/search?q=california" | jq '.notices[:5]'

# Latest 40 US WARN filings as RSS 2.0 XML
curl -s https://ailayoffs.org/warn-notices/feed.xml | head -n 30
```

## Full US WARN CSV & REST API (Self-Serve Data Pass)

Activate an instant Bearer API key and Stripe business invoice at https://ailayoffs.org/pricing#pro-plans:

| Plan | Price | Included Access |
| --- | --- | --- |
| **One-Time 2025+ US WARN CSV** | **$49** once | Every filing since January 2025 (9,000+) across 44 states + DC (30-day download link) |
| **One-Time Full History US WARN CSV** | **$149** once | Every filing on record since 1988 (74,000+), one row per notice; coverage starts in a different year per state (30-day download link, also included in the Data Pass). [Free counts by year and state](https://ailayoffs.org/warn-notices/by-year) |
| **Daily Pro Layoff Alerts** | **$29/mo** (14-day free trial) | Filtered daily email alerts by state, employer, or closure + automation triggers |
| **CSV & API Data Pass** | **$99/mo** ($990/yr) | Full 2025+ all-employer filterable CSV (`/api/licensed/warn-notices.csv`), 2019+ stock-ticker WARN CSV (`/api/licensed/warn-notices-by-ticker.csv`), 1,000-row / 365-day REST API, and daily Pro alerts |
| **5-Seat Team CSV & API Data Pass** | **$249/mo** ($2,490/yr) | Full Data Pass + self-serve Team Seat Manager for up to 5 teammates on one Stripe invoice |
| **Academic Research Licence** | **$990/yr** | University replication package, ticker-keyed history, and 12-month research licence |

### Filterable CSV Export Examples (Data Pass)

```bash
export AILAYOFFS_API_KEY="your_data_pass_key"

# 1. All California & New York filings affecting 50+ workers
curl -H "Authorization: Bearer $AILAYOFFS_API_KEY"   "https://ailayoffs.org/api/licensed/warn-notices.csv?state=CA,NY&min_jobs=50"   -o warn-ca-ny.csv

# 2. Upcoming closure notices, which can include temporary closures
curl -H "Authorization: Bearer $AILAYOFFS_API_KEY"   "https://ailayoffs.org/api/licensed/warn-notices.csv?closure=true&upcoming=true"   -o warn-upcoming-closures.csv

# 3. Full 2019+ stock-ticker-keyed WARN file for quantitative event studies
curl -H "Authorization: Bearer $AILAYOFFS_API_KEY"   "https://ailayoffs.org/api/licensed/warn-notices-by-ticker.csv"   -o warn-by-ticker-2019-2026.csv
```

## Connect to AI Assistants (MCP Server, Keyless)

Registered in the Official MCP Registry as `org.ailayoffs/ai-layoffs` with 20 read-only tools, listed below.

### Gemini CLI

```bash
gemini extensions install https://github.com/founden-bot/us-warn-layoffs-api
```

### Claude Code

```bash
claude mcp add --transport http ai-layoffs https://ailayoffs.org/mcp
```

Or as a plugin:

```
/plugin marketplace add founden-bot/us-warn-layoffs-api
/plugin install ai-layoffs@ai-layoffs
```

### Claude Desktop / Cursor / Windsurf

```json
{
  "mcpServers": {
    "ai-layoffs": {
      "type": "http",
      "url": "https://ailayoffs.org/mcp"
    }
  }
}
```

## Ecosystem & Connectors

- **MCP Server (stdio via npx for Claude Desktop / Cursor / Cline):** [`@ailayoffs/mcp-server`](https://www.npmjs.com/package/@ailayoffs/mcp-server) (`npx -y @ailayoffs/mcp-server`)
- **OpenAI / Claude / LangChain / Vercel AI SDK Tool Kit:** [`@ailayoffs/ai-tools`](https://www.npmjs.com/package/@ailayoffs/ai-tools) (`npm i @ailayoffs/ai-tools`)
- **Node.js CLI & Client:** [`@ailayoffs/warn-cli`](https://www.npmjs.com/package/@ailayoffs/warn-cli)
- **n8n Community Node:** [`n8n-nodes-ailayoffs`](https://www.npmjs.com/package/n8n-nodes-ailayoffs)
- **Activepieces Piece:** [`@ailayoffs/piece-ai-layoffs`](https://www.npmjs.com/package/@ailayoffs/piece-ai-layoffs)
- **Hugging Face Datasets:** [`ailayoffs/us-warn-layoff-notices-sample`](https://huggingface.co/datasets/ailayoffs/us-warn-layoff-notices-sample), [`ailayoffs/warn-layoff-notices-by-stock-ticker-sample`](https://huggingface.co/datasets/ailayoffs/warn-layoff-notices-by-stock-ticker-sample), and [`ailayoffs/ai-layoffs-register`](https://huggingface.co/datasets/ailayoffs/ai-layoffs-register)
- **Excel, Google Sheets, Python, R & Slack Examples:** see [`examples/`](./examples/)
- **AI Agent Instructions & Skill:** see [`AGENTS.md`](./AGENTS.md) and [`SKILL.md`](./SKILL.md)

## License

For the open register endpoints (`/api/index`, `/api/register.csv`), [credit the AI Layoffs Index and each underlying source](https://ailayoffs.org/license). Include the as-of date and methodology version when citing the index. Code examples in this repository are MIT licensed.

## Live Interactive Explorer, Permanent DOIs & Official MCP Registry

- **Interactive Hugging Face Space (No Key, Instant Search & CSV Export):** https://huggingface.co/spaces/ailayoffs/us-warn-layoffs-tracker
- **Official MCP Registry (`org.ailayoffs/ai-layoffs` v1.2.0):** Remote Streamable HTTP (`https://ailayoffs.org/mcp`) + stdio npm package (`npx -y @ailayoffs/mcp-server`, v1.0.1 with 9 read-only tools including `get_upcoming_layoffs`)
- **December 27 corrected Zenodo editions (CC BY 4.0)** · [January notices and weekly changes](https://doi.org/10.5281/zenodo.25677671) and [state, month and sector totals](https://doi.org/10.5281/zenodo.25677672).
- **Hugging Face Dataset:** https://huggingface.co/datasets/ailayoffs/upcoming-us-layoffs-2027-warn-notices
- **Kaggle Dataset & January 2027 Notebook:** https://www.kaggle.com/datasets/ailayoffs/upcoming-us-layoffs-2027-warn-notices
- **January 2027 US WARN Wave Report & Provider Comparison:** https://ailayoffs.org/blog/january-2027-us-warn-layoff-wave-report and https://ailayoffs.org/data/compare
- **Displaced Workers (Free 50-State Severance & WARN Rights Checker + $39 Personalized Audit):** https://ailayoffs.org/severance-check

## Permanent Research Archives & Developer Channels

- **Zenodo CERN DOI (AI Layoffs Register v1.37, Dec 21, 2026):** https://doi.org/10.5281/zenodo.25504014 (concept DOI: https://doi.org/10.5281/zenodo.22759361)
- **December 27 corrected Zenodo editions (CC BY 4.0)** · [January notices and weekly changes](https://doi.org/10.5281/zenodo.25677671) and [state, month and sector totals](https://doi.org/10.5281/zenodo.25677672).
- **Interactive Hugging Face Space:** https://huggingface.co/spaces/ailayoffs/us-warn-layoffs-tracker
- **Live Bluesky Layoff Wire & 46 State Feeds:** https://bsky.app/profile/ailayoffs.org
- **Weekly US WARN & AI Layoffs Newsletter (Substack):** https://ailayoffs.substack.com

## New (Dec 25, 2026): Q4 2026 & January 2027 Earnings, S&P 500 & Vendor-Risk Watch

Filter restructuring reports by stock ticker or parent company. A closure flag alone does not establish how long a site will stay closed.

- **Interactive Watchlist Explorer (paste up to 200 tickers, domains, or company names):** https://ailayoffs.org/data/earnings-watch
- **Free 25-row Live CSV Sample:** `https://ailayoffs.org/api/earnings-watch?format=csv` (also in [`dataset/earnings-watch-sp500-q4-jan-sample.csv`](dataset/earnings-watch-sp500-q4-jan-sample.csv) and [`examples/earnings_watch_quickstart.py`](examples/earnings_watch_quickstart.py))
- **B2B RevOps & Recruiting Feeds:** https://ailayoffs.org/data/revops (`/api/v1/revops-feed`) and https://ailayoffs.org/data/recruiters (`/api/v1/recruiting-feed`)
- **Open-Data Mirrors:** [Hugging Face (`ailayoffs/earnings-vendor-risk-layoffs-2026-2027`)](https://huggingface.co/datasets/ailayoffs/earnings-vendor-risk-layoffs-2026-2027) | [Zenodo Permanent DOI (`10.5281/zenodo.25640936`)](https://doi.org/10.5281/zenodo.25640936)
- **Self-Serve Full Exports & Alerts (Stripe):** [CSV & API Data Pass ($99/mo Individual / $249/mo 5-seat Team)](https://ailayoffs.org/pricing#pro-plans) | [Company & Vendor Watch Alerts ($49/mo, 30d free)](https://ailayoffs.org/customer-watch)
### AI-Assistant Plain-Text Markdown (`Accept: text/markdown`) & 20 Keyless MCP Tools

AI assistants, research agents, and CLI scripts can fetch clean, table-formatted Markdown directly from any core tracker or dataset page by sending `Accept: text/markdown` (zero scraping required):

```bash
curl -H "Accept: text/markdown" https://ailayoffs.org/layoffs/2027
curl -H "Accept: text/markdown" https://ailayoffs.org/data/weekly-layoff-notices
curl -H "Accept: text/markdown" https://ailayoffs.org/data/earnings-watch
curl -H "Accept: text/markdown" https://ailayoffs.org/data/recruiters
curl -H "Accept: text/markdown" https://ailayoffs.org/data/revops
curl -H "Accept: text/markdown" https://ailayoffs.org/layoff-news
```

Our keyless Streamable HTTP MCP server (`https://ailayoffs.org/mcp` / `https://ailayoffs.org/api/mcp`) now exposes **16 read-only tools**, including:
- `query_earnings_watch`: S&P 500, public-ticker, and enterprise vendor-risk restructurings
- `query_layoffs_with_401k`: US layoffs with the employer's 401(k) beside each, by state, record keeper, average account or employer stock
- `query_likely_to_lay_off_again`: employers whose record of notices was most often followed by another within a year (a count, not a forecast)
- `query_sec_layoff_filings`: layoffs listed companies reported to the SEC since 2019, with people, share of staff, cost and reason
- `query_recruiting_feed`: upcoming US WARN notices and corporate cuts by role family, US metro, headcount, and HR contact
- `query_revops_feed`: domain-keyed outbound and AI-replacement signals for Clay, CRM, and webhooks
- `get_upcoming_layoffs`, `search_warn_notices`, `search_layoffs_by_job_title`, `check_company_list`, `match_hiring_map`, `get_ai_layoffs_index`, `search_ai_layoff_events`

Direct self-serve Stripe subscriptions (no account required, instant Bearer API key, CSV links, and Stripe tax invoice) are available directly on every dataset and tracker page: `/layoffs/2027`, `/ai-layoffs/2026`, `/data/earnings-watch`, `/data/recruiters`, `/data/revops`, `/data/weekly-layoff-notices`, `/data/layoffs-before-bankruptcy`, `/data/site-closures`, `/data/warn-notices-api`, `/layoff-lists`, `/layoff-news`, `/customer-watch`, and `/pricing#pro-plans`.

## 2026-2027 Sector Sample, State RSS/OPML Feeds & Zero-Script Embeds

Corrected December 27, 2026. The [state and month file](data/us_warn_2027_by_state_and_month.csv) includes only notices with 2027 effective dates. The [sector summary](data/sector-summary-2026-2027.json) covers a larger pool of 1,758 recent and future US notices. Use the current sample for corrected dates.

- **Interactive 2026-2027 Sector Explorer (CSV, JSON & curl preview):** https://ailayoffs.org/data/sector-explorer
- **State-by-State RSS 2.0 / Atom 1.0 & All-States OPML Hub:** https://ailayoffs.org/data/feeds-and-embeds
- **One-Click All-States OPML Bundle (Feedly, Inoreader, Slack):** https://ailayoffs.org/warn-notices/feeds.opml
- **Per-State WARN Feeds:** `https://ailayoffs.org/warn-notices/<state-slug>/feed.xml` (append `?format=atom` for Atom 1.0 or `?closures=1` for facility closures)
- **Zero-Script 2027 Embeddable Tracker Widget:** `<iframe src="https://ailayoffs.org/embed/warn-2027?window=jan-2027&amp;stream=warn" title="2027 US WARN & AI Layoffs Tracker" width="100%" height="440" loading="lazy"></iframe>`
- **Live AI-Assistant Markdown / JSON Wave Brief:** https://ailayoffs.org/api/briefs/2027-warn-wave
- **Open Sample Files in this Repo (CC BY 4.0):** [`data/warn-ai-layoffs-2026-2027-sector-sample.csv`](data/warn-ai-layoffs-2026-2027-sector-sample.csv), [`data/sector-summary-2026-2027.json`](data/sector-summary-2026-2027.json), [`data/2027-warn-wave-brief.md`](data/2027-warn-wave-brief.md)
- **Corrected versions** · Hugging Face [`ailayoffs/warn-ai-layoffs-sectors-2026-2027`](https://huggingface.co/datasets/ailayoffs/warn-ai-layoffs-sectors-2026-2027) | Kaggle [`ailayoffs/us-warn-ai-layoffs-sectors-2026-2027`](https://www.kaggle.com/datasets/ailayoffs/us-warn-ai-layoffs-sectors-2026-2027)
- **Full Daily CSV & REST API Data Pass ($99/mo self-serve, instant Bearer key):** https://ailayoffs.org/pricing?from=github-sector#pro-plans

## December 26, 2026 Distribution Mirrors & Automation

- **December 27 corrected Zenodo editions (CC BY 4.0)** · [January notices and weekly changes](https://doi.org/10.5281/zenodo.25677671) and [state, month and sector totals](https://doi.org/10.5281/zenodo.25677672).
- **Official MCP Registry & npm:** `org.ailayoffs/ai-layoffs@1.5.1` (`https://ailayoffs.org/mcp`) and `npx -y @ailayoffs/mcp-server` (`@ailayoffs/mcp-server@1.2.1`)
- **n8n RevOps Multi-Branch Workflow (Clay + HubSpot + Slack):** [`examples/n8n-revops-warn-workflow.json`](examples/n8n-revops-warn-workflow.json)
- **Kaggle January 2027 Analysis Notebook (v4):** [Which US companies are laying off in January 2027?](https://www.kaggle.com/code/ailayoffs/which-us-companies-are-laying-off-in-january-2027)
- **Free 30-Day Evaluation API & MCP Key:** https://ailayoffs.org/data/key?from=github
