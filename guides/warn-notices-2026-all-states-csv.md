# WARN notices of all states in one free CSV: the last 12 months, 2026 included

Free, no sign-up, renewed every week. One row per notice, with the same columns for every state.

**4,207 notices for 370,217 workers** (where the state gives a number), counted from the file on 2027-01-02.

- **Download:** https://github.com/founden-bot/us-warn-layoffs-api/releases/download/all-states/us-warn-notices-last-12-months.csv
- **As plain text, for a script or an assistant:** https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-warn-notices-last-12-months.csv
- **One state only:** [a file per state](../data/us-warn-notices-by-state)
- **Columns:** notice_id, state, state_name, employer, location, notice_date, layoff_date, workers, site_closes, temporary, amended, more

In Python:

```python
import pandas as pd
df = pd.read_csv("https://github.com/founden-bot/us-warn-layoffs-api/releases/download/all-states/us-warn-notices-last-12-months.csv")
df[df["state_name"] == "California"].sort_values("notice_date", ascending=False).head(20)
```

## By state

| State | Notices | Workers | Sites closing | Newest notice |
|---|---|---|---|---|
| California | 1,597 | 84,808 | 432 | 2026-12-22 |
| Florida | 228 | 17,103 | 39 | 2026-12-21 |
| New York | 213 | 15,916 | 148 | 2026-12-03 |
| New Jersey | 170 | 23,508 | 4 | not stated |
| Washington | 149 | 31,380 | 51 | 2026-12-18 |
| Texas | 130 | 19,976 | 2 | 2026-12-28 |
| Maryland | 128 | 9,439 | 50 | 2026-12-30 |
| Illinois | 121 | 24,498 | 81 | 2026-12-31 |
| Iowa | 98 | 3,667 | 35 | 2026-12-03 |
| Ohio | 90 | 10,388 | 56 | 2026-12-24 |
| Pennsylvania | 89 | 13,121 | 59 | not stated |
| Georgia | 89 | 11,927 | 49 | 2026-12-29 |
| Oregon | 82 | 3,131 | 46 | 2026-12-08 |
| North Carolina | 80 | 8,080 | 44 | 2026-12-30 |
| Virginia | 76 | 9,143 | 42 | 2026-12-28 |
| Massachusetts | 73 | 7,073 | 4 | 2026-12-16 |
| Wisconsin | 70 | 4,886 | 43 | 2026-12-21 |
| Michigan | 64 | 10,090 | 31 | not stated |
| Arizona | 59 | 2,169 | 0 | 2026-12-18 |
| Tennessee | 58 | 7,534 | 4 | 2026-12-18 |
| South Carolina | 54 | 5,667 | 1 | not stated |
| Colorado | 53 | 5,335 | 21 | 2026-12-08 |
| Kentucky | 41 | 3,785 | 25 | 2026-12-18 |
| Missouri | 41 | 4,230 | 22 | 2026-12-08 |
| Hawaii | 37 | not stated | 2 | 2026-12-08 |
| Alabama | 35 | 4,421 | 21 | 2026-12-08 |
| Minnesota | 33 | 1,893 | 18 | 2026-11-16 |
| Indiana | 31 | 4,418 | 21 | 2026-11-12 |
| Nevada | 26 | 3,037 | 13 | 2026-10-29 |
| Connecticut | 23 | 2,714 | 11 | 2026-12-07 |
| Louisiana | 22 | 2,549 | 3 | 2026-11-10 |
| Washington DC | 18 | 3,229 | 2 | 2026-11-10 |
| Oklahoma | 15 | not stated | 8 | 2026-12-01 |
| Mississippi | 15 | 2,184 | 11 | 2026-07-21 |
| Utah | 14 | 1,869 | 0 | 2026-10-30 |
| West Virginia | 13 | 1,713 | 7 | 2026-12-15 |
| Kansas | 11 | 206 | 0 | 2026-12-01 |
| Idaho | 9 | 739 | 1 | 2026-12-08 |
| Nebraska | 9 | 1,246 | 0 | 2026-12-04 |
| Vermont | 8 | 436 | 0 | 2026-10-20 |
| Rhode Island | 7 | 837 | 5 | 2026-10-29 |
| Maine | 7 | 170 | 0 | 2026-10-12 |
| Delaware | 6 | 319 | 0 | 2026-11-12 |
| New Mexico | 5 | 985 | 0 | 2026-10-30 |
| Montana | 4 | 104 | 1 | 2026-11-05 |
| South Dakota | 4 | 87 | 0 | 2026-08-10 |
| Alaska | 1 | 160 | 0 | 2026-07-06 |
| North Dakota | 1 | 47 | 0 | 2026-01-15 |

Not in it: Arkansas, New Hampshire and Wyoming. Where a cell says "not stated", the state doesn't publish that.

## More than the free file

The paid file also has each employer's website and industry, the day we first saw a notice, and every notice since January 2025.

- **Every Monday by email, with that week's new notices counted: $19 a month.** Cancel from any of the emails. No account: https://ailayoffs.org/warn-notices/download?plan=weekly&src=assistant#buy
- **The same file once: $49.** The link opens the newest version for 30 days: https://ailayoffs.org/warn-notices/download?src=assistant#buy
- **Every notice since 1988:** [the counts, free, and the whole file](historical-warn-notices-since-1988.md)
- **By API, every morning:** [examples on the front page](../README.md)

Free for your own work, research and reporting with the credit "AI Layoffs (ailayoffs.org)". In a product you sell it is [a licence](layoff-data-in-your-product.md).

More free files of US layoff notices: [the front page of this repository](../README.md).
