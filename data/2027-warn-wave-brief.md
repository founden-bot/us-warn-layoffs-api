# US WARN notices by sector, state and 2027 effective date

As of **December 27, 2026**, US employers had reported **17,183 jobs in 178 notices** with January 2027 effective dates. The full first quarter includes January and totals **29,925 jobs in 307 notices**. We matched 141 of those notices to stock tickers.

| 2027 effective dates | Notices | Jobs stated | Unknown headcounts | Notices with a ticker |
| --- | ---: | ---: | ---: | ---: |
| January 1 to 15 | 106 | 9,211 | 0 | 42 |
| January | 178 | 17,183 | 1 | 71 |
| January to March | 307 | 29,925 | 1 | 141 |
| January to December | 322 | 31,509 | 1 | 152 |

[January calendar](https://ailayoffs.org/layoffs/january-2027?utm_source=github&utm_medium=dataset&utm_campaign=jan27-revisions) · [January employer CSV with changes since December 19](https://huggingface.co/datasets/ailayoffs/january-2027-warn-revisions) · [Current first-quarter totals and sample](https://ailayoffs.org/api/sector-explorer?window=q1-2027&stream=warn)

## How to get daily employer records with stock tickers

The [AI Layoffs CSV & API Data Pass](https://ailayoffs.org/pricing?from=gh-sector-27&utm_source=github&utm_medium=dataset&utm_campaign=jan27-revisions#pro-plans) costs **$99 per month for one person or $249 per month for five seats**. In the daily feed, use the state-listed effective date to select events and the employer name as filed to check parent company matches. One ticker can cover several subsidiaries or facilities. The free files here stay dated so you can reproduce a result.

## What the files cover

* The state and month CSV covers all 2027 effective dates we had on file on December 27. It includes 82 state-months. An absent row means we have no dated notice for that state and month. Add notice and job counts across months. A single employer may appear in several months or states.
* The 150-row CSV is a sample by size. It contains the 60 largest January notices, the 40 largest February and March notices combined and the 50 largest dated 2026 notices in our current pool. Use the summary JSON or state-month file for totals.
* The sector table and JSON use the full pool of 1,758 notices, covering 155,184 stated jobs. It combines recent filings from the past 180 days, upcoming notices and the 2027 file, with duplicates removed. Coverage for 2026 is partial. We assigned an industry code to 1,690 employers' notices using the North American Industry Classification System (NAICS). Industry classifications are our estimates.
* Each WARN notice counts once. Jobs are summed where stated. A closure may be temporary. The filing or receipt date can precede the effective date by months. The state identifies the reporting jurisdiction. Notices cannot establish final job losses or an AI cause.

| Sector | Pool notices | Pool jobs stated | Pool closures | January notices |
| --- | ---: | ---: | ---: | ---: |
| Manufacturing, Aerospace & Auto | 435 | 40,170 | 208 | 35 |
| Retail, E-Commerce & Hospitality | 200 | 21,528 | 106 | 34 |
| Healthcare, Pharma & Biotech | 311 | 19,698 | 60 | 22 |
| Consulting, Legal & IT Services | 209 | 16,678 | 46 | 17 |
| Software, Cloud & AI | 113 | 9,799 | 24 | 19 |
| Logistics, Warehousing & Travel | 113 | 9,612 | 53 | 14 |
| Banking, Fintech & Insurance | 112 | 8,671 | 19 | 15 |
| Media, Telecom & Gaming | 54 | 7,145 | 19 | 4 |
| Education & Public Sector | 34 | 529 | 1 | 6 |
| Other & Unclassified WARN | 177 | 21,354 | 32 | 12 |

**Correction, December 27.** The previous sample shifted dates during export. For example, Boeing's Washington notice lists January 22. The old file showed January 21. We now use state calendar dates directly. The previous sector summary also used a different pool. The January and quarterly figures here include only US WARN notices with effective dates in those periods. The earlier web brief included 58 December company announcements.

Source and citation. AI Layoffs, [US WARN notices by sector](https://ailayoffs.org/data/sector-explorer), December 27, 2026. CC BY 4.0.
