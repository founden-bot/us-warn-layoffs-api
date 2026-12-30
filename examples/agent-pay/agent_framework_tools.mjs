/**
 * Drop-in tool definitions for OpenAI Agents SDK, Vercel AI SDK, Anthropic Tool Use,
 * and custom Node.js agents querying AI Layoffs (https://ailayoffs.org).
 *
 * Combines:
 *  1. Free keyless summary lookup (GET /api/layoffs, POST /api/v1/company-list)
 *  2. Pay-per-call HTTP 402 full WARN dossier ($0.05) and filtered feed ($0.15)
 *     via Stripe Machine Payments (MPP USDC.e on Tempo) or x402 (USDC on Base)
 *  3. High-volume CSV & API Data Pass ($99/mo, Bearer AILAYOFFS_API_KEY)
 */

const BASE_URL = "https://ailayoffs.org";

export const AI_LAYOFFS_TOOL_SCHEMAS = [
  {
    name: "lookup_company_layoffs_free",
    description:
      "Free keyless lookup of a company's US WARN notice count, total affected workers, upcoming layoffs, and recent AI-linked job cuts.",
    parameters: {
      type: "object",
      properties: {
        company: { type: "string", description: "Company name (e.g. Intel)" },
        domain: { type: "string", description: "Company web domain (e.g. salesforce.com)" },
        ticker: { type: "string", description: "Stock ticker symbol (e.g. AMZN)" },
      },
    },
  },
  {
    name: "get_full_company_warn_dossier_paid",
    description:
      "Pay-per-call ($0.05 via Stripe MPP on Tempo or x402 on Base, no API key) complete company layoff dossier: all US WARN notices since 2019, global job cuts graded for AI attribution, direct employer statements, tickers, and domains.",
    parameters: {
      type: "object",
      properties: {
        domain: { type: "string", description: "Company web domain (e.g. salesforce.com)" },
        ticker: { type: "string", description: "Stock ticker symbol (e.g. CRM)" },
        name: { type: "string", description: "Company or employer name (e.g. Amazon)" },
        limit: { type: "integer", minimum: 1, maximum: 10000 },
      },
    },
  },
  {
    name: "query_us_warn_notices_paid",
    description:
      "Pay-per-call ($0.15 via Stripe MPP on Tempo or x402 on Base, no API key) filtered US WARN Act notices across 44 states + DC (up to 250 notices, 365 days history).",
    parameters: {
      type: "object",
      properties: {
        state: { type: "string", description: "Comma-separated two-letter US state codes (e.g. CA,NY,TX)" },
        metro: { type: "string", description: "US metro slug (e.g. sf-bay-area, new-york)" },
        industry: { type: "string", description: "Comma-separated NAICS 2022 sector/subsector codes (e.g. 52,541)" },
        domain: { type: "string", description: "Comma-separated company domains" },
        min_jobs: { type: "integer", minimum: 0 },
        closure: { type: "boolean", description: "Set true for facility/site closures only" },
        upcoming: { type: "boolean", description: "Set true for layoffs with future effective dates" },
        limit: { type: "integer", minimum: 1, maximum: 250 },
      },
    },
  },
];

export async function lookupCompanyLayoffsFree({ company, domain, ticker }) {
  const params = new URLSearchParams();
  if (domain) params.set("domain", domain);
  else if (ticker) params.set("ticker", ticker);
  else if (company) params.set("company", company);
  else throw new Error("Provide company, domain, or ticker.");
  const res = await fetch(`${BASE_URL}/api/layoffs?${params.toString()}`);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

/**
 * Pass an MPP-enabled or x402-enabled fetch implementation (e.g. `mppx.fetch` or `wrapFetchWithPayment`).
 * If called with plain `fetch`, returns `{ status: 402, wwwAuthenticate, paymentRequired }` for inspection.
 */
export async function executePaidEndpoint(path, query, paidFetch = fetch) {
  const params = new URLSearchParams();
  for (const [k, v] of Object.entries(query || {})) {
    if (v !== undefined && v !== null && v !== "") params.set(k, String(v));
  }
  const url = `${BASE_URL}${path}${params.toString() ? `?${params.toString()}` : ""}`;
  const res = await paidFetch(url, { headers: { Accept: "application/json" } });
  if (res.status === 402) {
    return {
      status: 402,
      url,
      wwwAuthenticate: res.headers.get("www-authenticate"),
      paymentRequired: res.headers.get("payment-required"),
    };
  }
  const data = await res.json();
  return { status: res.status, receipt: res.headers.get("payment-receipt"), data };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const sample = await lookupCompanyLayoffsFree({ company: "Intel" });
  console.log("Free lookup sample:", JSON.stringify({ company: sample.company, warn_count: sample.warn_count, summary: sample.summary }, null, 2));
}
