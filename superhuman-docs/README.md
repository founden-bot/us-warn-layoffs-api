# AI Layoffs for Superhuman Docs (formerly Coda)

`pack.ts` is the whole add-on.

| What | Needs | Gives |
| --- | --- | --- |
| Formula `CompanyLayoffs(company)` | nothing | One company by name, website or stock ticker: US layoff notices on file, people, the newest, layoffs still ahead, announced job cuts, the page with the sources |
| Column format `Company Layoffs` | nothing | The same answer beside every company in a table |
| Table `LayoffsAhead` | an AI Layoffs key, free for 30 days: https://ailayoffs.org/data/key | Every US layoff filed in the last three months that has not started yet, by state and size |

Check it on your own computer:

```sh
npm install
npx shp validate pack.ts
npx shp execute pack.ts CompanyLayoffs "Intel" --fetch
npx shp auth pack.ts                       # paste a key once
npx shp execute pack.ts LayoffsAhead "OH,TX" 100 --fetch --maxRows 50
```

A notice is what the employer told its state. Few notices is no proof that nothing is coming: small layoffs need none.
