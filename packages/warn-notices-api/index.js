// WARN notices API client: https://ailayoffs.org/data/warn-notices-api

const BASE = "https://ailayoffs.org";

/** An answer that was not a 2xx. `status` is the HTTP status, `message` what the API said. */
export class WarnNoticesError extends Error {
  constructor(status, message) {
    super(message);
    this.name = "WarnNoticesError";
    this.status = status;
  }
}

const list = (v) => (Array.isArray(v) ? v.join(",") : v);

function query(filters) {
  const { states, since, upcoming, closure, minJobs, company, domains, industries, limit } = filters;
  const q = new URLSearchParams();
  const put = (name, value) => {
    if (value !== undefined && value !== null && value !== false && value !== "") q.set(name, String(value));
  };
  put("state", list(states));
  put("since", since instanceof Date ? since.toISOString().slice(0, 10) : since);
  put("upcoming", upcoming);
  put("closure", closure);
  put("min_jobs", minJobs);
  put("company", company);
  put("domain", list(domains));
  put("industry", list(industries));
  put("limit", limit ?? 200);
  return q;
}

export class WarnNotices {
  #key;
  #base;

  constructor({ apiKey, baseUrl = BASE } = {}) {
    if (!apiKey) throw new TypeError(`An API key is needed. requestKey({ email }) asks for a free one, or ${BASE}/data/key`);
    this.#key = apiKey;
    this.#base = baseUrl.replace(/\/$/, "");
  }

  async #get(path) {
    const answer = await fetch(`${this.#base}/api/v1/${path}`, {
      headers: { Authorization: `Bearer ${this.#key}`, Accept: "application/json", "User-Agent": "warn-notices-api" },
      signal: AbortSignal.timeout(30_000),
    });
    const body = await answer.json().catch(() => null);
    if (!answer.ok) throw new WarnNoticesError(answer.status, body?.error ?? `The API answered ${answer.status}.`);
    return body;
  }

  /** The newest notices that fit, newest first by the day they were first seen. */
  async notices(filters = {}) {
    return (await this.#get(`warn-notices?${query(filters)}`)).notices;
  }

  /** Everything on one employer: its job cuts and its WARN notices. One of domain, ticker or name. */
  company({ domain, ticker, name }) {
    const q = new URLSearchParams(domain ? { domain } : ticker ? { ticker } : { name });
    return this.#get(`company?${q}`);
  }
}

/**
 * Ask for a free 30-day key, no card. The address gets one email with a button, and the key arrives in the same inbox once
 * it is pressed. Use the address of the person who will use the key, and only when they want one.
 */
export async function requestKey({ email, organisation, baseUrl = BASE } = {}) {
  if (!email) throw new TypeError("Say where to send the key: email.");
  const answer = await fetch(`${baseUrl.replace(/\/$/, "")}/api/v1/keys`, {
    method: "POST",
    headers: { "Content-Type": "application/json", Accept: "application/json", "User-Agent": "warn-notices-api" },
    body: JSON.stringify(organisation ? { email, organisation } : { email }),
    signal: AbortSignal.timeout(30_000),
  });
  const body = await answer.json().catch(() => null);
  if (!answer.ok) throw new WarnNoticesError(answer.status, body?.error ?? `The API answered ${answer.status}.`);
  return body;
}

/**
 * One company's layoffs in short: a sentence to show, how many US layoff notices are on file and for how many workers, the
 * newest three with their source, and the page to credit. No key; free to show with a visible link to that page.
 */
export async function layoffsOf({ company, domain, ticker, baseUrl = BASE } = {}) {
  const q = domain ? { domain } : ticker ? { ticker } : company ? { company } : null;
  if (!q) throw new TypeError("Say which company: company, domain or ticker.");
  const answer = await fetch(`${baseUrl.replace(/\/$/, "")}/api/layoffs?${new URLSearchParams(q)}`, { headers: { Accept: "application/json", "User-Agent": "warn-notices-api" }, signal: AbortSignal.timeout(30_000) });
  const body = await answer.json().catch(() => null);
  if (!answer.ok) throw new WarnNoticesError(answer.status, body?.error ?? `The API answered ${answer.status}.`);
  return body;
}

const post = async (baseUrl, path, body, wait) => {
  const answer = await fetch(`${baseUrl.replace(/\/$/, "")}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json", Accept: "application/json", "User-Agent": "warn-notices-api" },
    body: JSON.stringify(body),
    signal: AbortSignal.timeout(wait),
  });
  const read = await answer.json().catch(() => null);
  if (!answer.ok) throw new WarnNoticesError(answer.status, read?.error ?? `The API answered ${answer.status}.`);
  return read;
};

/**
 * Which companies of a list have layoffs on file: up to 100 names, web domains or stock tickers, mixed. For each its US
 * layoff notices, the next layoff that has not started yet, its job cuts and the page to credit. No key; the list is not kept.
 */
export async function layoffsOfList(companies, { baseUrl = BASE } = {}) {
  if (!Array.isArray(companies) || companies.length === 0) throw new TypeError("Give an array of companies: names, web domains or stock tickers.");
  return post(baseUrl, "/api/layoffs", { companies, format: "json" }, 60_000);
}

/**
 * Ask for an email when one of up to 200 companies files a layoff or closing notice. The address gets one email with a
 * button, and the watch starts once it is pressed: free for 30 days, no card. Use the address of the person who wants it.
 */
export async function watchCompanies({ email, companies, baseUrl = BASE } = {}) {
  if (!email) throw new TypeError("Say who wants the emails: email.");
  if (!Array.isArray(companies) || companies.length === 0) throw new TypeError("Give an array of companies: names, web domains or stock tickers.");
  return post(baseUrl, "/api/v1/watch", { email, companies }, 180_000);
}

const text = (xml, tag) => {
  const hit = xml.match(new RegExp(`<${tag}[^>]*>([\\s\\S]*?)</${tag}>`));
  return hit ? hit[1].replace(/^<!\[CDATA\[|\]\]>$/g, "").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#39;|&apos;/g, "'").replace(/&amp;/g, "&").trim() : null;
};

/** The 40 newest notices from the public RSS feed. No key. */
export async function latestNotices({ baseUrl = BASE } = {}) {
  const answer = await fetch(`${baseUrl.replace(/\/$/, "")}/warn-notices/feed.xml`, { headers: { "User-Agent": "warn-notices-api" }, signal: AbortSignal.timeout(30_000) });
  if (!answer.ok) throw new WarnNoticesError(answer.status, `The feed answered ${answer.status}.`);
  const xml = await answer.text();
  return [...xml.matchAll(/<item>([\s\S]*?)<\/item>/g)].map(([, item]) => ({
    id: text(item, "guid"),
    title: text(item, "title"),
    state: text(item, "category"),
    description: text(item, "description"),
    url: text(item, "link"),
    firstSeen: new Date(text(item, "pubDate") ?? NaN),
  }));
}
