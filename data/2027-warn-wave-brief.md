# US WARN Notices & 2027 Restructuring Wave Brief (as of 2027-01-02)

Primary-source count of dated US WARN Act filings across **47 states and Washington DC**, refreshed live daily at [ailayoffs.org/api/briefs/2027-warn-wave](https://ailayoffs.org/api/briefs/2027-warn-wave?utm_source=github&utm_medium=dataset&utm_campaign=jan2027-brief).

| 2027 effective window | WARN notices | Employers | States | Workers stated | Site closures | Public ticker matches |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| January 1 to 15, 2027 | 119 | 89 | 25 | 10,905 | 38 | 42 |
| Full January 2027 | 191 | 153 | 31 | 18,877 | 75 | 72 |
| Full Q1 2027 (Jan to Mar) | 328 | 260 | 33 | 32,422 | 137 | 145 |
| Full Year 2027 scheduled | 343 | 272 | 33 | 34,006 | 145 | 156 |

## Files refreshed in this repository (2027-01-02)

- [`data/us_warn_2027_by_state_and_month.csv`](us_warn_2027_by_state_and_month.csv): Non-overlapping 2027 WARN counts by state and month (as of 2027-01-02)
- [`data/january_2027_top_employers_2027-01-02.csv`](january_2027_top_employers_2027-01-02.csv): Largest January 2027 US WARN filings with stock tickers, NAICS sector, site closure flag, and primary state filing URL
- Live API (Markdown, JSON, or CSV): `https://ailayoffs.org/api/briefs/2027-warn-wave` (`?format=json` or `?format=csv`)
- Fixed archival snapshots (immutable DOIs): January employer list [10.5281/zenodo.25677671](https://doi.org/10.5281/zenodo.25677671); December 27 sector and state summary [10.5281/zenodo.25677672](https://doi.org/10.5281/zenodo.25677672); Q1 occupation and AI exposure [10.5281/zenodo.25734985](https://doi.org/10.5281/zenodo.25734985)

## Largest January 2027 US WARN filings (2027-01-02)

| Employer as filed | Ticker | State | Workers stated | Effective date | Site closure |
| --- | --- | --- | ---: | --- | --- |
| Boeing | NYSE:BA | WA | 835 | 2027-01-22 | No |
| Ojai Valley Inn | Private/Unmatched | CA | 751 | 2027-01-04 | Yes |
| BEST Crowd Management Inc. | Private/Unmatched | AL | 716 | 2027-01-02 | No |
| Pacifica Hospital of the Valley dba Pacifica Hospital | Private/Unmatched | CA | 714 | 2027-01-07 | Yes |
| UNM Medical Group | Private/Unmatched | NM | 678 | 2027-01-01 | No |
| Children's Place Distribution | OTC:PLCEQ | AL | 593 | 2027-01-05 | Yes |
| Wellpath Corporate Office | Private/Unmatched | KY | 548 | 2027-01-13 | No |
| Qualcomm Incorporated | Nasdaq:QCOM | CA | 442 | 2027-01-12 | No |
| Conagra Brands, Inc. | NYSE:CAG | MO | 442 | 2027-01-15 | Yes |
| WHC Payroll Company, dba The Westin Seattle | Private/Unmatched | WA | 423 | 2027-01-26 | No |
| Owens & Minor (Avid Medical LLC) | Private/Unmatched | VA | 419 | 2027-01-29 | Yes |
| Dole Packaged Foods LLC | TSE:8001 | CA | 404 | 2027-01-20 | Yes |
| Catholic Charities of the Archdiocese of Galveston-Houston (Houston) | Private/Unmatched | TX | 380 | 2027-01-12 | No |
| Keystone RV Company | NYSE:THO | OR | 353 | 2027-01-31 | Yes |
| General Motors, LLC - Lansing Region | Nasdaq:GM | MI | 350 | 2027-01-14 | No |

## Direct B2B Buyer Access (Self-Serve Stripe, Instant Delivery)

| Buyer role | Free live workbench & sample | Full daily export / alerts (self-serve Stripe) |
| --- | --- | --- |
| **Executive Recruiters & Outplacement** | [January 2027 WARN Workbench](https://ailayoffs.org/data/january-warn-feed?utm_source=github&utm_medium=brief&utm_campaign=jan2027-brief) · [Recruiting Feed](https://ailayoffs.org/data/recruiters?utm_source=github&utm_medium=brief&utm_campaign=jan2027-brief) (incl. 121 parsed CA job-title letters) | [CSV & API Data Pass ($99/mo or $249/mo 5-seat Team)](https://ailayoffs.org/pricing?from=gh-jan27-brief#pro-plans) |
| **Labor & Business Journalists** | [Newsroom Republication & RSS/OPML](https://ailayoffs.org/layoff-news/how-we-report?utm_source=github&utm_medium=brief&utm_campaign=jan2027-brief) · [Zero-Cookie Embeds](https://ailayoffs.org/data/feeds-and-embeds?utm_source=github&utm_medium=brief&utm_campaign=jan2027-brief) | [$49 One-Time Full 2025+ WARN CSV](https://ailayoffs.org/warn-notices/download?from=gh-jan27-brief) · [$29/mo Pro Alerts](https://ailayoffs.org/layoff-alerts?from=gh-jan27-brief#start) |
| **Workforce & HR/Comp Analysts** | [10-Sector Explorer](https://ailayoffs.org/data/sector-explorer?utm_source=github&utm_medium=brief&utm_campaign=jan2027-brief) · [SOC 2018 AI Exposure CSV](https://ailayoffs.org/data/warn-occupations?utm_source=github&utm_medium=brief&utm_campaign=jan2027-brief) | [CSV & API Data Pass ($99/mo)](https://ailayoffs.org/pricing?from=gh-jan27-brief#pro-plans) · [Academic Licence ($990/yr)](https://ailayoffs.org/data/research-licence?from=gh-jan27-brief) |
| **Equity, Credit & Vendor-Risk Researchers** | [Earnings & S&P 500 Watch](https://ailayoffs.org/data/earnings-watch?utm_source=github&utm_medium=brief&utm_campaign=jan2027-brief) · [Portfolio Watch](https://ailayoffs.org/data/portfolio-watch?utm_source=github&utm_medium=brief&utm_campaign=jan2027-brief) | [Data Pass ($99/mo, 2019+ Ticker CSV)](https://ailayoffs.org/pricing?from=gh-jan27-brief#pro-plans) · [Company Watch ($49/mo, 30d free)](https://ailayoffs.org/customer-watch?from=gh-jan27-brief) |

### Methodology

Each US WARN notice counts once by its state-listed effective date. Amendments replace earlier versions. Workers are summed only where stated. Closures include temporary closures where reported by the state. An employer can appear in several states or months. WARN notices do not establish final job losses or an AI cause; AI-attributed corporate announcements are tracked separately in the AI Layoffs Register (`https://ailayoffs.org/api/register.csv`).
