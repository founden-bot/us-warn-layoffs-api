#!/usr/bin/env node
/**
 * @ailayoffs/mcp-server: zero-dependency stdio bridge to AI Layoffs' hosted
 * Streamable-HTTP MCP server (https://ailayoffs.org/mcp).
 *
 * Interactive use works with no API key (up to 40 tool calls/hour).
 * Set AILAYOFFS_API_KEY (from a free 30-day evaluation key at POST /api/v1/keys
 * or a self-serve CSV & API Data Pass at https://ailayoffs.org/pricing#pro-plans)
 * to forward Authorization: Bearer <key> for unthrottled programmatic calls,
 * up to 100 rows per call, 200-company watchlists, and unlocked WARN letter links.
 */
import readline from "node:readline";

const ENDPOINT = (process.env.AILAYOFFS_MCP_URL || "https://ailayoffs.org/mcp").trim();
const API_KEY = (process.env.AILAYOFFS_API_KEY || "").trim();

process.stdout.on("error", (err) => {
  if (err && err.code === "EPIPE") process.exit(0);
  throw err;
});

function writeLine(obj) {
  process.stdout.write(JSON.stringify(obj) + "\n");
}

async function forward(rawLine) {
  const trimmed = rawLine.trim();
  if (!trimmed) return;
  let msg;
  try {
    msg = JSON.parse(trimmed);
  } catch {
    return;
  }
  const hasId = Object.prototype.hasOwnProperty.call(msg, "id") && msg.id !== undefined && msg.id !== null;
  const headers = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "User-Agent": "@ailayoffs/mcp-server/1.2.1",
  };
  if (API_KEY) {
    headers["Authorization"] = `Bearer ${API_KEY}`;
  }
  try {
    const res = await fetch(ENDPOINT, {
      method: "POST",
      headers,
      body: JSON.stringify(msg),
    });
    if (res.status === 202 || res.status === 204 || !hasId) return;
    const text = await res.text();
    const ct = (res.headers.get("content-type") || "").toLowerCase();
    if (ct.includes("text/event-stream") || text.startsWith("event:")) {
      for (const line of text.split(/\r?\n/)) {
        if (line.startsWith("data:")) {
          const payload = line.slice(5).trim();
          if (payload) process.stdout.write(payload + "\n");
        }
      }
      return;
    }
    const clean = text.trim();
    if (clean) process.stdout.write(clean + "\n");
  } catch (err) {
    if (hasId) {
      writeLine({
        jsonrpc: "2.0",
        id: msg.id,
        error: { code: -32603, message: `Upstream MCP request failed: ${err instanceof Error ? err.message : String(err)}` },
      });
    }
  }
}

const rl = readline.createInterface({ input: process.stdin, crlfDelay: Infinity });
let chain = Promise.resolve();
rl.on("line", (line) => {
  chain = chain.then(() => forward(line));
});
rl.on("close", () => {
  chain.finally(() => process.exit(0));
});
