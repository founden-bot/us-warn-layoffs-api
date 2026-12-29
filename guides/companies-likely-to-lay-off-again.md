# Companies likely to have more layoffs in 2027, by their record of WARN notices

For outplacement firms, recruiters and suppliers who hear of a layoff too late. [The whole list](https://ailayoffs.org/data/likely-to-lay-off-again?utm_source=github&utm_medium=guide), free by email for 30 days.

199 employers today have a record of WARN notices after which at least 40 in 100 employers filed again within a year (all employers with a recent notice: 16 in 100). Counted from every US WARN notice on record, 2022 to 2025, and updated daily.

The share is what all employers with the same record did. It is not a forecast about one company, and it should not be quoted as one.

- **Page to cite:** https://ailayoffs.org/data/likely-to-lay-off-again

| Employer | Last round | Workers in it | Rounds in 12 months | Years with a notice since 2020 | Same record: filed again within a year |
|---|---|---|---|---|---|
| Sodexo | Oct 22, 2026 | 440 | 6 | 2020, 2021, 2022, 2023, 2024, 2025, 2026 | 84 in 100 |
| Amazon | Nov 2, 2026 | 189 | 6 | 2022, 2023, 2024, 2025, 2026 | 84 in 100 |
| FedEx | Nov 30, 2026 | 693 | 5 | 2023, 2024, 2025, 2026 | 84 in 100 |
| Wells Fargo | Oct 28, 2026 | 200 | 5 | 2020, 2021, 2022, 2023, 2024, 2025, 2026 | 84 in 100 |
| JPMorganChase | Oct 30, 2026 | 91 | 5 | 2023, 2024, 2025, 2026 | 84 in 100 |
| City National Bank | Nov 3, 2026 | 22 | 5 | 2023, 2024, 2025, 2026 | 84 in 100 |
| Aramark | Sep 16, 2026 | 243 | 4 | 2020, 2021, 2022, 2023, 2024, 2025, 2026 | 84 in 100 |
| Amentum | Nov 19, 2026 | 204 | 4 | 2020, 2021, 2022, 2023, 2024, 2025, 2026 | 84 in 100 |
| GDIT | Oct 30, 2026 | 153 | 4 | 2021, 2023, 2025, 2026 | 84 in 100 |
| Prudential Financial | Sep 30, 2026 | 125 | 4 | 2023, 2024, 2025, 2026 | 84 in 100 |
| CJ Logistics America | Aug 17, 2026 | 113 | 4 | 2021, 2022, 2023, 2024, 2025, 2026 | 84 in 100 |
| GEODIS | Sep 23, 2026 | 99 | 4 | 2021, 2022, 2023, 2024, 2025, 2026 | 84 in 100 |
| Ryder | Nov 10, 2026 | 83 | 4 | 2020, 2021, 2022, 2023, 2024, 2025, 2026 | 84 in 100 |
| Vons | Oct 30, 2026 | 78 | 4 | 2021, 2022, 2023, 2024, 2025, 2026 | 84 in 100 |
| Blue Shield of California | Nov 6, 2026 | 54 | 4 | 2022, 2023, 2024, 2025, 2026 | 84 in 100 |

## All 199 as a spreadsheet or JSON

With website, industry, states and, where the state publishes the letter, the job of the company official it names. Free for 30 days, no card, then part of the CSV & API Data Pass at $99 a month. Ask with the address of the person who will use it: a button comes to their inbox, and the list follows once they press it.

```
curl -X POST https://ailayoffs.org/api/v1/keys -H "Content-Type: application/json" -d '{"email":"YOU@COMPANY.COM","source":"likely-again"}'
curl "https://ailayoffs.org/api/v1/likely-to-lay-off-again?state=NJ&min_jobs=100" -H "Authorization: Bearer THE_KEY"
```

More free files of US layoff notices: [the front page of this repository](../README.md).
