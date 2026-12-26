"""Pull US WARN layoff notices at listed companies with 10-digit SEC CIK numbers
and aggregate monthly job cuts ready to merge with Compustat, CRSP, or SEC EDGAR.

Install:
    pip install ailayoffs

Free without a key (last 60 days):
    python3 examples/python_cik_compustat_join.py

Full panel since January 2019 including delisted companies (with a free 30-day key or $99/mo Data Pass / $990/yr Research Licence):
    AILAYOFFS_KEY=your_key python3 examples/python_cik_compustat_join.py
"""

import os
import ailayoffs as al


def main() -> None:
    key = os.environ.get("AILAYOFFS_KEY")
    if key:
        panel = al.listed_notices(key=key, delisted=True)
    else:
        panel = al.listed_notices()

    day = panel["notice_date"].fillna(panel["first_seen"])
    panel["month"] = day.dt.to_period("M")
    us_panel = panel[panel["cik"].notna() & (panel["cik"] != "")]
    monthly = (
        us_panel.groupby(["cik", "ticker", "month"], as_index=False)["jobs"]
        .sum()
        .sort_values(["month", "jobs"], ascending=[False, False])
    )
    print(f"Loaded {len(panel):,} notices ({len(us_panel):,} with 10-digit SEC CIK).")
    print(monthly.head(15).to_string(index=False))
    print("\nCitation:", al.citation())


if __name__ == "__main__":
    main()
