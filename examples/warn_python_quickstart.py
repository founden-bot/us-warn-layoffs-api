"""Zero-dependency Python quickstart for AI Layoffs & US WARN Act API (ailayoffs.org).

Usage:
  python3 examples/warn_python_quickstart.py                     # Keyless live index + WARN search
  AILAYOFFS_API_KEY=... python3 examples/warn_python_quickstart.py  # Also downloads full filtered WARN CSV
"""

import csv
import io
import json
import os
import urllib.parse
import urllib.request

BASE = "https://ailayoffs.org"


def fetch_text(path: str, api_key: str | None = None) -> str:
    headers = {"User-Agent": "ailayoffs-python-quickstart/1.0"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    req = urllib.request.Request(f"{BASE}{path}", headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8")


def main() -> None:
    index = json.loads(fetch_text("/api/index"))
    meta = index.get("meta", {})
    print(f"AI Layoffs Index: {meta.get('citation')}")

    q = urllib.parse.quote("california")
    search = json.loads(fetch_text(f"/api/warn/search?q={q}"))
    notices = search.get("notices", [])
    print(f"Keyless California WARN search returned {len(notices)} sample rows.")
    for n in notices[:5]:
        print(f"  - {n.get('employer')} ({n.get('state')}): {n.get('jobs')} jobs, effective {n.get('effectiveDate')}")

    api_key = os.environ.get("AILAYOFFS_API_KEY")
    if not api_key:
        print("\nSet AILAYOFFS_API_KEY (https://ailayoffs.org/pricing#pro-plans) to export full 2025+ & 2019+ CSVs.")
        return

    csv_text = fetch_text("/api/licensed/warn-notices.csv?upcoming=true&min_jobs=50", api_key=api_key)
    rows = list(csv.DictReader(io.StringIO(csv_text)))
    print(f"\nAuthenticated upcoming 50+ worker WARN CSV rows: {len(rows)}")
    for r in rows[:5]:
        print(f"  - {r.get('employer')} ({r.get('state')}): {r.get('jobs')} jobs, effective {r.get('effective_date')}")


if __name__ == "__main__":
    main()
