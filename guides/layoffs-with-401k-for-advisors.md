# 401(k) rollover prospecting: US layoffs with the employer's 401(k), for financial advisors

[The whole list, by state and metro area](https://ailayoffs.org/data/wealth-advisors?utm_source=github&utm_medium=guide), is free by email for 30 days.

As of 2027-01-02, 907 notices cover jobs ending in the last 90 days or later and match a retirement plan sponsor. About $5.4 billion in estimated savings across 685 notices and 52,429 jobs. We withheld estimates for 222 notices. Updated daily.

For a single plan, we subtract non-active participants from everyone with a balance, assuming each non-active participant has one. We divide the result by active participants, then multiply by jobs at the site and net plan assets per participant with a balance. We round only the final dollar amount. Actual balances and rollover decisions are unknown.
Only estimated rows contribute to rankings and totals. Blank amounts mean multiple plans (multiple_plans), different reporting dates (mixed_years), unusable counts (participant_counts), or more jobs across the full list than active participants (jobs_exceed_active).

- **The whole list, by state, metro area and record keeper:** free by email for 30 days, no card, then $99 a month: https://ailayoffs.org/data/wealth-advisors#list
- **The largest 5 of each state as a free CSV, no email:** https://ailayoffs.org/api/downloads/layoffs-401k-by-state.csv
- **Page to cite:** https://ailayoffs.org/data/wealth-advisors

## The largest by estimate

| Employer | Where | Next or latest day | Jobs | Average account | Record keeper | Estimated savings | Sponsor EIN | Form 5500 plan | Year end |
|---|---|---|---|---|---|---|---|---|---|
| Boeing | Puget Sound, Washington | Jan 22, 2027 | 835 | $389,000 | not stated | $318 million | 910425694 | 002 | 2025-12-31 |
| Weil, Gotshal & Manges | New York, New York | Feb 4, 2027 | 888 | $327,000 | Fidelity | $262 million | 131456110 | 006 | 2025-12-31 |
| Qualcomm | 10 places in California | Jan 12, 2027 | 517 | $499,000 | Fidelity | $247 million | 953685934 | 001 | 2025-12-31 |
| Hasbro | Pawtucket, RI | Dec 24, 2026 | 587 | $285,000 | Fidelity | $157 million | 050155090 | 004 | 2025-12-31 |
| Oracle | 3 places in California | Nov 13, 2026 | 441 | $357,000 | Fidelity | $153 million | 542185193 | 001 | 2025-12-31 |
| Oracle | Seattle, Washington | Nov 13, 2026 | 359 | $357,000 | Fidelity | $124 million | 542185193 | 001 | 2025-12-31 |
| Microsoft | Redmond, Washington | Nov 21, 2026 | 277 | $436,000 | Fidelity | $115 million | 911144442 | 001 | 2025-12-31 |
| Vistra | 3 places in Illinois | Oct 5, 2027 | 304 | $282,000 | Fid Inst Ops | $84 million | 364833461 | 001 | 2025-12-31 |
| Broadcom | 2 places in California | Feb 12, 2027 | 184 | $432,000 | Charles Schwab | $79 million | 203387670 | 001 | 2025-12-31 |
| Phillips 66 | 4 places in California | Dec 9, 2026 | 163 | $481,000 | Vanguard | $77 million | 371652702 | 002 | 2025-12-31 |
| Tyson Foods | Hillsdale, Illinois | Oct 12, 2026 | 2,495 | $67,000 | Fidelity | $76 million | 710225165 | 004 | 2025-12-31 |
| Bechtel | Reston VA | Nov 16, 2026 | 200 | $417,000 | Empower | $76 million | 800848899 | 001 | 2025-12-31 |
| Thermo Fisher Scientific | Asheville, North Carolina | Mar 31, 2028 | 423 | $171,000 | Fidelity | $69 million | 042209186 | 001 | 2025-12-31 |
| Novo Nordisk | Plainsboro, New Jersey | Feb 17, 2027 | 323 | $209,000 | Charles Schwab | $67 million | 061061602 | 001 | 2025-12-31 |
| Cisco | 2 places in California | Jan 19, 2027 | 182 | $374,000 | Fidelity | $67 million | 770059951 | 001 | 2025-12-31 |

## By state, estimated notices only

| State | Layoffs | Jobs | Estimated savings |
|---|---|---|---|
| CA | 268 | 12,125 | $1.7 billion |
| WA | 21 | 3,075 | $645 million |
| IL | 22 | 5,931 | $409 million |
| NJ | 27 | 3,690 | $374 million |
| NY | 24 | 1,666 | $286 million |
| VA | 23 | 1,829 | $227 million |
| NC | 17 | 2,505 | $213 million |
| RI | 2 | 590 | $157 million |
| MA | 13 | 1,641 | $157 million |
| MD | 25 | 1,738 | $116 million |
| KY | 12 | 1,555 | $109 million |
| GA | 14 | 1,577 | $95 million |
| LA | 8 | 1,009 | $81 million |
| FL | 21 | 1,321 | $78 million |
| TX | 18 | 1,482 | $75 million |

## The whole list as a spreadsheet or JSON

With plan assets, participants, employer stock, the sponsor’s EIN, Form 5500 filing IDs and a reason for each withheld estimate. Free for 30 days, no card, then part of the CSV & API Data Pass at $99 a month. Ask with the address of the person who will use it: a button comes to their inbox, and the list follows once they press it.

```
curl -X POST https://ailayoffs.org/api/v1/keys -H "Content-Type: application/json" -d '{"email":"YOU@COMPANY.COM","source":"wealth-advisors"}'
curl "https://ailayoffs.org/api/v1/layoffs-401k?state=TX&min_average=100000" -H "Authorization: Bearer THE_KEY"
```

By MCP: the tool query_layoffs_with_401k on https://ailayoffs.org/mcp gives the largest ones without a key, by state, metro area, record keeper, average account or employer stock.

More free files of US layoff notices: [the front page of this repository](../README.md).
