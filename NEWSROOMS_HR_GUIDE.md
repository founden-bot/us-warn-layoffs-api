# AI Layoffs & US WARN Data Guide for Newsrooms, HR & Recruiting Teams

Structured, source-cited US WARN Act layoff notices (47 states + DC, updated daily) and AI-attributed corporate job cuts (2023 to present) from [AI Layoffs](https://ailayoffs.org).

## 1. Free Newsroom Republication, RSS/Atom & OPML Feeds (No Key Required)

Newsrooms, trade reporters, and local outlets may republish stories, tables, and embeds free with attribution and a link to [AI Layoffs](https://ailayoffs.org/layoff-news/how-we-report#newsrooms).

- **Daily US WARN Layoff Stories (25+ workers):** https://ailayoffs.org/layoff-news
- **Full-Text Newsroom RSS:** `https://ailayoffs.org/layoff-news/feed.xml` (filter by state: `?state=CA`, or listed tickers: `?listed=1`)
- **All-States WARN RSS 2.0 / Atom 1.0 Feed:** `https://ailayoffs.org/warn-notices/feed.xml` (`?format=atom`, `?closures=1`, `?state=NY`)
- **One-Click All-States OPML Bundle (Feedly, Slack, Teams, Zapier):** https://ailayoffs.org/warn-notices/feeds.opml
- **Zero-Script Embeddable 2027 WARN Tracker:** https://ailayoffs.org/embed/warn-2027 (builder: https://ailayoffs.org/data/feeds-and-embeds)
- **Live 2027 WARN Wave Brief (Markdown & JSON):** https://ailayoffs.org/api/briefs/2027-warn-wave
- **January 2027 Worked Teardown Report (RPubs HTML, as of Jan 2, 2027):** https://rpubs.com/ailayoffs/january-2027-us-warn-ai-layoffs-teardown
- **Runnable January 2027 Teardown Notebook (Google Colab):** https://colab.research.google.com/github/founden-bot/us-warn-layoffs-api/blob/main/notebooks/january-2027-warn-ai-layoffs-teardown.ipynb
- **January 2027 US WARN Layoff Wave Report:** https://ailayoffs.org/blog/january-2027-us-warn-layoff-wave-report

## 2. Recruiting, Outplacement & HR Teams (Role Family, Metro & Employer HR Contacts)

- **Recruiting & Outplacement Layoff Feed:** https://ailayoffs.org/data/recruiters (free 25-row filtered CSV: `https://ailayoffs.org/api/recruiting-feed?format=csv`)
- **2026-2027 WARN & AI-Layoffs 10-Sector Explorer:** https://ailayoffs.org/data/sector-explorer (free 25-row CSV: `https://ailayoffs.org/api/sector-explorer?format=csv`)
- **Employer HR Contacts from State WARN Letters:** https://ailayoffs.org/data/outplacement-and-recruiting
- **Hiring Map (Match Your Careers Page to Active WARN Layoffs):** https://ailayoffs.org/data/hiring-map
- **B2B RevOps & Outbound Signal Feed (Clay & CRM):** https://ailayoffs.org/data/revops
- **S&P 500, Earnings Season & Vendor-Risk Watch:** https://ailayoffs.org/data/earnings-watch

## 3. Instant Free 30-Day API & Keyed MCP Key (No Card)

Request a free 30-day API and keyed MCP key with one command (confirmed by email):

```bash
curl -X POST https://ailayoffs.org/api/v1/keys   -H "Content-Type: application/json"   -d '{"email":"you@company.com","source":"github-newsrooms-hr"}'
```

Or use the web form: https://ailayoffs.org/data/key

### Keyed MCP Server v1.5.0 (Claude, ChatGPT, Cursor, Windsurf, Coding Agents)

- **Remote Streamable HTTP Endpoint:** `https://ailayoffs.org/mcp` (alias `/api/mcp`)
- **Free Interactive Tier:** 40 tool calls/hour unauthenticated
- **Keyed Tier (`Authorization: Bearer YOUR_KEY`):** unthrottled programmatic access, up to 100 rows/call on WARN & B2B tools, 200-company watchlists, and unlocked employer HR WARN letter links
- **Stdio Bridge:** `AILAYOFFS_API_KEY=YOUR_KEY npx -y @ailayoffs/mcp-server`

### Self-Serve Production Plans (Instant Stripe Activation)

- **Instant Full 2025+ US WARN CSV (One-Time, 9,687 notices / 798,032 workers across 47 states + DC, 50-row free sample):** $49 once - https://ailayoffs.org/warn-notices/download?utm_source=github&utm_medium=guide&utm_campaign=jan2027-teardown
- **Pro Live Layoff & WARN Alerts:** $29/mo (14-day free trial) - https://ailayoffs.org/layoff-alerts
- **Company & Vendor Watch (up to 1,000 companies):** $49/mo (30-day free trial) - https://ailayoffs.org/customer-watch
- **CSV & API Data Pass:** $99/mo individual or $249/mo for 5 team seats (all 2025+ WARN CSVs, 2019+ ticker WARN CSV, full `/api/v1/*` REST API, keyed MCP, and daily alerts) - https://ailayoffs.org/pricing#pro-plans
