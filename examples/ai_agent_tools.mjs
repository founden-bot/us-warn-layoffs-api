/**
 * Query AI Layoffs directly from any JavaScript / Node 18+ AI agent using
 * the keyless remote MCP server (https://ailayoffs.org/mcp) or @ailayoffs/ai-tools.
 *
 * Docs: https://ailayoffs.org/data#mcp
 * Compare WARN APIs: https://ailayoffs.org/data/compare
 * B2B Data Pass ($99/mo / $249/mo 5-Seat Team): https://ailayoffs.org/pricing#pro-plans
 */

const MCP_URL = "https://ailayoffs.org/mcp";

async function callMcpTool(name, args = {}) {
  const res = await fetch(MCP_URL, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Accept": "application/json, text/event-stream",
    },
    body: JSON.stringify({
      jsonrpc: "2.0",
      id: 1,
      method: "tools/call",
      params: { name, arguments: args },
    }),
  });
  const text = await res.text();
  const dataLine = text.split("\n").find((l) => l.startsWith("data: "));
  if (!dataLine) throw new Error("Unexpected MCP response");
  const parsed = JSON.parse(dataLine.slice(6));
  return parsed.result?.structuredContent ?? parsed.result;
}

const janWave = await callMcpTool("get_upcoming_layoffs", { month: "2027-01", limit: 10 });
console.log("January 2027 US WARN Wave:", JSON.stringify(janWave.totals, null, 2));
console.log("Top scheduled filings:", (janWave.notices || []).slice(0, 5).map((n) => `${n.effective_date} | ${n.employer} (${n.state}): ${n.workers ?? "unstated"}`));
