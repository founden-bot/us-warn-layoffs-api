# US WARN notices for January and the first quarter of 2027

**December 27, 2026 correction.** The previous summary mixed 58 December company announcements into the US notice totals, adding 28,665 jobs to each period. We now count only US WARN notices by the state-listed effective date. The December 26 sector sample also shifted calendar dates. Use the corrected files below.

| Effective dates | US notices | Jobs stated | States | Ticker matches |
| --- | ---: | ---: | ---: | ---: |
| January 1 to 15 | 106 | 9,211 | 22 | 42 |
| January 1 to 31 | 178 | 17,183 | 29 | 71 |
| January 1 to March 31 | 307 | 29,925 | 32 | 141 |

One January notice omitted its headcount. Each period includes the preceding rows. These records do not establish how many people eventually lose work or why. A ticker match is a notice linked to a listed company, which may own the filing employer. Several notices may share a ticker.

## What changed between the December 19 and 26 files?

For January, **19 additions** with 2,322 stated jobs and **one duplicate removed** with 41 jobs took the public file from 160 notices and 14,902 jobs to 178 notices and 17,183 jobs. Some additions were filed earlier. For example, two Groveport, Ohio notices appeared in the second file with November notice dates and a combined 299 jobs.

* [All 178 January notices with employer, state, location, dates and changes](data/january_2027_employers.csv)
* [Changes by state](data/january_2027_by_state.csv) and [totals with exact source URLs and file hashes](data/january_2027.json)
* [2027 notices by state and month](data/us_warn_2027_by_state_and_month.csv) and [sector breakdown and sample methodology](data/2027-warn-wave-brief.md)
* [Reproduce the two snapshots](scripts/compare_january.py) with Python 3 and no API key. Both inputs are pinned to their original versions. Match on notice ID, keep the same Michigan GM notice across a source change, and remove a duplicate in Pueblo, Colorado. The employer file retains both old IDs for that merge.

## Which API includes stock tickers and dates?

The [AI Layoffs CSV & API Data Pass](https://ailayoffs.org/pricing?from=gh-q1-2027-brief&utm_source=github&utm_medium=dataset&utm_campaign=jan27-revisions#pro-plans) costs **$99 per month for one person or $249 per month for five seats**. It includes a daily employer feed, state notice and effective dates where supplied, and ticker matches where available. The [AWS Marketplace listing](https://aws.amazon.com/marketplace/pp/prodview-tpfl6fnfgjgkq) sold by O-mega Enterprise, Inc. identifies the individual Data Pass.

Run [pull_q1_2027_warn_csv.py](scripts/pull_q1_2027_warn_csv.py) for a [free 25-row sample](https://ailayoffs.org/api/sector-explorer?window=q1-2027&stream=warn&format=csv). Set the AILAYOFFS_API_KEY environment variable for the licensed endpoint. The script prints the number returned and the number available. The data can change as states amend notices.

Cite AI Layoffs, US WARN notices for January and the first quarter of 2027, December 27, 2026. Data files under CC BY 4.0.

Permanent editions for citation include [January notices and weekly changes](https://doi.org/10.5281/zenodo.25677671) and [state, month and sector totals](https://doi.org/10.5281/zenodo.25677672).
