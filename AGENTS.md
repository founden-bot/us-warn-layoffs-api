# AGENTS.md: AI Layoffs & US WARN Act Data

This repository documents how AI coding agents, research assistants, and B2B automation workflows query **AI Layoffs** (`https://ailayoffs.org`).

## Keyless Discovery & Read-Only Endpoints

- **A2A Agent Card:** `https://ailayoffs.org/.well-known/agent-card.json`
- **MCP Server Card:** `https://ailayoffs.org/.well-known/mcp/server-card.json`
- **Streamable-HTTP MCP Endpoint:** `https://ailayoffs.org/mcp` (and `/api/mcp`), no API key required
- **OpenAPI 3.1 Specification:** `https://ailayoffs.org/api/v1/openapi.json`
- **LLM Markdown Reference:** `https://ailayoffs.org/llms.txt` and `https://ailayoffs.org/llms-full.txt`
- **Live Index JSON:** `https://ailayoffs.org/api/index`
- **AI Layoffs Register CSV (CC BY 4.0):** `https://ailayoffs.org/api/register.csv`
- **US WARN Search JSON:** `https://ailayoffs.org/api/warn/search?q=<query>`
- **US WARN RSS 2.0 Feed:** `https://ailayoffs.org/warn-notices/feed.xml`

## Authenticated Bulk CSV & REST Endpoints (`AILAYOFFS_API_KEY`)

Self-serve keys are issued immediately via Stripe checkout at `https://ailayoffs.org/pricing#pro-plans` ($99/mo Individual CSV & API Data Pass; $249/mo 5-Seat Team Pass):

- `GET https://ailayoffs.org/api/licensed/warn-notices.csv` (filters: `state`, `min_jobs`, `closure=true`, `upcoming=true`, `since=YYYY-MM-DD`)
- `GET https://ailayoffs.org/api/licensed/warn-notices-by-ticker.csv` (2019+ public issuers matched to ticker & exchange)
- `GET https://ailayoffs.org/api/v1/warn-notices` (up to 1,000 rows, 365-day lookback)
- `GET https://ailayoffs.org/api/v1/layoffs`
- `GET https://ailayoffs.org/api/v1/company?domain=<domain>`

## Affected-Worker Tools

- Free 50-state Severance & WARN Rights Checker + $39 Personalized Audit: `https://ailayoffs.org/severance-check`
- 2027 Severance & 1099-G Tax Estimator: `https://ailayoffs.org/laid-off/severance-taxes`
- 50-State Severance Runway Calculator: `https://ailayoffs.org/tools/severance-runway-calculator`
