# 401(k) rollover prospecting: US layoffs with the employer's 401(k), for financial advisors

[The whole list, by state and metro area](https://ailayoffs.org/data/wealth-advisors?utm_source=github&utm_medium=guide), is free by email for 30 days.

Money in motion, for financial advisors who help people with a 401(k) rollover after a layoff. It names employers, never the people laid off. 964 US layoff notices of the last 90 days and ahead, matched to the employer's 401(k) or 403(b) from its Form 5500 (US Labor Department). About $8.2 billion in retirement savings stands behind them by our estimate. Updated daily.

The estimate is the jobs that end, times the share of the staff with an account, times the average account. The average is over everybody in the plan; what the people laid off hold is published by nobody, and much of it stays where it is. Quote it as an estimate.

- **The whole list, by state, metro area and record keeper:** free by email for 30 days, no card, then $99 a month: https://ailayoffs.org/data/wealth-advisors#list
- **The largest 5 of each state as a free CSV, no email:** https://ailayoffs.org/api/downloads/layoffs-401k-by-state.csv
- **Page to cite:** https://ailayoffs.org/data/wealth-advisors

## The largest by estimate

| Employer | Where | Day | Jobs | Average account | Record keeper | Estimated savings |
|---|---|---|---|---|---|---|
| Boeing | Puget Sound, Washington | Jan 22, 2027 | 835 | $389,000 | not stated | $322 million |
| Weil, Gotshal & Manges | New York, New York | Feb 4, 2027 | 888 | $327,000 | Fidelity | $265 million |
| Qualcomm | 10 places in California | Jan 12, 2027 | 517 | $499,000 | Fidelity | $248 million |
| International Motors | Springfield/Clark, Ohio | Oct 2, 2026 | 1,341 | $184,000 | Empower | $242 million |
| Hasbro | Pawtucket, RI | Dec 24, 2026 | 587 | $285,000 | Fidelity | $157 million |
| Oracle | 3 places in California | Nov 13, 2026 | 441 | $357,000 | Fidelity | $153 million |
| Novartis | East Hanover, New Jersey | Oct 2, 2026 | 322 | $469,000 | Fidelity | $151 million |
| Samsung Electronics America | Englewood Cliffs, New Jersey | Sep 30, 2026 | 739 | $204,000 | Fidelity | $128 million |
| Oracle | Seattle, Washington | Nov 13, 2026 | 359 | $357,000 | Fidelity | $124 million |
| Microsoft | Redmond, Washington | Nov 21, 2026 | 277 | $436,000 | Fidelity | $115 million |
| General Motors | Eaton and Ingham counties, Michigan | Jan 14, 2027 | 350 | $294,000 | not stated | $103 million |
| Comcast | Philadelphia, Pennsylvania | Dec 31, 2026 | 634 | $160,000 | Fidelity | $101 million |
| Phillips 66 | 4 places in California | Dec 9, 2026 | 207 | $481,000 | Vanguard | $100 million |
| Bristol Myers Squibb | Princeton, New Jersey | Dec 17, 2026 | 265 | $387,000 | not stated | $95 million |
| Visa | 900 Metro Center Blvd, Foster City CA 94404 | Oct 1, 2026 | 320 | $295,000 | Fidelity | $93 million |

## By state

| State | Layoffs | Jobs | Estimated savings |
|---|---|---|---|
| CA | 435 | 16,949 | $2.2 billion |
| NJ | 40 | 6,115 | $975 million |
| WA | 32 | 4,742 | $777 million |
| IL | 29 | 6,996 | $530 million |
| NY | 30 | 2,588 | $351 million |
| OH | 19 | 2,814 | $322 million |
| VA | 26 | 2,179 | $301 million |
| MI | 19 | 2,642 | $258 million |
| NC | 16 | 2,478 | $203 million |
| FL | 28 | 2,320 | $197 million |
| PA | 21 | 2,086 | $184 million |
| RI | 2 | 590 | $157 million |
| MA | 13 | 1,641 | $157 million |
| GA | 18 | 2,118 | $150 million |
| TX | 24 | 2,101 | $145 million |

## The whole list as a spreadsheet or JSON

With the plan's size, the share of staff with an account, employer stock, the sponsor's EIN and the employer's website. Free for 30 days, no card, then part of the CSV & API Data Pass at $99 a month. Ask with the address of the person who will use it: a button comes to their inbox, and the list follows once they press it.

```
curl -X POST https://ailayoffs.org/api/v1/keys -H "Content-Type: application/json" -d '{"email":"YOU@COMPANY.COM","source":"wealth-advisors"}'
curl "https://ailayoffs.org/api/v1/layoffs-401k?state=TX&min_average=100000" -H "Authorization: Bearer THE_KEY"
```

By MCP: the tool query_layoffs_with_401k on https://ailayoffs.org/mcp gives the largest ones without a key, by state, metro area, record keeper, average account or employer stock.

More free files of US layoff notices: [the front page of this repository](../README.md).
