# ailayoffs: US layoff data for research

US employers must tell their state before most large layoffs (the WARN Act). [AI Layoffs](https://ailayoffs.org/data/python-r-stata) reads those notices every day from 44 states and Washington DC, and works out which stock each employer belongs to. This package gives you the result as a pandas DataFrame, a CSV or a Stata file.

```bash
pip install ailayoffs
```

## Free, without a key

```python
import ailayoffs as al

al.listed_notices()       # layoff notices at listed companies: ticker, exchange, SEC number (the last 60 days)
al.weekly("TOTAL")        # US layoffs week by week since 2016, also by state
al.register()             # job cuts worldwide linked to AI, with the employer's own words and the source
al.checked_cuts()         # job cuts checked for AI and not linked to it: your comparison group
al.stock_reactions()      # how each stock moved against the S&P 500 around a job cut
al.bankruptcies()         # listed companies that went bankrupt, and the layoff notices they filed the year before
al.companies(["Boeing", "intel.com", "NYSE:F"])   # what is on file for a list of companies
al.fields("ticker")       # what every column means
```

Days arrive as dates, counts as whole numbers, and `cik` as ten digits, the way Compustat and EDGAR write it.

## The whole panel since 2019, with a key

A key is free for 30 days, no card. It opens the last 180 days, so you can check that the data fits your question.

```python
al.request_key("you@university.edu")     # one email with a button; the key follows once you press it

panel = al.listed_notices(key="...", delisted=True)
```

`delisted=True` adds the companies that have left the market since, such as Yellow and Nordstrom. Without them your sample holds only the survivors.

| With a key | What it is |
| --- | --- |
| `listed_notices(delisted=True)` | Notices at listed companies since January 2019, by ticker and SEC number |
| `all_notices(history=True)` | Every notice, private employers too, back to 1988 |
| `job_titles(soc="15")` | The job titles in the employers' letters, with a SOC 2018 code, for the states that publish them |

You can also put the key in the environment variable `AILAYOFFS_KEY`.

The [research licence](https://ailayoffs.org/data/research-licence) opens the whole panel for a university team for 12 months, $990, with the right to publish and to share a replication extract. Companies take the [Data Pass](https://ailayoffs.org/pricing), $99 a month.

## Stata

One command saves any table as a `.dta` file, with days as Stata dates and yes and no as 1 and 0:

```bash
ailayoffs weekly weekly.dta
ailayoffs listed-notices notices.dta
AILAYOFFS_KEY=... ailayoffs listed-notices panel.dta --delisted
```

With [uv](https://docs.astral.sh/uv/) you need not install anything: `uvx ailayoffs weekly weekly.dta`.

## R

```r
weekly <- read.csv("https://ailayoffs.org/api/weekly-layoff-notices.csv", na.strings = "", fileEncoding = "UTF-8-BOM")
```

The [guide](https://ailayoffs.org/data/python-r-stata) has the rest for R.

## Before you use it in a paper

- The date on a notice is often a week or more before anyone could read it. For stock returns, count from `first_seen`, the day it first appeared in the data (filled from May 2022 on).
- Some states, New Jersey and Pennsylvania among them, give no filing day, so `notice_date` is empty there.
- The ticker is our reading of who owned the employer on the notice's day. The rest is what the state published.
- `print(al.citation())` gives the line to cite.

The free files may be used with a link to AI Layoffs ([terms](https://ailayoffs.org/license)). The code is under the MIT licence. Questions: hello@ailayoffs.org.
