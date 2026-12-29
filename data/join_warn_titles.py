"""Combine downloaded AI Layoffs CSVs locally with Python 3. No credentials or network calls.

python3 join_warn_titles.py titles.csv tickers.csv warn_occupations_2027_q1.csv joined.csv

File addresses at https://ailayoffs.org (supply a key via the Authorization header for licensed files)
  /api/v1/job-titles?format=csv&limit=50000
  /api/licensed/warn-notices-by-ticker.csv?full_id=true&cik=true
  /api/downloads/warn-occupations.csv?period=2027-q1

The public /api/warn-listed.csv?full_id=true&cik=true covers recent notices only.
The public /api/downloads/job-titles-sample.csv covers earlier layoffs and may have no overlap.
Only titles within the chosen occupation file's period are kept. Exclude multistate totals.
The score vintage is the one in that file. New titles can lack a match. Keep issuer and
worker counts distinct. This script preserves one line per eligible title and never totals
the employer's notice once for each title. Use private data only under its own licence.
"""
import argparse
import csv
from collections import defaultdict
from datetime import date
from pathlib import Path


def read_rows(filename, required):
    with filename.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = set(required) - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{filename.name} lacks {sorted(missing)}. For tickers request full_id=true.")
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"Check the columns in {filename.name} on line {reader.line_num}.")
            yield row


def join(titles, tickers, occupations):
    windows = {"2027-q1": ("2027-01-01", "2027-03-31"), "2027": ("2027-01-01", "2027-12-31"),
               "2026": ("2026-01-01", "2026-12-31")}
    scores, periods = {}, set()
    for row in read_rows(occupations, ["period", "as_of", "soc_code", "observed_exposure"]):
        periods.add((row["period"], row["as_of"]))
        code = row["soc_code"]
        if code in scores:
            raise ValueError("Duplicate occupation. Use exactly one period and one snapshot.")
        if row["observed_exposure"] and not 0 <= float(row["observed_exposure"]) <= 1:
            raise ValueError("Exposure must fall between zero and one.")
        scores[code] = row["observed_exposure"]
    if len(periods) != 1 or next(iter(periods))[0] not in windows:
        raise ValueError("Choose one occupation file for 2027-q1, 2027 or 2026.")
    period, as_of = periods.pop()
    start, end = windows[period]
    issuers = defaultdict(set)
    for row in read_rows(tickers, ["Full notice ID", "State", "Ticker", "Exchange"]):
        key = row["Full notice ID"].strip()
        if key and row["Ticker"]:
            issuers[key].add((row["State"], row["Ticker"], row["Exchange"], row.get("SEC number (CIK)", "")))
    seen = set()
    cols = ["id", "notice_id", "state", "layoff_date", "employer", "job_title", "workers", "soc_code"]
    for row in read_rows(titles, cols + ["covers_other_states"]):
        if not row["layoff_date"] or row["covers_other_states"] != "no":
            continue
        if not start <= date.fromisoformat(row["layoff_date"]).isoformat() <= end:
            continue
        if not row["id"] or row["id"] in seen:
            raise ValueError("A title ID is missing or repeated. Use one complete title download.")
        seen.add(row["id"])
        key, code = row["notice_id"].strip(), row["soc_code"]
        options = issuers.get(key, set())
        state, ticker, exchange, cik = "", "", "", ""
        status = "missing_notice_id" if not key else "unmatched"
        if len(options) > 1:
            status = "multiple_listings"
        elif options:
            state, ticker, exchange, cik = next(iter(options))
            if state != row["state"]:
                raise ValueError("The states of two records with the same full ID disagree.")
            status = "matched"
        score = scores.get(code, "") if code else ""
        yield {**{k: row[k] for k in cols}, "ticker_status": status, "ticker": ticker, "exchange": exchange,
               "cik": cik, "score_file_as_of": as_of, "observed_exposure": score}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for label in ["titles", "tickers", "occupations", "output"]:
        parser.add_argument(label, type=Path)
    args = parser.parse_args()
    rows = list(join(args.titles, args.tickers, args.occupations))
    if not rows:
        raise SystemExit("No eligible titles in this period. Check the date range of your title file.")
    with args.output.open("x", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    matched = [r for r in rows if r["ticker_status"] == "matched"]
    print(f"{len(rows):,} titles in the period, {len(matched):,} matched to one listing.")
    print(f"{len({r['notice_id'] for r in matched})} distinct notices with a listing.")
    print(f"{sum(int(r['workers'] or 0) for r in matched):,} stated positions on those notices.")


if __name__ == "__main__":
    main()
