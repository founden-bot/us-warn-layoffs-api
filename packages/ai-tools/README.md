# @ailayoffs/ai-tools

Zero-dependency tool definitions and live executors for **OpenAI function calling / Agents SDK**, **Anthropic Claude Messages API**, **Vercel AI SDK**, and **LangChain/LangGraph**, powered by [AI Layoffs](https://ailayoffs.org).

Give any AI agent live read-only access (no API key required) to:
- **Daily US WARN Act layoff & facility closure notices** across **43 states and Washington DC** (`9,574+` filings since Jan 2025, including scheduled 2027 layoffs).
- **Source-cited AI Layoffs Register & live 0-100 Index** separating employer quotes from press claims.
- **50-State + DC Severance Runway Calculator** for displaced-worker advisors and HR copilots.

## Install

```bash
npm install @ailayoffs/ai-tools
```

## Quickstart: OpenAI & Anthropic Claude

```js
import { openAiTools, anthropicTools, executeTool } from "@ailayoffs/ai-tools";

// 1. Pass `openAiTools` to OpenAI chat.completions / responses API,
//    or `anthropicTools` to Anthropic messages.create({ tools: anthropicTools }).

// 2. When the model calls a tool, execute it in one line:
const result = await executeTool("search_warn_notices", { state: ["CA"], limit: 10 });
console.log(result);
```

## Direct Function Helpers

```js
import { searchWarnNotices, getCompanyAiLayoffs, getAiLayoffsIndex } from "@ailayoffs/ai-tools";

const index = await getAiLayoffsIndex();
const caNotices = await searchWarnNotices({ state: ["CA"], limit: 10 });
const verdict = await getCompanyAiLayoffs("Salesforce");
```

## Full Bulk CSV, REST API & Team Data Pass

For recruiting, outplacement, wealth-management (RIA), employment-law, and quant teams needing daily full CSV exports (`/api/licensed/warn-notices.csv`), 2019+ ticker-keyed WARN history, and 1,000-row REST API limits:
- **2027 WARN Data & API Comparison:** https://ailayoffs.org/data/compare
- **Self-Serve Plans ($99/mo Individual Data Pass, $249/mo 5-Seat Team Pass):** https://ailayoffs.org/pricing#pro-plans
- **Stdio MCP Server:** `npx -y @ailayoffs/mcp-server`
- **Terminal CLI:** `npx @ailayoffs/warn-cli`
- **Live RSS 2.0 Feed (Slack / Teams):** https://ailayoffs.org/warn-notices/feed.xml
- **Source & Python/R Quickstarts:** https://github.com/founden-bot/us-warn-layoffs-api

## Scheduled January / February 2027 WARN Wave (`get_upcoming_layoffs`)

```js
import { getUpcomingLayoffs } from "@ailayoffs/ai-tools";

const jan2027 = await getUpcomingLayoffs({ month: "2027-01", limit: 15 });
console.log(jan2027.totals, jan2027.notices);
```

- **Interactive Hugging Face Space:** https://huggingface.co/spaces/ailayoffs/us-warn-layoffs-tracker
- **Zenodo Q1 2027 Scheduled WARN Dataset (DOI):** https://doi.org/10.5281/zenodo.25416835
- **B2B CSV & API Data Pass ($99/mo Individual, $249/mo 5-Seat Team):** https://ailayoffs.org/pricing#pro-plans
