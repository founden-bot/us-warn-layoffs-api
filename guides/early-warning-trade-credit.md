# Is a layoff notice an early warning that a customer goes bankrupt?

For credit managers, suppliers and trade credit insurers. [Check which of your own customers filed a layoff notice](https://ailayoffs.org/customer-watch?utm_source=github&utm_medium=guide), free. [Every case on one page](https://ailayoffs.org/data/layoffs-before-bankruptcy?utm_source=github&utm_medium=guide).

56 of the 186 larger US-listed companies that went bankrupt since Jan 2020 had filed a layoff notice in the 12 months before, half of them 121 days ahead or more.

Most companies that file one stay in business: 1.3 in 100 went bankrupt within a year, against 0.6 in 100 companies of the same size without a notice.

So for whoever sells, insures or prices trade credit a notice is a reason to look, not proof that a customer can't pay: what it owes, what is about to ship, and whether it closes a site or files again. Checking a list of customers is free, private companies included: https://ailayoffs.org/customer-watch. An email the morning after one of them files is free for 30 days, then $49 a month or $490 a year, for up to 1,000 customers.

- **Free CSV of all 186 studied US-listed bankruptcies:** https://ailayoffs.org/api/layoffs-before-bankruptcy.csv
- **How it was counted:** We counted this ourselves among 3,655 companies listed in New York with at least $100 million in assets, from their own reports to the SEC and the notices states publish, subsidiaries included. Bankruptcies are few, so the difference is rough: somewhere between 1.4 and 3.1 times as often. Banks, insurers, funds and property companies are left out, and each company is compared with others of its size in the same year. A bankruptcy counts from the company's own report (Form 8-K, item 1.03).
- **Size-matched bankruptcy rate ratio:** 2.2x (95% range 1.4x to 3.1x)
- **After a job cut the company reported to the SEC itself:** Most go on. Of 1,085 listed companies that told the SEC about a job cut between January 2019 and December 2025, 48 went bankrupt within a year: 4 in 100. After a cut of under 10% of staff it was 2 in 100, and after a cut of half or more 9 in 100. https://ailayoffs.org/data/sec-layoff-filings
- **Page to cite:** https://ailayoffs.org/data/layoffs-before-bankruptcy

Checking more than one company? One free call answers up to 100 of them, by name, web domain or stock ticker, with no key: https://ailayoffs.org/api/layoffs?companies=Boeing|intel.com|NYSE:F&format=text

## The newest 25 that filed a layoff notice first

| Company | Bankruptcy | First notice in the year before | Days between | Jobs on the notices |
|---|---|---|---|---|
| Children's Place | 2026-11-08 | 2026-11-06 | 2 | 593 |
| QVC Group | 2026-04-16 | 2025-05-12 | 339 | 529 |
| Sonder | 2025-11-14 | 2025-10-31 | 14 | 90 |
| Wolfspeed | 2025-06-30 | 2024-10-23 | 250 | 146 |
| Sunnova | 2025-06-08 | 2025-06-03 | 5 | not stated |
| 23andMe | 2025-03-23 | 2024-11-19 | 124 | 153 |
| Danimer Scientific | 2025-03-18 | 2025-03-14 | 4 | 82 |
| Canoo | 2025-01-17 | 2024-08-14 | 156 | 185 |
| Vroom | 2024-11-13 | 2024-01-23 | 295 | 515 |
| Tupperware | 2024-09-17 | 2024-06-12 | 97 | 46 |
| Big Lots | 2024-09-09 | 2024-07-29 | 42 | 1211 |
| SunPower | 2024-08-05 | 2024-04-24 | 103 | 812 |
| Delta Apparel | 2024-06-30 | 2024-04-03 | 88 | 19 |
| Fisker | 2024-06-19 | 2024-04-29 | 51 | 324 |
| DermTech | 2024-06-18 | 2024-04-18 | 61 | 101 |
| Cue Health | 2024-05-28 | 2024-01-04 | 145 | 695 |
| Casa Systems | 2024-04-03 | 2023-04-05 | 364 | 6 |
| Invitae | 2024-02-13 | 2023-12-13 | 62 | 238 |
| Shift Technologies | 2023-10-09 | 2023-10-06 | 3 | 78 |
| Amyris | 2023-08-09 | 2023-06-26 | 44 | 254 |
| Proterra | 2023-08-07 | 2023-01-19 | 200 | 135 |
| Yellow | 2023-08-06 | 2023-02-28 | 159 | 14400 |
| Tattooed Chef | 2023-07-02 | 2023-06-29 | 3 | 720 |
| Lordstown Motors | 2023-06-27 | 2023-05-09 | 49 | 152 |
| Athenex | 2023-05-14 | 2022-12-15 | 150 | not stated |

## Hear when a customer, supplier or credit exposure files next

Customer Watch emails the morning after a company on a list has a US layoff or closing notice published, also when it files under a subsidiary's name, or, for a listed one, a layoff reported to the stock market regulator (SEC). Free for 30 days, no card, then $49 a month if they go on. Up to 200 companies by command, with the address of the person who wants the emails (they confirm in their inbox):

```
curl -X POST https://ailayoffs.org/api/v1/watch -H "Content-Type: application/json" -d '{"email":"you@company.com","companies":["Boeing","Acme Supply, Toledo, Ohio"]}'
```

More free files of US layoff notices: [the front page of this repository](../README.md).
