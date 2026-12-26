# @ailayoffs/mcp-server

[![AI Layoffs MCP connector](https://glama.ai/mcp/connectors/org.ailayoffs/ai-layoffs/badges/score.svg)](https://glama.ai/mcp/connectors/org.ailayoffs/ai-layoffs)

Zero-dependency **Model Context Protocol (MCP)** server connecting **Claude Desktop, Claude Code, Cursor, Windsurf, Cline, and Zed** to [AI Layoffs](https://ailayoffs.org) (live daily US WARN Act filings across 45 states + DC, January/Q1 2027 restructuring wave, Recruiting/RevOps/S&P 500 feeds, and the source-cited AI Layoffs Register).

## Free Interactive vs. Keyed Data Pass Access

- **Free (no key required):** All 17 read-only tools work immediately up to 40 tool calls/hour (up to 50 WARN rows or 20 B2B feed rows per call).
- **Free 30-day evaluation key (`AILAYOFFS_API_KEY`):** Unthrottled evaluation calls, up to 100 WARN rows / 50 B2B feed rows per call. Request in one command:
  ```bash
  curl -X POST https://ailayoffs.org/api/v1/keys -H "Content-Type: application/json" -d '{"email":"you@company.com"}'
  ```
- **Self-serve CSV & API Data Pass ($99/mo individual, $249/mo 5-seat Team):** Unthrottled keyed MCP & REST API (`/api/v1/*`), up to 100 rows per MCP call (1,000 rows on REST), 200-company watchlists, unlocked employer WARN letter links and people-search strings, full 2025+ all-employers & 2019+ ticker-keyed WARN CSVs, and daily Pro email alerts. Activate by card at [https://ailayoffs.org/pricing#pro-plans](https://ailayoffs.org/pricing?from=npm-mcp#pro-plans).

## Included Tools (17 Read-Only)

- `search_warn_notices`: Search US WARN Act layoff and facility closure filings across 45 states and Washington DC by employer, state, city/county, date window, headcount, or closure flag.
- `get_upcoming_layoffs`: Scheduled future US WARN Act layoffs and closures by month (such as `2027-01` or `2027-02`) or next 90 days.
- `explore_layoff_sectors`: 2026-2027 WARN & AI-layoff rollup across 10 NAICS sectors (`tech`, `finance-banking`, `healthcare-pharma`, `manufacturing-auto`, `retail-consumer`, etc.).
- `query_recruiting_feed`: Structured Recruiting & Outplacement feed filtered by role family, US metro, headcount, and HR contact availability (keyed Data Pass unlocks WARN letter URLs and people-search queries).
- `query_revops_feed`: Domain-keyed B2B sales, RevOps, and Clay outbound signal feed (`ai_replacement`, `site_closure`, `warn_mass_layoff`).
- `query_earnings_watch`: S&P 500, listed ticker, and enterprise vendor-risk layoff watch across Q4/January earnings season.
- `check_company_list`: Batch-check up to 100 company names, stock tickers, or corporate web domains for WARN notices and AI-linked cuts.
- `search_layoffs_by_job_title`: Search exact affected job titles and SOC occupations read from employer WARN letters.
- `match_hiring_map`: Match a plain-words hiring need or company careers URL against upcoming WARN layoffs.
- `plan_layoff_notice`: Employer WARN compliance planner covering federal WARN and state mini-WARN notice windows (including California's 2027 AI statement).
- `get_company_ai_layoffs`: Check whether a company cut jobs because of AI alongside all US WARN notices on file.
- `search_ai_layoff_events`: Filter the source-cited AI Layoffs Register by company, sector, role, attribution tier, execution status, or date.
- `count_ai_job_losses`: Honest count of AI-attributed job losses alongside independent Challenger, Gray & Christmas totals.
- `get_ai_layoffs_index`: Live 0-100 AI job-loss pressure index reading with methodology citation.
- `calculate_severance_runway`: Post-layoff cash runway calculator with 50-state+DC unemployment caps and mini-WARN notice windows.
- `get_layoff_recovery_guide`: Structured checklists across 12 layoff-recovery topics (severance, COBRA vs ACA, 401(k), WARN, H-1B, RSUs).
- `get_2027_workforce_impact`: 2027 sector workforce impact and role-resilience hubs.

## Quick Setup (Claude Desktop / Cursor / Windsurf / Cline)

### Option A: Local stdio bridge (npx, optional Data Pass key)

```json
{
  "mcpServers": {
    "ai-layoffs": {
      "command": "npx",
      "args": ["-y", "@ailayoffs/mcp-server"],
      "env": {
        "AILAYOFFS_API_KEY": "optional-free-trial-or-data-pass-key"
      }
    }
  }
}
```

Omit `"env"` entirely for free keyless interactive use.

### Option B: Remote Streamable HTTP (Zero Install)

```json
{
  "mcpServers": {
    "ai-layoffs": {
      "url": "https://ailayoffs.org/mcp",
      "headers": {
        "Authorization": "Bearer optional-free-trial-or-data-pass-key"
      }
    }
  }
}
```

## Full Datasets, Feeds & Self-Serve B2B Access

- **2026-2027 WARN & AI-Layoffs Sector Explorer:** https://ailayoffs.org/data/sector-explorer
- **48-State WARN RSS/Atom Feeds, OPML & Embeds:** https://ailayoffs.org/data/feeds-and-embeds
- **Self-Serve CSV & API Data Pass ($99/mo individual, $249/mo Team):** https://ailayoffs.org/pricing#pro-plans
- **Free 30-Day Evaluation API & MCP Key:** https://ailayoffs.org/data/key?from=npm-mcp
- **OpenAPI 3.1 Spec:** https://ailayoffs.org/api/v1/openapi.json
- **GitHub Starter Kit & Docs:** https://github.com/founden-bot/us-warn-layoffs-api
