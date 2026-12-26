"""One file from the command line: ``ailayoffs listed-notices notices.dta`` (or .csv, .parquet)."""

from __future__ import annotations

import argparse
import sys

import ailayoffs as al

TABLES = {
    "weekly": (al.weekly, "layoffs week by week since 2016, by state"),
    "register": (al.register, "job cuts linked to AI"),
    "checked-cuts": (al.checked_cuts, "job cuts checked and not linked to AI"),
    "stock-reactions": (al.stock_reactions, "how shares moved around each job cut"),
    "bankruptcies": (al.bankruptcies, "layoff notices in the year before a bankruptcy"),
    "coverage": (al.coverage, "what is on file per listed company"),
    "fields": (al.fields, "what every column means"),
    "listed-notices": (al.listed_notices, "US layoff notices by ticker: 60 days free, since 2019 with a key"),
    "all-notices": (al.all_notices, "every US layoff notice since 2025 (key)"),
    "job-titles": (al.job_titles, "job titles in the employers' letters (key)"),
}


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="ailayoffs",
        description="Save US layoff data as a CSV, Stata or Parquet file. A key goes in the environment variable AILAYOFFS_KEY.",
        epilog="tables:\n" + "\n".join(f"  {name:16} {what}" for name, (_, what) in TABLES.items()),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("table", choices=list(TABLES), metavar="table")
    parser.add_argument("file", help="where to save it: a name ending in .csv, .dta or .parquet")
    parser.add_argument("--since", help="only what was first seen on or after this day (notices, job titles)")
    parser.add_argument("--delisted", action="store_true", help="also companies that have left the market since (listed-notices)")
    parser.add_argument("--history", action="store_true", help="back to 1988 (all-notices)")
    asked = parser.parse_args()
    options = {name: value for name in ("since", "delisted", "history") if (value := getattr(asked, name))}
    try:
        frame = TABLES[asked.table][0](**options)
    except TypeError:
        parser.error(f"{asked.table} does not take {', '.join('--' + o for o in options)}")
    except al.AiLayoffsError as error:
        print(error, file=sys.stderr)
        return 1
    if asked.file.endswith(".dta"):
        al.to_stata(frame, asked.file)
    elif asked.file.endswith(".parquet"):
        frame.attrs = {}
        frame.to_parquet(asked.file, index=False)
    elif asked.file.endswith(".csv"):
        frame.to_csv(asked.file, index=False)
    else:
        parser.error("the file's name must end in .csv, .dta or .parquet")
    print(f"{len(frame):,} rows in {asked.file}. {frame.attrs.get('note', '')}".strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
