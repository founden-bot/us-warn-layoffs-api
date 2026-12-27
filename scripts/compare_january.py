"""Reconcile two public snapshots of the same month of US WARN effective dates.

Run with Python 3, no packages or API key. The two inputs are fixed by their
Hugging Face revisions. To use local inputs pass the paths in date order.
"""
import csv
import hashlib
import io
import json
from pathlib import Path
import sys
import urllib.request

ROOT = "https://huggingface.co/datasets/ailayoffs/upcoming-us-layoffs-2027-warn-notices/resolve/"
INPUTS = [
    ("2026-12-19", "2896f3c8d9d626597a2a95aa59795c4f35a9d369", "2027-03-19"),
    ("2026-12-26", "9943a532b305b3c07a391b5d8e9cd0fc2c6197f7", "2027-03-26"),
]
# Michigan changed from a consolidated list to a direct state source.
GM_BEFORE = "a57f8d797a7105346c4d9cdd487f52f18c418de21c63db2b73a89f4f"
GM_AFTER = "direct-mi-10eeae50e906ec2524911ea92f2bab39f7ec1613"
# Colorado's Amentum notice in Pueblo appeared twice, with receipt and letter dates.
DUPLICATE = "7b0b9063d414889b726a985caeea8e0caf1dea6d5f493bddbd1a206b"
AMENDED = "318149f5839180d633371b8983e7ed0a5a78be626b976f7abc8e2721"


def read_snapshot(spec, local=None):
    date, revision, until = spec
    url = f"{ROOT}{revision}/upcoming_us_layoffs_warn_notices_{date}_to_{until}.csv"
    if local:
        raw = Path(local).read_bytes()
    else:
        with urllib.request.urlopen(url, timeout=40) as response:
            raw = response.read()
    rows = {}
    for row in csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))):
        if not row["effective_date"].startswith("2027-01-"):
            continue
        key = row["notice_id"]
        if not key or key in rows:
            raise ValueError("A notice must have a unique ID within a snapshot")
        rows[key] = row
    if not rows:
        raise ValueError("No January notices in snapshot")
    return rows, {"as_of": date, "url": url, "sha256": hashlib.sha256(raw).hexdigest()}


def same_event(before, after):
    return all(before[c] == after[c] for c in ["state", "effective_date", "workers"]) and (
        before["employer"].replace("--", "-") == after["employer"])


def count(rows):
    return {"notices": len(rows), "jobs_stated": sum(int(r["workers"] or 0) for r in rows),
            "missing_headcounts": sum(not r["workers"] for r in rows),
            "states": len({r["state"] for r in rows})}


def write_csv(name, rows):
    with open(name, "w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    if len(sys.argv) not in (1, 3):
        raise SystemExit("Pass either no arguments or the two original CSV files in date order.")
    paths = sys.argv[1:] or [None, None]
    (old, first), (new, last) = [read_snapshot(spec, local) for spec, local in zip(INPUTS, paths)]
    assert old.keys() - new.keys() == {GM_BEFORE, DUPLICATE}
    assert GM_AFTER not in old and same_event(old[GM_BEFORE], new[GM_AFTER])
    assert same_event(old[DUPLICATE], old[AMENDED]) and same_event(old[AMENDED], new[AMENDED])
    assert old[DUPLICATE]["location"] == old[AMENDED]["location"]
    # Same IDs in Oregon include two corrections from site names to legal employer names.
    assert all(old[k][field] == new[k][field] for k in old.keys() & new.keys()
               for field in ("state", "effective_date", "workers"))
    added = new.keys() - old.keys() - {GM_AFTER}
    entries = []
    for key, r in new.items():
        previous = GM_BEFORE if key == GM_AFTER else key if key in old else ""
        change = ("added_to_file" if key in added else "source_changed" if key == GM_AFTER
                  else "duplicate_merged" if key == AMENDED else
                  "name_updated" if old[key]["employer"] != r["employer"] else "carried_forward")
        entries.append({
            "effective_date": r["effective_date"], "state": r["state"], "employer": r["employer"],
            "employer_dec19": old[previous]["employer"] if previous else "", "location": r["location"], "jobs_stated": r["workers"], "notice_date": r["notice_date"],
            "change": change, "notice_id_dec26": key, "notice_id_dec19": previous,
            "merged_id_dec19": DUPLICATE if key == AMENDED else "", "state_page": r["state_page"],
        })
    entries.sort(key=lambda r: (r["effective_date"], r["state"], r["employer"], r["notice_id_dec26"]))
    write_csv("january_2027_employers.csv", entries)

    def comparison(end, state=None):
        def include(r):
            return r["effective_date"] <= end and (not state or r["state"] == state)
        before, after = [count([r for r in rows.values() if include(r)]) for rows in (old, new)]
        extra = count([new[k] for k in added if include(new[k])])
        merged = count([old[DUPLICATE]] if include(old[DUPLICATE]) else [])
        for field in ("notices", "jobs_stated", "missing_headcounts"):
            assert before[field] + extra[field] - merged[field] == after[field]
        return {"dec19": before, "dec26": after, "added_to_file": extra, "duplicate_removed": merged,
                "net_jobs_stated": after["jobs_stated"] - before["jobs_stated"]}

    states = []
    for state in sorted({r["state"] for r in entries}):
        c = comparison("2027-01-31", state)
        states.append({"state": state, **{f"{group}_{field}": c[group][field]
            for group in ("dec19", "added_to_file", "duplicate_removed", "dec26")
            for field in ("notices", "jobs_stated", "missing_headcounts")}, "net_jobs_stated": c["net_jobs_stated"]})
    write_csv("january_2027_by_state.csv", states)
    result = {
        "title": "US WARN notices with January 2027 effective dates, December 19 and 26 files compared",
        "publisher": "AI Layoffs", "license": "CC-BY-4.0", "inputs": [first, last],
        "scope": "State-listed effective dates, not filing dates or confirmed job losses. Additions include coverage changes. Blanks are unknown. Neither file assigns a cause.",
        "january_1_to_15": comparison("2027-01-15"), "january": comparison("2027-01-31"),
        "current_month": "https://ailayoffs.org/layoffs/january-2027",
        "daily_employer_csv_and_api": "https://ailayoffs.org/pricing?from=jan27-json#pro-plans",
    }
    Path("january_2027.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result["january"]))


if __name__ == "__main__":
    main()
