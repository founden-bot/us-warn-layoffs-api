/**
 * AI Layoffs Pay-Per-Call Client (Stripe Machine Payments MPP on Tempo + x402 on Base)
 *
 * Discovery: https://ailayoffs.org/openapi.json
 * Endpoints:
 *   - GET https://ailayoffs.org/api/pay/company ($0.05 / call)
 *   - GET https://ailayoffs.org/api/pay/warn-notices ($0.15 / call)
 *
 * Usage:
 *   node mpp_tempo_client.mjs --dry-run
 *   TEMPO_PRIVATE_KEY=0x... node mpp_tempo_client.mjs --ticker AMZN
 *   TEMPO_PRIVATE_KEY=0x... node mpp_tempo_client.mjs --warn --state CA,NY --upcoming
 */

const BASE_URL = "https://ailayoffs.org";

function parseArgs(argv) {
  const out = { dryRun: false, warn: false, ticker: "AMZN", domain: "", name: "", state: "CA,NY", upcoming: false, limit: "25" };
  for (let i = 0; i < argv.length; i += 1) {
    const a = argv[i];
    if (a === "--dry-run") out.dryRun = true;
    else if (a === "--warn") out.warn = true;
    else if (a === "--upcoming") out.upcoming = true;
    else if (a === "--ticker" && argv[i + 1]) out.ticker = argv[++i];
    else if (a === "--domain" && argv[i + 1]) { out.domain = argv[++i]; out.ticker = ""; }
    else if (a === "--name" && argv[i + 1]) { out.name = argv[++i]; out.ticker = ""; }
    else if (a === "--state" && argv[i + 1]) out.state = argv[++i];
    else if (a === "--limit" && argv[i + 1]) out.limit = argv[++i];
  }
  return out;
}

function buildTargetUrl(opts) {
  if (opts.warn) {
    const params = new URLSearchParams({ limit: opts.limit });
    if (opts.state) params.set("state", opts.state);
    if (opts.upcoming) params.set("upcoming", "true");
    return `${BASE_URL}/api/pay/warn-notices?${params.toString()}`;
  }
  const params = new URLSearchParams();
  if (opts.domain) params.set("domain", opts.domain);
  else if (opts.name) params.set("name", opts.name);
  else params.set("ticker", opts.ticker);
  return `${BASE_URL}/api/pay/company?${params.toString()}`;
}

async function inspectDiscoveryAndChallenge(targetUrl) {
  const specRes = await fetch(`${BASE_URL}/openapi.json`);
  if (!specRes.ok) throw new Error(`OpenAPI discovery returned HTTP ${specRes.status}`);
  const spec = await specRes.json();
  const paidPaths = Object.entries(spec.paths || {})
    .filter(([, item]) => item?.get?.["x-payment-info"])
    .map(([path, item]) => ({
      path,
      priceUsd: item.get["x-payment-info"]?.price?.amount,
      protocols: item.get["x-payment-info"]?.protocols,
    }));

  const probe = await fetch(targetUrl);
  const wwwAuth = probe.headers.get("www-authenticate");
  const paymentRequired = probe.headers.get("payment-required");

  console.log(JSON.stringify({
    openapi: spec.openapi,
    title: spec.info?.title,
    paidEndpoints: paidPaths,
    probeUrl: targetUrl,
    probeStatus: probe.status,
    hasMppChallenge: Boolean(wwwAuth && wwwAuth.toLowerCase().includes("payment")),
    hasX402Challenge: Boolean(paymentRequired),
  }, null, 2));
}

async function main() {
  const opts = parseArgs(process.argv.slice(2));
  const targetUrl = buildTargetUrl(opts);

  if (opts.dryRun || !process.env.TEMPO_PRIVATE_KEY) {
    if (!opts.dryRun) {
      console.error("TEMPO_PRIVATE_KEY is not set. Running --dry-run discovery & 402 challenge check instead.");
    }
    await inspectDiscoveryAndChallenge(targetUrl);
    return;
  }

  const [{ Mppx, tempo }, { privateKeyToAccount }] = await Promise.all([
    import("mppx/client"),
    import("viem/accounts"),
  ]);

  const account = privateKeyToAccount(process.env.TEMPO_PRIVATE_KEY);
  const mppx = Mppx.create({
    methods: [tempo({ account })],
    polyfill: false,
  });

  const res = await mppx.fetch(targetUrl);
  const receipt = res.headers.get("payment-receipt");
  const data = await res.json();
  console.log(JSON.stringify({ status: res.status, receipt, data }, null, 2));
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
