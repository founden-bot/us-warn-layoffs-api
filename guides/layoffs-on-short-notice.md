# Layoffs with less than 60 days' notice: a list for employment lawyers

[The whole list, by state and metro area](https://ailayoffs.org/data/employment-lawyers?utm_source=github&utm_medium=guide), is free by email for 30 days.

For employment lawyers and reporters. Large US employers usually owe people 60 days' notice of a layoff (WARN Act), and 90 in New York and New Jersey and for a closing in Maine. 66 layoffs of 50 people or more, of the last 90 days and ahead, came with at least 7 days less than that by the dates on the states' lists. Counted notice by notice, that is 14 in 100 (72 of 506). Updated daily.

Counting every notice whose two dates are less than 60 days apart gives 29 in 100 (335 of 1,144). That takes in layoffs of under 50 people, changed notices, notices dated after the layoff, and ones only a few days short, which can be the post.

Short notice proves no violation: the laws leave out some employers and layoffs, allow shorter notice for some causes, and an employer can pay people for the missing days. Quote the two dates, never a breach.

- **By the month of the notice:** Dec 2026 16, Nov 2026 18
- **Every layoff with its days of notice, by state and metro area:** free by email for 30 days, no card, then $99 a month: https://ailayoffs.org/data/employment-lawyers#list
- **The largest 5 of each state as a free CSV, no email:** https://ailayoffs.org/api/downloads/short-notice-layoffs-by-state.csv
- **Page to cite:** https://ailayoffs.org/data/employment-lawyers

## The largest

| Employer | Where | Jobs | Notice | Layoff | Days of notice |
|---|---|---|---|---|---|
| Boeing | Puget Sound, Washington | 835 | Dec 10, 2026 | Jan 22, 2027 | 43 |
| BEST Crowd Management | Birmingham, Alabama | 716 | Dec 8, 2026 | Jan 2, 2027 | 25 |
| Pacifica Hospital of the Valley | 9449 San Fernando Rd., Sun Valley CA 91352 | 714 | Dec 22, 2026 | Jan 7, 2027 | 16 |
| Empire Merchants North | 4 places in New York | 483 | Nov 30, 2026 | Dec 31, 2026 | 31 |
| National Frozen Foods | Moses Lake and Chehalis, Washington | 439 | Oct 2, 2026 | Nov 15, 2026 | 44 |
| Flock Safety | 3284 Northside Pkwy NW, Atlanta, Georgia | 391 | Dec 2, 2026 | Dec 2, 2026 | 0 |
| Randall Foods | 2 places in California | 317 | Nov 29, 2026 | Dec 2, 2026 | 3 |
| Texas Family Initiative | Dallas, Texas | 307 | Sep 8, 2026 | Oct 31, 2026 | 53 |
| Medline | Northfield, Illinois | 304 | Oct 30, 2026 | Nov 17, 2026 | 18 |
| eBay | 2025 Hamilton Ave, San Jose CA 95125 | 229 | Oct 21, 2026 | Oct 21, 2026 | 0 |
| Republic National Distributing Company | Jefferson County - Louisville, Kentucky | 206 | Oct 12, 2026 | Oct 16, 2026 | 4 |
| Woodhaven | Dayton/Montgomery, Ohio | 199 | Dec 23, 2026 | Dec 23, 2026 | 0 |
| Greenridge Farming | Pasco, Washington | 193 | Oct 2, 2026 | Nov 15, 2026 | 44 |
| Genera | Monroe County, Tennessee | 177 | Dec 8, 2026 | Dec 8, 2026 | 0 |
| Aramark | 5001 Washington Blvd. Halethorpe, MD 21227 | 174 | Oct 1, 2026 | Nov 1, 2026 | 31 |

## By state, estimated notices only

| State | Layoffs on short notice | Jobs |
|---|---|---|
| CA | 24 | 2,874 |
| WA | 11 | 2,256 |
| AL | 2 | 780 |
| TX | 4 | 612 |
| IL | 3 | 534 |
| NY | 4 | 483 |
| GA | 2 | 480 |
| OH | 3 | 426 |
| FL | 3 | 350 |
| TN | 2 | 252 |
| VA | 4 | 235 |
| KY | 1 | 206 |
| WI | 2 | 175 |
| MD | 1 | 174 |
| MN | 1 | 115 |

## Every layoff with its days of notice, as a spreadsheet or JSON

1,144 layoffs, long notice or short, with the employer's letter, its reason and whether there is a union where the state publishes the letter. Free for 30 days, no card, then part of the CSV & API Data Pass at $99 a month. Ask with the address of the person who will use it: a button comes to their inbox, and the list follows once they press it.

```
curl -X POST https://ailayoffs.org/api/v1/keys -H "Content-Type: application/json" -d '{"email":"YOU@COMPANY.COM","source":"employment-lawyers"}'
curl "https://ailayoffs.org/api/v1/days-of-notice?state=CA&short=true" -H "Authorization: Bearer THE_KEY"
```

By MCP: the tool query_short_notice_layoffs on https://ailayoffs.org/mcp gives the largest ones without a key, by state, metro area, days of notice, size or industry.

More free files of US layoff notices: [the front page of this repository](../README.md).
