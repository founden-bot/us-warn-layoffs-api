# Pay-Per-Call AI Agent API (Stripe MPP + x402)

AI agents that cannot sign up, verify an email, or enter a credit card can call AI Layoffs' full WARN and company layoff endpoints per request using HTTP `402 Payment Required`:

- **Discovery document:** `https://ailayoffs.org/openapi.json` (OpenAPI 3.1 with `x-payment-info` for `mppx`, `mpp.dev`, `x402scan`, `MPPScan`, and `@agentcash/discovery`)
- **Rails accepted on every paid endpoint:**
  - **Stripe Machine Payments (MPP):** USDC.e (`0x20C000000000000000000000b9537d11c60E8b50`) on Tempo mainnet (chain `4217`), with hosted gas fee payer enabled
  - **x402:** USDC (`0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`) on Base mainnet (chain `8453`) via PayAI facilitator

## Endpoints & Prices

| Endpoint | Price | What it returns |
| --- | --- | --- |
| `GET https://ailayoffs.org/api/pay/company?domain=\|ticker=\|name=` | **$0.05 / call** | Complete company layoff dossier: all US WARN notices since 2019 (no 180-day trial cap), global job cuts graded for AI attribution, employer AI statements, stock tickers, and domains. |
| `GET https://ailayoffs.org/api/pay/warn-notices` | **$0.15 / call** | Up to 250 enriched US WARN layoff and plant-closure notices (up to 365 days history), filterable by `state`, `metro`, `company`, `domain`, `industry` (NAICS 2022), `min_jobs`, `closure`, `upcoming`, `since`, and `cursor`. |

Invalid query parameters return `400` before payment is verified, so malformed requests are never charged.

## When to Use Free vs. Pay-Per-Call vs. Data Pass

- **Free (no key):** `GET /api/layoffs?company=Intel` and `POST /api/v1/company-list` for summary counts.
- **Pay-per-call ($0.05 / $0.15):** Occasional agent lookups, autonomous workflows with a stablecoin wallet, zero signup.
- **Data Pass ($99/mo or $249/mo 5-seat team):** High-volume daily polling, full CSV exports (`/api/licensed/warn-notices.csv`, `/api/licensed/warn-notices-by-ticker.csv`), job titles, and employer contacts. Start with a free 30-day API key at `https://ailayoffs.org/data/key` or subscribe at `https://ailayoffs.org/pricing#pro-plans`.

## Examples

### 1. Inspect the live 402 challenge and OpenAPI spec (no wallet needed)

```bash
node mpp_tempo_client.mjs --dry-run
```

### 2. Call with Stripe MPP (Tempo USDC.e) in Node.js

```bash
npm install mppx viem
export TEMPO_PRIVATE_KEY="0x..."
node mpp_tempo_client.mjs --ticker AMZN
```

### 3. Inspect x402 (Base USDC) challenge headers in Python

```bash
python3 x402_base_client.py --state CA,NY --upcoming
```
