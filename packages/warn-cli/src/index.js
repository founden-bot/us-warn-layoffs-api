const DEFAULT_BASE = "https://ailayoffs.org";

function baseUrl(opts) {
  return (opts && opts.baseUrl ? opts.baseUrl : DEFAULT_BASE).replace(/\/+$/, "");
}

function authHeaders(apiKey) {
  const headers = { "User-Agent": "@ailayoffs/warn-cli/1.0.0" };
  if (apiKey) headers["Authorization"] = `Bearer ${apiKey}`;
  return headers;
}

export async function getIndex(opts = {}) {
  const res = await fetch(`${baseUrl(opts)}/api/index`, { headers: authHeaders() });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json();
}

export async function searchWarn(query, opts = {}) {
  const u = new URL(`${baseUrl(opts)}/api/warn/search`);
  u.searchParams.set("q", String(query || "").trim());
  const res = await fetch(u, { headers: authHeaders() });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json();
}

export async function getRegisterCsv(opts = {}) {
  const res = await fetch(`${baseUrl(opts)}/api/register.csv`, { headers: authHeaders() });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.text();
}

export async function exportWarnCsv(opts = {}) {
  const apiKey = opts.apiKey || process.env.AILAYOFFS_API_KEY;
  if (!apiKey) {
    throw new Error("Missing API key. Pass apiKey or set AILAYOFFS_API_KEY (Data Pass: https://ailayoffs.org/pricing#pro-plans).");
  }
  const u = new URL(`${baseUrl(opts)}/api/licensed/warn-notices.csv`);
  if (opts.state) u.searchParams.set("state", opts.state);
  if (opts.minJobs) u.searchParams.set("min_jobs", String(opts.minJobs));
  if (opts.closure) u.searchParams.set("closure", "true");
  if (opts.upcoming) u.searchParams.set("upcoming", "true");
  if (opts.since) u.searchParams.set("since", opts.since);
  const res = await fetch(u, { headers: authHeaders(apiKey) });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.text();
}

export async function exportTickerWarnCsv(opts = {}) {
  const apiKey = opts.apiKey || process.env.AILAYOFFS_API_KEY;
  if (!apiKey) {
    throw new Error("Missing API key. Pass apiKey or set AILAYOFFS_API_KEY (Data Pass: https://ailayoffs.org/pricing#pro-plans).");
  }
  const u = new URL(`${baseUrl(opts)}/api/licensed/warn-notices-by-ticker.csv`);
  if (opts.since) u.searchParams.set("since", opts.since);
  const res = await fetch(u, { headers: authHeaders(apiKey) });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.text();
}
