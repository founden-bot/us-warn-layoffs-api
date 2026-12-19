# @ailayoffs/warn-cli

Zero-dependency CLI and Node.js 18+ client for **US WARN Act layoff and facility closure notices** across **43 states and Washington DC** (9,574+ notices since Jan 2025, 7,146+ ticker-keyed public filings since 2019), plus the primary-source-cited **AI Layoffs Register** from [AI Layoffs](https://ailayoffs.org).

## Quickstart (Keyless)

```bash
# Live 0-100 AI job-loss index (JSON)
npx @ailayoffs/warn-cli index

# Search US WARN notices by employer, state, or city (JSON)
npx @ailayoffs/warn-cli search "california"

# Download the source-cited AI Layoffs Register CSV (CC BY 4.0)
npx @ailayoffs/warn-cli register > ai-layoffs-register.csv
```

## Full US WARN CSV & API Data Pass ($99/mo Individual, $249/mo 5-Seat Team)

With a self-serve **CSV & API Data Pass** (https://ailayoffs.org/pricing#pro-plans), export every 2025+ US WARN filing (listed and private employers) or the full 2019+ stock-ticker-keyed WARN file straight to CSV:

```bash
export AILAYOFFS_API_KEY="your_data_pass_key"

# Export California & New York notices affecting 50+ workers
npx @ailayoffs/warn-cli export-warn --state CA,NY --min-jobs 50 > warn-ca-ny.csv

# Export upcoming Q1 2027 permanent facility closures only
npx @ailayoffs/warn-cli export-warn --closure --upcoming > warn-closures.csv

# Daily incremental pull since a date
npx @ailayoffs/warn-cli export-warn --since 2026-12-15 > warn-recent.csv

# Export 2019+ stock-ticker-keyed WARN notices for quant event studies
npx @ailayoffs/warn-cli export-ticker > warn-by-ticker.csv
```

## Programmatic Usage (Node.js 18+)

```js
import { getIndex, searchWarn, exportWarnCsv } from "@ailayoffs/warn-cli";

const index = await getIndex();
const matches = await searchWarn("california");
const csv = await exportWarnCsv({
  apiKey: process.env.AILAYOFFS_API_KEY,
  state: "CA,TX",
  minJobs: 50,
});
```

## Links & Ecosystem

- **Source, Python/R Examples, AGENTS.md & SKILL.md:** https://github.com/founden-bot/us-warn-layoffs-api
- **2027 WARN Data & API Comparison:** https://ailayoffs.org/data/compare
- **January 2027 US WARN Layoff Wave Report:** https://ailayoffs.org/blog/january-2027-us-warn-layoff-wave-report
- **Plans ($99/mo Data Pass, $249/mo 5-Seat Team Pass, $29/mo Pro Alerts):** https://ailayoffs.org/pricing#pro-plans
- **OpenAPI 3.1 Spec & Keyless MCP Server:** https://ailayoffs.org/api/v1/openapi.json | https://ailayoffs.org/data#mcp
- **Live US WARN RSS 2.0 Feed (Slack / Teams / Feedly):** https://ailayoffs.org/warn-notices/feed.xml
- **Affected Workers (Free 50-State Severance & WARN Checker + $39 Audit):** https://ailayoffs.org/severance-check
