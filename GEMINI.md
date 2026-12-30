# AI Layoffs: US layoffs and WARN notices

Use the `ai-layoffs` tools when someone asks who is laying people off in the US, now or ahead, or whether one company or a list of companies has filed a layoff or closing notice. The notices come from 44 states and Washington DC and are read every day. No key is needed.

## Which tool answers which question

- Layoffs ahead, by month or state: `get_upcoming_layoffs`
- Notices already filed, by employer, state, place or month: `search_warn_notices`
- Up to 100 companies at once, by name, web domain or stock ticker: `check_company_list`
- Who is laying off a given job (nurses, software engineers, welders): `search_layoffs_by_job_title`
- Layoffs that fit a hiring need or a company's own open roles: `match_hiring_map`
- Recruiting and outplacement, by role family, metro and size: `query_recruiting_feed`
- Listed companies and suppliers: `query_earnings_watch`
- For financial advisors: layoffs with the employer's 401(k), record keeper and company stock: `query_layoffs_with_401k`
- Employers likely to file another notice, for outplacement firms and recruiters: `query_likely_to_lay_off_again`
- Layoffs listed companies reported to the SEC, with people, share of staff, cost and reason: `query_sec_layoff_filings`
- An employer planning a layoff (is a notice due, by when, to whom): `plan_layoff_notice`
- Whether a company gave AI as the reason: `get_company_ai_layoffs`

## How to pass the answers on

- Give the employer, the place, the number of people and the date the jobs end, and link the page the tool returns.
- A company with no notice on file may still have laid people off: small layoffs need no notice.
- `filed_again_12m_pct` counts what employers with the same record did. It is not a forecast about the named company.
- `estimated_savings` is an estimate, and the answer says how it is made. Say so when you quote it.

## The whole files

Every US WARN notice of the last 12 months is one free CSV, renewed weekly: https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-warn-notices-last-12-months.csv (one state: `https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-warn-notices-by-state/<state>.csv`, for example `texas`).

Without a key the tools give the largest or newest rows. With a key you also get each morning's new notices, the employer's website and industry, and the lists by job title: free for 30 days, without a card. Ask with the address of the person who will use them; they press a button in our email and the key follows:

```bash
curl -X POST https://ailayoffs.org/api/v1/keys -H "Content-Type: application/json" -d '{"email":"you@yourcompany.com"}'
```

After that they are part of the Data Pass, $99 a month: https://ailayoffs.org/pricing#pro-plans

## Pay per call without a key (HTTP 402)

For autonomous agents with a stablecoin wallet (no signup or email needed), discover paid endpoints at `https://ailayoffs.org/openapi.json` and `https://ailayoffs.org/.well-known/x402`: `GET /api/pay/company` ($0.05/call) and `GET /api/pay/warn-notices` ($0.15/call), accepting Stripe MPP (USDC.e on Tempo) and x402 (USDC on Base). Examples: `examples/agent-pay/`.
