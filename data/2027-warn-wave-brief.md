# 2026-2027 US WARN Act & AI-Layoffs Sector Dataset (Sample & January 2027 Wave Brief)

Published 2026-12-26 by **AI Layoffs** (https://ailayoffs.org). Open CC BY 4.0 sample for recruiters, outplacement firms, journalists, workforce researchers, and equity/credit analysts.

## Live Verified Counts

- **2026-2027 active WARN pool sampled:** 1,023 filings covering **85,945 stated workers** across 48 US states + DC (986 mapped to NAICS 2022, 96.4% coverage; full combined 2026-2027 Sector Explorer including AI-attributed and checked corporate cuts is live at https://ailayoffs.org/data/sector-explorer).
- **January 2027 scheduled wave:** 185 WARN filings covering **17,713 workers**.
- **Q1 2027 scheduled wave (Jan-Mar 2027):** 300 WARN filings covering **29,726 workers**.
- **Sample file included:** `warn_ai_layoffs_2026_2027_sector_sample.csv` (150 curated rows: top 60 January 2027 wave notices, top 40 Feb-Mar 2027 notices, and top 50 largest 2026 notices with NAICS sector mapping and corporate domains).

## Sector Breakdown (NAICS-Mapped WARN Pool)

| Sector | Records | Workers Stated | Site Closures | Jan 2027 | Largest Employer |
| --- | ---: | ---: | ---: | ---: | --- |
| Manufacturing, Aerospace & Auto | 277 | 23,772 | 124 | 35 | Tyson Foods |
| Healthcare, Pharma & Biotech | 199 | 11,216 | 42 | 22 | 24Hr HomeCare |
| Consulting, Legal & IT Services | 134 | 10,988 | 32 | 17 | Covenant Aviation Security, LLC |
| Retail, E-Commerce & Hospitality | 107 | 10,924 | 60 | 35 | Ojai Valley Inn |
| Media, Telecom & Gaming | 29 | 4,808 | 15 | 6 | AEG Management Oakland LLC |
| Software, Cloud & AI | 65 | 4,053 | 11 | 20 | Qualcomm Incorporated |
| Logistics, Warehousing & Travel | 46 | 4,021 | 23 | 15 | Ardor Delivery Services |
| Banking, Fintech & Insurance | 56 | 3,488 | 8 | 15 | Norvax, LLC/GoHealth, LLC |
| Education & Public Sector | 16 | 246 | 1 | 7 | iLEAD Lancaster |
| Other & Unclassified WARN | 94 | 12,429 | 14 | 13 | Gebbers Farms |

## Top 15 January 2027 Scheduled WARN Filings

| Employer | Sector | State | Workers | Effective Date | Closure |
| --- | --- | --- | ---: | --- | --- |
| Boeing | Manufacturing, Aerospace & Auto | WA | 835 | 2027-01-21 | No |
| Ojai Valley Inn | Retail, E-Commerce & Hospitality | CA | 751 | 2027-01-03 | Yes |
| BEST Crowd Management Inc. | Consulting, Legal & IT Services | AL | 716 | 2027-01-01 | Yes |
| The Children's Place | Retail, E-Commerce & Hospitality | AL | 593 | 2027-01-04 | Yes |
| Wellpath | Healthcare, Pharma & Biotech | KY | 548 | 2027-01-12 | No |
| Conagra Brands, Inc. | Manufacturing, Aerospace & Auto | MO | 442 | 2027-01-14 | Yes |
| Qualcomm Incorporated | Software, Cloud & AI | CA | 442 | 2027-01-11 | No |
| WHC Payroll Company, dba The Westin Seattle | Retail, E-Commerce & Hospitality | WA | 423 | 2027-01-25 | No |
| Owens & Minor (Avid Medical LLC) | Retail, E-Commerce & Hospitality | VA | 419 | 2027-01-28 | Yes |
| Dole Packaged Foods LLC | Manufacturing, Aerospace & Auto | CA | 404 | 2027-01-19 | Yes |
| Catholic Charities of the Archdiocese of Galveston-Houston (Houston) | Healthcare, Pharma & Biotech | TX | 380 | 2027-01-11 | No |
| Keystone RV Company | Manufacturing, Aerospace & Auto | OR | 353 | 2027-01-30 | Yes |
| General Motors, LLC - Lansing Region | Manufacturing, Aerospace & Auto | MI | 350 | 2027-01-13 | No |
| Straub Distributing Company | Retail, E-Commerce & Hospitality | CA | 329 | 2027-01-21 | No |
| CANUS Services LLC | Other & Unclassified WARN | CA | 326 | 2027-01-24 | No |

## Live Feeds, Zero-Script Embeds & AI-Assistant Access

- **Interactive 2026-2027 Sector Explorer (CSV, JSON & curl preview):** https://ailayoffs.org/data/sector-explorer
- **State-by-State RSS 2.0 / Atom 1.0 & All-States OPML Hub:** https://ailayoffs.org/data/feeds-and-embeds
- **One-Click All-States OPML Bundle (Feedly, Inoreader, Slack):** https://ailayoffs.org/warn-notices/feeds.opml
- **Per-State WARN Feed Example (California RSS / Atom):** https://ailayoffs.org/warn-notices/california/feed.xml (add `?format=atom` for Atom 1.0)
- **Zero-Script 2027 Embeddable Tracker Widget:** `<iframe src="https://ailayoffs.org/embed/warn-2027?window=jan-2027" title="2027 US WARN & AI Layoffs Tracker" width="100%" height="440" loading="lazy"></iframe>`
- **Live AI-Assistant Markdown / JSON Wave Brief:** https://ailayoffs.org/api/briefs/2027-warn-wave
- **Keyless Streamable-HTTP MCP Server (17 tools):** https://ailayoffs.org/mcp

## Full Daily CSV & REST API Access ($99/mo Self-Serve)

Need every US WARN filing across 44+ states + DC since 2025 (and back to 1988), 2019+ stock-ticker-matched WARN history, up to 1,000 rows per API call with `?since=YYYY-MM-DD`, and daily Pro email alerts?

- **CSV & API Data Pass ($99/mo Individual or $249/mo 5-seat Team):** instant Bearer API key and Stripe tax invoice, no sales call: https://ailayoffs.org/pricing?from=open-dataset#pro-plans

```bash
curl -s "https://ailayoffs.org/api/v1/sector-explorer?window=jan-2027&format=csv" \
  -H "Authorization: Bearer YOUR_DATA_PASS_KEY" -o jan-2027-warn-wave.csv
```
