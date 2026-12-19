#!/usr/bin/env node
/**
 * @ailayoffs/mcp-server: zero-dependency stdio bridge to AI Layoffs' hosted
 * Streamable-HTTP MCP server (https://ailayoffs.org/mcp).
 *
 * Exposes all 8 keyless read-only tools (US WARN notices across 43 states + DC,
 * AI Layoffs Register, live 0-100 index, 50-state severance runway calculator,
 * layoff recovery guides, and 2027 workforce impact hubs) to any stdio MCP client
 * (Claude Desktop, Cursor, Windsurf, Cline, Zed).
 */
import readline from "node:readline";

const ENDPOINT = (process.env.AILAYOFFS_MCP_URL || "https://ailayoffs.org/mcp").trim();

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
  try {
    const res = await fetch(ENDPOINT, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "@ailayoffs/mcp-server/1.0.0",
      },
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
