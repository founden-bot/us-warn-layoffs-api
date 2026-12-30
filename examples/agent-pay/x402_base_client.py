"""
Inspect AI Layoffs' HTTP 402 x402 (USDC on Base) and Stripe MPP (USDC.e on Tempo)
payment challenges, and show how an x402-enabled Python agent calls /api/pay/*
without an API key.

Discovery: https://ailayoffs.org/openapi.json
Endpoints:
  - GET https://ailayoffs.org/api/pay/company ($0.05/call)
  - GET https://ailayoffs.org/api/pay/warn-notices ($0.15/call)

Usage:
  python3 x402_base_client.py --ticker AMZN
  python3 x402_base_client.py --state CA,NY --upcoming
"""

from __future__ import annotations

import argparse
import base64
import json
import urllib.parse
import urllib.request
import urllib.error

BASE_URL = "https://ailayoffs.org"


def fetch_challenge(url: str) -> dict:
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return {"status": resp.status, "body": json.loads(resp.read().decode("utf-8"))}
    except urllib.error.HTTPError as exc:
        headers = {k.lower(): v for k, v in exc.headers.items()}
        x402_raw = headers.get("payment-required")
        x402_decoded = None
        if x402_raw:
            padded = x402_raw + "=" * (-len(x402_raw) % 4)
            try:
                x402_decoded = json.loads(base64.b64decode(padded).decode("utf-8"))
            except Exception:
                x402_decoded = x402_raw
        return {
            "status": exc.code,
            "www_authenticate": headers.get("www-authenticate"),
            "x402_payment_required": x402_decoded,
        }


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect AI Layoffs HTTP 402 payment challenges")
    parser.add_argument("--ticker", help="Company stock ticker for /api/pay/company ($0.05)")
    parser.add_argument("--domain", help="Company web domain for /api/pay/company ($0.05)")
    parser.add_argument("--state", help="Comma-separated US state codes for /api/pay/warn-notices ($0.15)")
    parser.add_argument("--upcoming", action="store_true", help="Filter /api/pay/warn-notices to upcoming effective dates")
    args = parser.parse_args()

    if args.state or args.upcoming:
        params = {"limit": "25"}
        if args.state:
            params["state"] = args.state
        if args.upcoming:
            params["upcoming"] = "true"
        url = f"{BASE_URL}/api/pay/warn-notices?{urllib.parse.urlencode(params)}"
    else:
        params = {"domain": args.domain} if args.domain else {"ticker": args.ticker or "AMZN"}
        url = f"{BASE_URL}/api/pay/company?{urllib.parse.urlencode(params)}"

    result = fetch_challenge(url)
    print(json.dumps({"url": url, **result}, indent=2))


if __name__ == "__main__":
    main()
