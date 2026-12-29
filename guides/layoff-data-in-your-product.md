# Show US layoff data in your own product: feed, licence and price

For software companies and data platforms. [Samples, licence and price on one page](https://ailayoffs.org/data/for-platforms?utm_source=github&utm_medium=guide). The data as code: [the API with examples](../README.md).

For data platforms and software that show their customers what happens at companies. 74,899 notices since 1988, from 44 states and Washington DC. New ones are added every day.

- **Page to cite:** https://ailayoffs.org/data/for-platforms

## Samples, no sign-up (CSV)

- **The newest notices**: https://ailayoffs.org/api/downloads/warn-sample.csv . 50 notices from the past month, with every column of the full file.
- **Every state, the last 12 months**: https://ailayoffs.org/api/downloads/us-warn-notices.csv . All notices of a year from 44 states and Washington DC, in plain columns: employer, place, dates, people and whether the site closes. Free to test with.
- **Notices by stock ticker**: https://ailayoffs.org/api/warn-listed.csv . Recent notices at listed companies, each with the ticker of the company that owned the employer.
- **Job titles**: https://ailayoffs.org/api/downloads/job-titles-sample.csv . Which jobs are cut and how many people hold each, read from the employers’ letters.
- **Whom to contact**: https://ailayoffs.org/api/downloads/employer-contacts-sample.csv . The job title of the official each employer names, and a link to the letter.
- **Layoffs and AI**: https://ailayoffs.org/api/register.csv . Job cuts worldwide since 2023 where the employer spoke about AI, each with its source.
- **Coverage**: https://ailayoffs.org/api/coverage.csv . How many notices we hold for each state and month, so you can see every gap.
- **Every column explained**: https://ailayoffs.org/api/data-dictionary.csv . The name and meaning of each column in each file.

## Test it on your own companies

Up to 100 names, websites or tickers in one free call: https://ailayoffs.org/api/layoffs?companies=Boeing,intel.com,NKE

## What we add to the state lists

- **The name people know, and the website**: A notice names the legal entity that filed it. We add the everyday name, and the website for 3,680 employers, so a notice meets the right company in your records.
- **The stock ticker**: 13,705 notices since January 2019 carry the ticker of the listed company that owned the employer on that day. The full file can also give those of companies that have left the stock market since.
- **The jobs being cut**: Taken from the employer’s letter to the state, where the state publishes it.
- **Closing or not**: Whether the site closes for good, from the state’s list, the letter or the news. Blank when nobody says.
- **Corrected dates**: States mix up dates. We correct the ones that cannot be right, and keep the state’s own date beside ours.
- **Repeats merged**: A notice that a state lists again under a new number stays one row, with one lasting ID.
- **Layoffs reported to the SEC**: 2,048 filings by 1,214 listed companies since 2019. 1,548 of them have no notice on a state list.

## Licence and price

| Use | Price | What it allows |
|---|---|---|
| Show it in your product | $1,000 a month, or $10,000 a year | The whole feed for your own customers, with a credit to AI Layoffs. Cancel at the end of any month. |
| Sell it to investors | From $20,000 a year | For platforms whose customers use the data in investment research. |
| Share the revenue | No fixed price | For marketplaces that sell many firms’ data and pay each owner a share. Never exclusive. |

The first 30 days are free: the daily feed, with stock tickers for the last 180 days. The full history comes with the licence.


## Questions

**Where do the notices come from?** From the lists that US states publish. Large employers must tell their state before most mass layoffs and site closings, under the federal WARN Act or a state law. We read some lists ourselves, and the others through the open collector that Big Local News runs at Stanford.

**May we show the data to our customers?** Yes, that is what the licence is for. The notices are public records, and what we add to them is ours to license. What you may not do is pass on the raw files as a dataset of your own.

**How far back does it go?** All employers from January 2025, in full detail. Before that, an archive of 65,241 notices back to 1988. The states started at different times, so the early years are thin. Notices by stock ticker start in January 2019.

**Can we see what was known on a given day?** Yes. Each notice carries the day it was first seen in the data, from May 2022. For Texas, Florida, Washington, California and Illinois it is the day the state received the notice.

**Which states are missing?** Arkansas, New Hampshire and Wyoming publish no usable list. We do not read Minnesota, Nevada and West Virginia yet.

**Is there personal data in it?** No names, phone numbers or email addresses. For the person to contact you get the job title and a link to the letter the state published.

**Does a notice mean the company is in trouble?** Not by itself. Healthy companies close sites and move work too. Show it as a fact with its date, not as a warning about the company.

**What if a row is wrong?** Write to us. We check it against the state’s list and answer by email. The correction goes into the feed under the same ID.

More free files of US layoff notices: [the front page of this repository](../README.md).
