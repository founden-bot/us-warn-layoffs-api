# WARN notices and layoffs by stock ticker

[This earnings season's list, and a check of your own tickers](https://ailayoffs.org/data/earnings-watch?utm_source=github&utm_medium=guide). About 18 in 100 notices at listed companies carry a subsidiary's name that doesn't say whose it is: [how we counted](../WARN_NOTICE_ALERTS.md#the-notices-an-alert-on-the-name-alone-misses). Here each one stands under its owner's ticker.

As of Dec 29, 2026: layoff notices (WARN) from 44 US states and Washington DC, each with the stock ticker of the listed company that owns the employer, and the job cuts companies announced, with what each said about AI.

- **Notices and announcements since Q4 2026 began, or starting around its results, listed companies or not:** 1,177 (259,187 people, where the number was stated)
- **Listed companies among them:** 315 (74 in the S&P 500)
- **Job cuts where the company named AI as a reason:** 54
- **Whole sites closing:** 305

Check your own companies (up to 200 tickers, names or websites), or get every listed company by email as a spreadsheet, free: https://ailayoffs.org/data/earnings-watch
Free 25-row UTF-8 CSV sample (no key): https://ailayoffs.org/api/earnings-watch?format=csv
Full keyed JSON & CSV API (up to 1,000 rows, GET/POST): https://ailayoffs.org/api/v1/earnings-watch

Checking more than one company? One free call answers up to 100 of them, by name, web domain or stock ticker, with no key: https://ailayoffs.org/api/layoffs?companies=Boeing|intel.com|NYSE:F&format=text

## S&P 500 and listed companies first

| Company | Ticker | S&P 500 | What happened | People | Date | Place |
|---|---|---|---|---|---|---|
| Fiserv | Nasdaq:FISV | Yes | Job cuts it links to AI | 3,000 | Nov 3, 2026 | United States |
| American Express | NYSE:AXP | Yes | Job cuts it links to AI | 3,500 | Oct 23, 2026 | United States |
| Kroger | NYSE:KR | Yes | Job cuts it links to AI | 3,000 | Oct 12, 2026 | United States |
| FICO (Fair Isaac) | NYSE:FICO | Yes | Job cuts it links to AI | 581 | Oct 6, 2026 | United States |
| Block (Square) | NYSE:XYZ | Yes | Job cuts it links to AI | not stated | Nov 5, 2026 | United States |
| T-Mobile | Nasdaq:TMUS | Yes | Layoff notice | 358 | Feb 2, 2027 | Schaumburg |
| Boeing | NYSE:BA | Yes | Layoff notice | 835 | Jan 22, 2027 | Puget Sound |
| Boeing | NYSE:BA | Yes | Announced job cuts | 835 | Dec 9, 2026 | United States |
| Citigroup | NYSE:C | Yes | Announced job cuts | 600 | Dec 7, 2026 | Poland |
| IBM | NYSE:IBM | Yes | Announced job cuts | 230 | Dec 7, 2026 | Costa Rica |
| FedEx | NYSE:FDX | Yes | Announced job cuts | 693 | Dec 4, 2026 | United States |
| Broadcom | Nasdaq:AVGO | Yes | Layoff notice | 122 | Feb 12, 2027 | 3421 Hillview Ave. Palo Alto CA 94304 |
| Ford | NYSE:F | Yes | Announced job cuts | 2,300 | Dec 1, 2026 | Germany |
| FedEx | NYSE:FDX | Yes | Closing a site | 142 | Mar 1, 2027 | 1081 Fullerton Rd. Rowland Heights CA 91748 |
| FedEx | NYSE:FDX | Yes | Closing a site | 126 | Mar 1, 2027 | 3333 Grand Ave Los Angeles CA 90007 |
| FedEx | NYSE:FDX | Yes | Closing a site | 106 | Mar 1, 2027 | 9339 Ann St. Santa Fe Springs CA 90670 |
| Fred Meyer | NYSE:KR | Yes | Closing a site | 113 | Jan 31, 2027 | Tacoma |
| Procter & Gamble | NYSE:PG | Yes | Announced job cuts | 13,000 | Nov 19, 2026 | Global |
| Accenture | NYSE:ACN | Yes | Announced job cuts | 950 | Nov 18, 2026 | Portugal |
| Cisco | Nasdaq:CSCO | Yes | Layoff notice | 121 | Jan 19, 2027 | 170 West Tasman Drive San Jose CA 95134 |

## Subscribe or export the full dataset (self-serve Stripe)

- **CSV & API Data Pass ($99 a month, or $990 a year Individual / $249 a month, or $2,490 a year (up to 5 seats) 5-seat Team):** instant Bearer API key, full /api/v1/earnings-watch JSON & CSV exports, 2019+ ticker WARN CSV, and daily Pro alerts: https://ailayoffs.org/pricing?from=assistant-ew#pro-plans
- **Company & Vendor Watch (30 days free, then $49 a month or $490 a year, for up to 1,000 customers):** upload up to 1,000 tickers, customers, or suppliers for next-morning WARN alerts: https://ailayoffs.org/customer-watch?from=assistant-ew
- **Pro Layoff Alerts (14 days free, then $29 a month, or $290 a year):** daily new WARN filings and corporate job cuts by email: https://ailayoffs.org/layoff-alerts


## Hear when a portfolio company, supplier, or competitor files next

Customer Watch emails the morning after a company on a list has a US layoff or closing notice published, also when it files under a subsidiary's name, or, for a listed one, a layoff reported to the stock market regulator (SEC). Free for 30 days, no card, then $49 a month if they go on. Up to 200 companies by command, with the address of the person who wants the emails (they confirm in their inbox):

```
curl -X POST https://ailayoffs.org/api/v1/watch -H "Content-Type: application/json" -d '{"email":"you@company.com","companies":["Boeing","Acme Supply, Toledo, Ohio"]}'
```

More free files of US layoff notices: [the front page of this repository](../README.md).
