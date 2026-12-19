# @ailayoffs/mcp-server

[![AI Layoffs MCP connector](https://glama.ai/mcp/connectors/org.ailayoffs/ai-layoffs/badges/score.svg)](https://glama.ai/mcp/connectors/org.ailayoffs/ai-layoffs)

Zero-dependency **Model Context Protocol (MCP)** server connecting **Claude Desktop, Claude Code, Cursor, Windsurf, Cline, and Zed** to [AI Layoffs](https://ailayoffs.org) (keyless, read-only, Grade A rated on Glama).

## Included Tools (8 Read-Only, No API Key Required)

- `search_warn_notices`: Search daily US WARN Act layoff and facility closure filings across **43 states and Washington DC** (`9,574+` notices since Jan 2025, including the January 2027 wave).
- `get_company_ai_layoffs`: Check whether a specific company cut jobs because of AI, with employer quotes and primary sources.
- `search_ai_layoff_events`: Filter the source-cited AI layoffs register by company, sector, role, attribution tier, execution status, or date.
- `count_ai_job_losses`: Honest count of AI-attributed job losses alongside independent Challenger, Gray & Christmas totals.
- `get_ai_layoffs_index`: Live 0-100 AI job-loss pressure index reading with methodology citation.
- `calculate_severance_runway`: Compute post-layoff cash runway with 50-state + DC unemployment caps.
- `get_layoff_recovery_guide`: Structured layoff recovery guides (severance negotiation, COBRA vs ACA, 401(k) rollovers, WARN rights, H-1B).
- `get_2027_workforce_impact`: 2027 AI workforce impact and role-resilience hubs.

## Install

### Claude Desktop / Cursor / Windsurf / Cline (stdio via `npx`)

```json
{
  "mcpServers": {
    "ai-layoffs": {
      "command": "npx",
      "args": ["-y", "@ailayoffs/mcp-server"]
    }
  }
}
```

### Claude Code (direct Streamable HTTP)

```bash
claude mcp add --transport http ai-layoffs https://ailayoffs.org/mcp
```

## Full Bulk CSV, REST API & Team Plans

For teams needing daily bulk exports into Excel, Google Sheets, CRM, or Python/R:
- **2027 WARN Data & API Comparison:** https://ailayoffs.org/data/compare
- **CSV & API Data Pass ($99/mo Individual, $249/mo 5-Seat Team):** https://ailayoffs.org/pricing#pro-plans
- **Zero-Dependency CLI (`@ailayoffs/warn-cli`):** https://www.npmjs.com/package/@ailayoffs/warn-cli
- **Live US WARN RSS 2.0 Feed (Slack / Teams):** https://ailayoffs.org/warn-notices/feed.xml
- **Source & Examples:** https://github.com/founden-bot/us-warn-layoffs-api
