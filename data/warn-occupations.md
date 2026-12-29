# US WARN notices by occupation and observed AI exposure, Q1 2027

[Archived edition and notebook](https://doi.org/10.5281/zenodo.25734985)

As of 2026-12-29, 37 employer letters from 9 US states list 4,390 positions in layoffs scheduled to start in January through March 2027. Of those, 3,627 have an exact match to an observed AI exposure score across 178 occupations. 763 lack a score. The letters cite AI or automation as a cause in 0 of 37 cases.

The three CSVs are free to download. Each row groups job titles under one 2018 US Standard Occupational Classification (SOC) code. A final row keeps titles we could not assign. Use one file at a time. The 2027 file includes Q1.

| First layoff date | File | Letters | Jobs with counts | Jobs with a score |
| --- | --- | ---: | ---: | ---: |
| Q1 2027 | `warn_occupations_2027_q1.csv` | 37 | 4,390 | 3,627 |
| 2027 | `warn_occupations_2027.csv` | 38 | 4,544 | 3,713 |
| 2026 | `warn_occupations_2026.csv` | 323 | 45,490 | 39,248 |

## What does a score mean?

The score measures how much of an occupation’s work AI can do and where Claude was observed doing work of that kind. Higher scores mean more overlap. The score cannot tell us why an employer cut jobs or whether someone will lose a job. A blank score means no exact match. Zero is a published score. A blank job count means the letter gave no number for any title in that group. For example, compare these Q1 rows. The occupation links show employers and job titles across dates.

| Occupation | SOC | Stated jobs | Observed exposure |
| --- | --- | ---: | ---: |
| [Production planner](https://ailayoffs.org/layoffs-by-job-title/production-planners?utm_source=github&utm_medium=dataset&utm_campaign=warn-soc27) | 43-5061 | 196 | 0.0934 |
| [Customer service representative](https://ailayoffs.org/layoffs-by-job-title/customer-service-representatives?utm_source=github&utm_medium=dataset&utm_campaign=warn-soc27) | 43-4051 | 30 | 0.7011 |
| [Janitor](https://ailayoffs.org/layoffs-by-job-title/janitors?utm_source=github&utm_medium=dataset&utm_campaign=warn-soc27) | 37-2011 | 207 | 0 |
| [Assembler](https://ailayoffs.org/layoffs-by-job-title/assemblers?utm_source=github&utm_medium=dataset&utm_campaign=warn-soc27) | 51-2092 | 187 | Missing |

## How the sample was built

The [title index](https://ailayoffs.org/layoffs-by-job-title?utm_source=github&utm_medium=dataset&utm_campaign=warn-soc27) draws on employers’ public Worker Adjustment and Retraining Notification (WARN) letters. We use the first layoff date in each letter, falling back to the date on the state list. We exclude letters that combine counts across states. Each job title gets our reading of its US occupation code (SOC 2018) where possible. We match codes exactly. Counts cover only the letters we could read that name jobs. The Q1 file covers CO, FL, HI, IL, OH, OR, VA, WA, WV. We excluded 2 multistate letters and retained 47 title entries without counts. An employer may change dates or cancel a notice after this snapshot. These are scheduled cuts, with partial coverage. Neither the absolute totals nor changes between periods estimate a national trend.

For HR analytics or workforce planning, group by the first two digits of the code and report the share of positions with a score before comparing groups. Add jobs only. Summing employer or letter counts across occupations would count some more than once.

## Fields

- `period` · First layoff date window. Q1 is part of 2027.
- `as_of` · UTC snapshot date, including only letters on file then.
- `soc_code` · 2018 Standard Occupational Classification (SOC) code. Blank for unassigned titles. Read as text.
- `occupation` · US occupation title for the code or Occupation unassigned.
- `jobs_stated` · Sum of stated counts for titles in this group. Empty if all counts are missing.
- `employers` · Distinct employers within this code. Omitted for the unassigned group.
- `letters` · Distinct included letters for this group. A letter can occur in multiple groups.
- `title_rows` · Title entries in the letters, including those without a count.
- `titles_without_count` · Entries without a headcount, a subset of title_rows.
- `observed_exposure` · Anthropic observed exposure, from 0 to 1. Empty where no score matches.

## Working with employer or listed-company records

The [sample rows](https://ailayoffs.org/api/downloads/job-titles-sample.csv?utm_source=github&utm_medium=dataset&utm_campaign=warn-soc27) show how recruiters can filter by employer, title and date. The sample covers different dates. Join nonempty notice_id values to Notice ID in the all-employer file. For a ticker file, use only a column named Full notice ID. Its ordinary Notice ID is shorter. If the full column is absent, skip the match. Count positions from the titles only and keep unmatched rows.

The separate employer files have a [30-day evaluation](https://ailayoffs.org/data/key?utm_source=github&utm_medium=dataset&utm_campaign=warn-soc27) covering the latest 180 days of notices. [Internal use](https://ailayoffs.org/pricing?utm_source=github&utm_medium=dataset&utm_campaign=warn-soc27#pro-plans) costs $99 per month for one seat or $249 for five. [Investment use](https://ailayoffs.org/data/investors?utm_source=github&utm_medium=dataset&utm_campaign=warn-soc27#trial) requires its own licence. No key is required for the occupation totals here.

## Citation and sources

AI Layoffs (2026-12-29). *US WARN notices by occupation and observed AI exposure, Q1 2027*. The aggregates here are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The separate employer files have their own terms.

[Score file](https://huggingface.co/datasets/Anthropic/EconomicIndex/resolve/f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9/labor_market_impacts/2026_12/job_exposure.csv) from the Anthropic Economic Index, Labor market impacts, December 15, 2026 revision. Data under CC BY. Scores unchanged, keyed by SOC. Based on August and November 2025 usage. [Method](https://www.anthropic.com/research/labor-market-impacts) and [revision notes](https://huggingface.co/datasets/Anthropic/EconomicIndex/blob/main/labor_market_impacts/README.md).

Includes information from the O*NET 20.1 and 27.2 Databases by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA), under CC BY 4.0. O*NET® is a trademark of USDOL/ETA. Anthropic modified the information. USDOL/ETA has not approved, endorsed or tested these modifications.

## Matching issuer records locally

Add full_id=true to the ticker CSV request. Match nonempty notice_id values in the job title file to Full notice ID in the ticker file. The ordinary Notice ID in that file is shortened. The 2019 to 2024 archive has no full IDs. Keep unmatched rows and count jobs only from the titles. If your file lacks Full notice ID, skip the match until you have a file with that column. The public title and ticker samples cover different periods and may have no matches.

Use Python on your own computer. Keep private files and keys out of hosted notebooks. Save the [script](join_warn_titles.py) next to the Q1 CSV and your two exports. For a licensed download, send your key only in the Authorization header to ailayoffs.org.

- Title export at `/api/v1/job-titles?format=csv&limit=50000`
- Issuer export at `/api/licensed/warn-notices-by-ticker.csv?full_id=true&cik=true`

```sh
python3 join_warn_titles.py titles.csv tickers.csv warn_occupations_2027_q1.csv joined.csv
```

Each title stays on one row. An ambiguous listing, absent filing ID or missing issuer gets a label in ticker_status. Do not interpret a missing match as proof that the employer is privately held. Check that the total of workers before and after the join agrees for the same dates and the same single-state letters.

In the December 29 check, the complete issuer file matched 622 of 1,256 title entries across 17 notices and 14 tickers. Those titles account for 1,668 stated positions, of which 1,350 also had an exposure score. Employer and security files update independently of this snapshot.
