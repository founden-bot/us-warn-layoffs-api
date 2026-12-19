# @ailayoffs/mcp-server

[![AI Layoffs MCP connector](https://glama.ai/mcp/connectors/org.ailayoffs/ai-layoffs/badges/score.svg)](https://glama.ai/mcp/connectors/org.ailayoffs/ai-layoffs)

Zero-dependency **Model Context Protocol (MCP)** server connecting **Claude Desktop, Claude Code, Cursor, Windsurf, Cline, and Zed** to [AI Layoffs](https://ailayoffs.org) (keyless, read-only, Grade A rated on Glama).

## Included Tools (9 Read-Only, No API Key Required)

- `get_upcoming_layoffs`: Scheduled future US WARN Act layoffs and facility closures by effective month (e.g. January 2027: 160 notices / 14,902 jobs; February 2027: 74 notices / 7,315 jobs) or next 90 days.
- `search_warn_notices`: Search daily US WARN Act layoff and facility closure filings across **43 states and Washington DC** (9,574+ notices since Jan 2025).
- `get_company_ai_layoffs`: Check whether a specific company cut jobs because of AI, with employer quotes and primary sources.
- `search_ai_layoff_events`: Filter the source-cited AI layoffs register by company, sector, role, attribution tier, execution status, or date.
- `count_ai_job_losses`: Honest count of AI-attributed job losses alongside independent Challenger, Gray & Christmas totals.
- `get_ai_layoffs_index`: Live 0-100 AI job-loss pressure index reading with methodology citation.
- `calculate_severance_runway`: Compute post-layoff cash runway with 50-state+DC unemployment caps and mini-WARN windows.
- `get_layoff_recovery_guide`: Structured checklists across 12 layoff-recovery topics (severance, COBRA vs ACA, 401(k), WARN, H-1B, RSUs).
- `get_2027_workforce_impact`: Q1 2027 corporate restructuring and role-resilience hubs across 8 sectors.

## Quick Setup (Claude Desktop / Cursor / Windsurf / Cline)

### Option A: Local stdio bridge (npx)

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

### Option B: Remote Streamable HTTP (Zero Install)

```json
{
  "mcpServers": {
    "ai-layoffs": {
      "url": "https://ailayoffs.org/mcp"
    }
  }
}
```

## Full Datasets, Interactive Explorer & B2B API

- **Interactive Hugging Face Space:** https://huggingface.co/spaces/ailayoffs/us-warn-layoffs-tracker
- **Zenodo Q1 2027 Scheduled WARN Dataset (CC BY 4.0):** https://doi.org/10.5281/zenodo.25416835
- **January 2027 US WARN Wave Report:** https://ailayoffs.org/blog/january-2027-us-warn-layoff-wave-report
- **WARN Data & API Comparison:** https://ailayoffs.org/data/compare
- **B2B CSV & API Data Pass ($99/mo Individual, $249/mo 5-Seat Team):** https://ailayoffs.org/pricing#pro-plans
- **Free Severance & WARN Rights Checker ($39 Personalized Audit):** https://ailayoffs.org/severance-check
- **GitHub Hub & Quickstarts:** https://github.com/founden-bot/us-warn-layoffs-api
