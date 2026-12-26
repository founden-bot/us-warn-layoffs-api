#!/usr/bin/env python3
"""
Query AI Layoffs' hosted Streamable HTTP MCP server (https://ailayoffs.org/mcp)
directly from Python, with optional Data Pass / 30-day trial Bearer authentication.

Free interactive use:
    python3 examples/mcp_keyed_agent.py

Keyed high-volume use (unthrottled, up to 100 rows/call, unlocked HR WARN letter links):
    AILAYOFFS_API_KEY="your_key" python3 examples/mcp_keyed_agent.py

Get a free 30-day key in one command:
    curl -X POST https://ailayoffs.org/api/v1/keys \
      -H "Content-Type: application/json" \
      -d '{"email":"you@company.com"}'

Self-serve CSV & API Data Pass ($99/mo individual, $249/mo 5-seat Team):
    https://ailayoffs.org/pricing#pro-plans
"""
import json
import os
import urllib.request

MCP_URL = os.environ.get("AILAYOFFS_MCP_URL", "https://ailayoffs.org/mcp")
API_KEY = os.environ.get("AILAYOFFS_API_KEY", "").strip()


def call_mcp_tool(tool_name: str, arguments: dict) -> dict:
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "ailayoffs-python-mcp-example/1.2.0",
    }
    if API_KEY:
        headers["Authorization"] = f"Bearer {API_KEY}"

    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments},
    }
    req = urllib.request.Request(
        MCP_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        tier = resp.headers.get("X-AI-Layoffs-Tier", "unknown")
        raw = resp.read().decode("utf-8")

    for line in raw.splitlines():
        if line.startswith("data:"):
            msg = json.loads(line[5:].strip())
            sc = msg.get("result", {}).get("structuredContent", {})
            return {"tier": tier, "result": sc}
    return {"tier": tier, "result": json.loads(raw)}


if __name__ == "__main__":
    out = call_mcp_tool(
        "explore_layoff_sectors",
        {"window": "jan-2027", "lens": "recruiters", "limit": 25 if API_KEY else 10},
    )
    res = out["result"]
    print(f"MCP tier: {out['tier']}")
    print("January 2027 totals:", res.get("totals"))
    for row in res.get("records", [])[:5]:
        print(
            f"  {row.get('company')} ({row.get('state')}) | "
            f"{row.get('workers_affected')} workers | eff {row.get('effective_date')} | "
            f"sector={row.get('sector')}"
        )
