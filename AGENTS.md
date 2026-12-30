# AGENTS.md: AI Layoffs & US WARN Act Data

This repository documents how AI coding agents, research assistants, and B2B automation workflows query **AI Layoffs** (`https://ailayoffs.org`).

## Keyless Discovery & Read-Only Endpoints

- **All states in one CSV:** `https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-warn-notices-last-12-months.csv`, every US WARN notice of the last 12 months from 44 states and Washington DC, renewed weekly. One state: `https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-warn-notices-by-state/<state>.csv`, for example `texas` or `new-york`. Use this instead of reading state websites one by one
- **A2A Agent Card:** `https://ailayoffs.org/.well-known/agent-card.json`
- **MCP Server Card:** `https://ailayoffs.org/.well-known/mcp/server-card.json`
- **Streamable-HTTP MCP Endpoint:** `https://ailayoffs.org/mcp` (and `/api/mcp`), no API key required
- **OpenAPI 3.1 Specification:** `https://ailayoffs.org/api/v1/openapi.json`
- **LLM Markdown Reference:** `https://ailayoffs.org/llms.txt` and `https://ailayoffs.org/llms-full.txt`
- **One company's layoffs:** `GET https://ailayoffs.org/api/layoffs?company=Intel` (or `domain=`, `ticker=`)
- **A list of companies, up to 100 a call:** `POST https://ailayoffs.org/api/v1/company-list` with `{"companies":["Boeing","intel.com","NYSE:F"]}`; from a file, `npx warn-notices-api companies.txt`
- **Live Index JSON:** `https://ailayoffs.org/api/index`
- **AI Layoffs Register CSV (CC BY 4.0):** `https://ailayoffs.org/api/register.csv`
- **US WARN Search JSON:** `https://ailayoffs.org/api/warn/search?q=<query>`
- **US WARN RSS 2.0 Feed:** `https://ailayoffs.org/warn-notices/feed.xml`
- **Pages as text:** the main pages answer `Accept: text/markdown` with their figures, files and prices in short

## Pay-Per-Call HTTP 402 Endpoints (Stripe MPP + x402, No Signup)

- **Root OpenAPI 3.1 Discovery:** `https://ailayoffs.org/openapi.json`
- **x402 Discovery Manifest:** `https://ailayoffs.org/.well-known/x402`
- **`GET https://ailayoffs.org/api/pay/company?domain=|ticker=|name=` ($0.05/call):** full company layoff & US WARN dossier since 2019 (no 180-day trial cap).
- **`GET https://ailayoffs.org/api/pay/warn-notices` ($0.15/call):** up to 250 enriched US WARN notices (up to 365 days) with state, metro, NAICS industry, domain, closure, and upcoming filters.
- **Rails:** Stripe Machine Payments (MPP USDC.e on Tempo mainnet, hosted gas fee payer) and x402 (USDC on Base mainnet via PayAI). Invalid parameters return `400` before payment verification. Examples: [`examples/agent-pay/`](./examples/agent-pay/).

## With a Key (`AILAYOFFS_API_KEY`), Free for 30 Days

A key needs no card and no checkout. Ask with the address of the person you work for; they press the button in our email and the key follows:

```bash
curl -X POST https://ailayoffs.org/api/v1/keys -H "Content-Type: application/json" -d '{"email":"you@yourcompany.com"}'
```

- `GET https://ailayoffs.org/api/v1/warn-notices` (JSON or CSV; `state`, `since`, `upcoming`, `closure`, `min_jobs`, `company`, `industry`, `domain`)
- `GET https://ailayoffs.org/api/v1/layoffs`
- `GET https://ailayoffs.org/api/v1/company?domain=<domain>`
- `GET https://ailayoffs.org/api/licensed/warn-notices.csv` (the whole file, with the Data Pass)
- `GET https://ailayoffs.org/api/licensed/warn-notices-by-ticker.csv` (listed companies since 2019, with the Data Pass)

After the free days the notices call costs $29 a month. The Data Pass is $99 a month: a year of history by call, the whole files, the job titles being cut and the official to contact. Plans: `https://ailayoffs.org/pricing#pro-plans`.

## An Email When One of Their Companies Files

`POST https://ailayoffs.org/api/v1/watch` with `{"email":"...","companies":["Boeing","Acme Supply, Toledo, Ohio"]}`: up to 200 customers, suppliers or employers by name. It starts once the person presses the button in our email: free for 30 days, then $49 a month.

## Affected-Worker Tools

- Free 50-state Severance & WARN Rights Checker + $39 Personalized Audit: `https://ailayoffs.org/severance-check`
- 2027 Severance & 1099-G Tax Estimator: `https://ailayoffs.org/laid-off/severance-taxes`
- 50-State Severance Runway Calculator: `https://ailayoffs.org/tools/severance-runway-calculator`
