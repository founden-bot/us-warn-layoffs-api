"""US layoff data for research, as pandas DataFrames: https://ailayoffs.org/data/python-r-stata

    import ailayoffs as al

    al.listed_notices()    # US layoff notices at listed companies, by ticker and SEC number
    al.weekly()            # layoffs week by week since 2016, by state
    al.register()          # job cuts worldwide linked to AI, in the employers' own words
    al.companies(["Boeing", "intel.com", "NYSE:F"])

Everything but the whole notice files is free and needs no key. A key goes in as ``key=``, or in the environment
variable AILAYOFFS_KEY.
"""

from __future__ import annotations

import io
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
import warnings
from datetime import date
from typing import Any, Iterable, Optional, Union

import pandas as pd

__version__ = "1.0.0"
__all__ = [
    "AiLayoffsError",
    "all_notices",
    "bankruptcies",
    "checked_cuts",
    "citation",
    "companies",
    "company",
    "coverage",
    "fields",
    "job_titles",
    "listed_notices",
    "register",
    "request_key",
    "stock_reactions",
    "to_stata",
    "weekly",
]

BASE = "https://ailayoffs.org"
KEY_VARIABLE = "AILAYOFFS_KEY"
_GUIDE = f"{BASE}/data/python-r-stata"
_LIST_SIZE = 100

Text = Union[str, Iterable[str]]


class AiLayoffsError(Exception):
    """An answer that was not a success. ``status`` is the HTTP status, the message what the site said."""

    def __init__(self, status: int, message: str) -> None:
        super().__init__(message)
        self.status = status


# --- asking -----------------------------------------------------------------------------------------------------------


def _base() -> str:
    return os.environ.get("AILAYOFFS_URL", BASE).rstrip("/")


def _ask(path: str, query: Optional[dict] = None, key: Optional[str] = None, body: Optional[dict] = None) -> tuple[bytes, dict]:
    asked = {k: v for k, v in (query or {}).items() if v not in (None, "", False)}
    url = f"{_base()}{path}" + (f"?{urllib.parse.urlencode(asked)}" if asked else "")
    headers = {"User-Agent": f"ailayoffs-python/{__version__}"}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=headers), timeout=120) as answer:
            return answer.read(), {k.lower(): v for k, v in answer.headers.items()}
    except urllib.error.HTTPError as error:
        said = error.read().decode("utf-8", "replace").strip()
        try:
            said = json.loads(said).get("error", said)
        except (ValueError, AttributeError):
            pass
        raise AiLayoffsError(error.code, said if said and not said.startswith("<") else f"The site answered {error.code}.") from None


def _key(key: Optional[str]) -> Optional[str]:
    return (key or os.environ.get(KEY_VARIABLE) or "").strip() or None


def _needs(key: Optional[str], what: str) -> str:
    found = _key(key)
    if not found:
        raise AiLayoffsError(401, f"{what} needs a key: request_key('you@university.edu') asks for a free one, see {_GUIDE}")
    return found


def _joined(value: Optional[Text]) -> Optional[str]:
    if value is None or isinstance(value, str):
        return value
    return ",".join(str(v) for v in value)


def _day(value: Any) -> Optional[str]:
    return None if value is None else pd.Timestamp(value).strftime("%Y-%m-%d")


# --- reading ----------------------------------------------------------------------------------------------------------

# A column's name in the DataFrame, where it is not simply the file's own in lower case with underscores.
_NAMES = {
    "SEC number (CIK)": "cik",
    "First seen (UTC)": "first_seen",
    "% of workforce": "share_of_workforce",
    "Roles reported (not counted)": "roles_not_counted",
    "First layoff notice in the 12 months before": "first_notice",
    "Move days -20 to -2 (%)": "move_m20_m2",
    "Move days -1 to +1 (%)": "move_m1_p1",
    "Move days 0 to +1 (%)": "move_0_p1",
    "Move days +2 to +20 (%)": "move_p2_p20",
    "Move days +2 to +60 (%)": "move_p2_p60",
}
_DATES = {
    "announced", "bankruptcy_filed", "checked_on", "date", "day_0", "effective_date", "effective_date_as_filed", "first_cut", "first_notice",
    "first_published", "first_seen", "first_seen_at", "latest_cut", "latest_first_published", "layoff_date", "letter_date", "listing_ended",
    "listings_read_on", "newest_job_cut", "newest_notice", "newest_warn_notice", "next_layoff_starts", "notice_date", "notice_date_as_filed",
    "notices_since", "prices_through", "week_ending",
}
_WHOLE = {
    "days_before", "job_cuts", "job_cuts_announced", "job_cuts_linked_to_ai", "jobs", "jobs_stated", "layoff_notices", "layoffs_still_ahead",
    "linked_to_ai", "next_layoff_workers", "not_linked_to_ai", "notices", "notices_filed", "people", "roles", "roles_counted", "roles_not_counted",
    "warn_jobs", "warn_notices", "warn_states", "workers_in_notices_filed", "workers_on_notices", "workers_scheduled_next_8_weeks",
    "workers_whose_layoff_starts",
}
_DECIMAL = {"move_m20_m2", "move_m1_p1", "move_0_p1", "move_p2_p20", "move_p2_p60"}
_YES_NO = {"amendment", "closure", "counts_in_us_index", "employer_denied_ai", "employer_named_ai", "found", "in_the_register", "results_the_same_week", "temporary"}
_TRUTH = {"yes": True, "true": True, "no": False, "false": False}


def _name(column: str) -> str:
    return _NAMES.get(column) or re.sub(r"[^a-z0-9]+", "_", column.lower().replace("'", "")).strip("_")


def _typed(frame: pd.DataFrame) -> pd.DataFrame:
    for c in frame.columns:
        if c in _DATES:
            frame[c] = pd.to_datetime(frame[c].str.slice(0, 10), format="%Y-%m-%d", errors="coerce")
        elif c in _WHOLE:
            frame[c] = pd.to_numeric(frame[c], errors="coerce").astype("Int64")
        elif c in _DECIMAL:
            frame[c] = pd.to_numeric(frame[c], errors="coerce")
        elif c in _YES_NO:
            frame[c] = frame[c].str.lower().map(_TRUTH).astype("boolean")
        elif c == "cik":
            # Ten digits with the zeros in front, as Compustat and EDGAR write it.
            frame[c] = frame[c].str.zfill(10)
    return frame


def _read(raw: bytes, headers: Optional[dict] = None) -> pd.DataFrame:
    # Every value as written: "NA" is a ticker and an area code, never a missing value.
    frame = pd.read_csv(io.BytesIO(raw), dtype=str, encoding="utf-8-sig", keep_default_na=False, na_values=[""])
    frame.columns = [_name(c) for c in frame.columns]
    frame = _typed(frame)
    frame.attrs["source"] = "AI Layoffs, https://ailayoffs.org"
    frame.attrs["pulled_on"] = date.today().isoformat()
    for header, name in (("x-access-plan", "plan"), ("x-access-ends", "key_ends"), ("x-trial-floor-date", "starts_on")):
        if headers and headers.get(header):
            frame.attrs[name] = headers[header]
    return frame


def _say_window(frame: pd.DataFrame) -> pd.DataFrame:
    if frame.attrs.get("plan") == "trial" and frame.attrs.get("starts_on"):
        warnings.warn(
            f"This is a trial key, so these are the notices since {frame.attrs['starts_on']}. The whole file opens with the research licence or the Data Pass: {_GUIDE}#price",
            stacklevel=3,
        )
    return frame


# --- free, no key -----------------------------------------------------------------------------------------------------


def weekly(area: Optional[Text] = None) -> pd.DataFrame:
    """Layoffs in US WARN notices week by week since January 2016, by state and for a fixed group of states ("TOTAL").

    ``area`` keeps one or more of them: ``weekly("TOTAL")``, ``weekly(["CA", "TX"])``. ``status`` says which weeks are
    complete; keep only those for a time series.
    """
    raw, headers = _ask("/api/weekly-layoff-notices.csv")
    frame = _read(raw, headers)
    if area is not None:
        wanted = {a.strip().upper() for a in (area.split(",") if isinstance(area, str) else area)}
        frame = frame[frame["area"].isin(wanted)].reset_index(drop=True)
    return frame


def register() -> pd.DataFrame:
    """Job cuts worldwide linked to AI since 2023, each with what the employer itself said and its source."""
    return _read(*_ask("/api/register.csv"))


def checked_cuts() -> pd.DataFrame:
    """Job cuts that were checked for AI and not linked to it: the comparison group for ``register()``."""
    return _read(*_ask("/api/checked-cuts.csv"))


def stock_reactions() -> pd.DataFrame:
    """How a NYSE or Nasdaq share moved against the S&P 500 before, around and after each job cut, in per cent."""
    return _read(*_ask("/api/stock-reactions.csv"))


def bankruptcies() -> pd.DataFrame:
    """Bankruptcies of listed US companies since 2020 and the layoff notices each filed in the year before."""
    return _read(*_ask("/api/layoffs-before-bankruptcy.csv"))


def coverage() -> pd.DataFrame:
    """One row per listed company: how many job cuts and US layoff notices are on file, and the newest."""
    return _read(*_ask("/api/coverage.csv"))


def fields(table: Optional[str] = None) -> pd.DataFrame:
    """What every column of every file means. ``table`` keeps the files whose title holds these words."""
    frame = _read(*_ask("/api/data-dictionary.csv"))
    frame["name"] = frame["column"].map(_name)
    if table:
        frame = frame[frame["file"].str.contains(table, case=False, regex=False)].reset_index(drop=True)
    return frame


def company(name: Optional[str] = None, *, domain: Optional[str] = None, ticker: Optional[str] = None) -> dict:
    """One company's layoffs in short: a sentence, the counts, the newest three with their source, the page to credit."""
    asked = {"domain": domain} if domain else {"ticker": ticker} if ticker else {"company": name}
    if not any(asked.values()):
        raise TypeError("Say which company: a name, domain= or ticker=.")
    raw, _ = _ask("/api/layoffs", asked)
    return json.loads(raw)


def companies(names: Iterable[str]) -> pd.DataFrame:
    """A whole list at once: names, web domains or tickers, mixed. One row each, in your order. The list is not kept."""
    asked = [names] if isinstance(names, str) else [str(n) for n in names]
    if not asked:
        raise TypeError("Give a list of companies: names, web domains or stock tickers.")
    rows: list = []
    for start in range(0, len(asked), _LIST_SIZE):
        raw, _ = _ask("/api/layoffs", body={"companies": asked[start : start + _LIST_SIZE], "format": "json"})
        rows += json.loads(raw)["companies"]
    frame = pd.DataFrame(rows).drop(columns=["similar_names_on_file"], errors="ignore")
    for c in frame.columns:
        if c in _DATES:
            frame[c] = pd.to_datetime(frame[c], errors="coerce")
        elif c in _WHOLE:
            frame[c] = pd.to_numeric(frame[c], errors="coerce").astype("Int64")
    return frame


def request_key(email: str, organisation: Optional[str] = None) -> str:
    """Ask for a free key. The address gets an email with one button, and the key follows once it is pressed. No card."""
    raw, _ = _ask("/api/v1/keys", body={"email": email, "source": "data:python", **({"organisation": organisation} if organisation else {})})
    return json.loads(raw)["message"]


# --- the notices themselves -------------------------------------------------------------------------------------------


def listed_notices(key: Optional[str] = None, *, since: Any = None, delisted: bool = False) -> pd.DataFrame:
    """US WARN layoff notices at listed companies and their units, each with ticker, exchange and SEC number (``cik``).

    Without a key: the last 60 days. With one: since January 2019, or a trial key's last 180 days.

    ``since`` keeps the notices first seen on or after a day. ``delisted=True`` adds the notices of companies that were
    listed on the day and have left the market since, with ``listing_ended``: use it whenever you measure returns, so your
    sample is not only the survivors.
    """
    found = _key(key)
    if not found:
        if since is not None or delisted:
            _needs(None, "Choosing the days, or adding companies that left the market,")
        frame = _read(*_ask("/api/warn-listed.csv", {"cik": "true"}))
        frame.attrs["note"] = f"The last 60 days. Since 2019 with a key: {_GUIDE}"
        return frame
    query = {"cik": "true", "since": _day(since), "delisted": "true" if delisted else None}
    return _say_window(_read(*_ask("/api/licensed/warn-notices-by-ticker.csv", query, found)))


def all_notices(
    key: Optional[str] = None,
    *,
    states: Optional[Text] = None,
    since: Any = None,
    min_jobs: Optional[int] = None,
    closure: bool = False,
    upcoming: bool = False,
    industries: Optional[Text] = None,
    history: bool = False,
) -> pd.DataFrame:
    """Every US WARN notice since January 2025, listed employer or not. ``history=True`` goes back to 1988. Needs a key."""
    query = {
        "state": _joined(states),
        "since": _day(since),
        "min_jobs": min_jobs,
        "closure": "true" if closure else None,
        "upcoming": "true" if upcoming else None,
        "industry": _joined(industries),
        "history": "true" if history else None,
    }
    return _say_window(_read(*_ask("/api/licensed/warn-notices.csv", query, _needs(key, "The file of every notice"))))


def job_titles(key: Optional[str] = None, *, soc: Optional[Text] = None, states: Optional[Text] = None, since: Any = None) -> pd.DataFrame:
    """The job titles in the letters employers send their state, with the number of people and a SOC 2018 code.

    Only some states publish the letters, so this is never every job cut in the country. Needs a key.
    """
    query = {"soc": _joined(soc), "state": _joined(states), "since": _day(since), "limit": 50000, "format": "csv"}
    return _read(*_ask("/api/v1/job-titles", query, _needs(key, "The job titles file")))


# --- handing it on ----------------------------------------------------------------------------------------------------


def to_stata(frame: pd.DataFrame, path: str) -> None:
    """Write a DataFrame of this package as a Stata file (.dta, Stata 14 or later): days as days, yes and no as 1 and 0."""
    out = frame.copy()
    out.attrs = {}
    days = {}
    for c in out.columns:
        kind = out[c].dtype
        if str(kind) == "boolean" or str(kind) == "Int64":
            out[c] = out[c].astype("float64")
        elif pd.api.types.is_datetime64_any_dtype(kind):
            days[c] = "td"
        elif not pd.api.types.is_numeric_dtype(kind):
            out[c] = out[c].astype(object).where(out[c].notna(), "").map(str)
    long = [c for c in out.columns if out[c].dtype == object and out[c].map(lambda v: len(v.encode())).max() > 2000]
    out.to_stata(path, write_index=False, version=118, convert_dates=days, convert_strl=long, data_label="AI Layoffs, ailayoffs.org")


def citation(what: str = "US WARN notices by stock ticker") -> str:
    """The line to cite, with today as the day you pulled the data."""
    today = date.today()
    return f"AI Layoffs, {what} (ailayoffs.org), pulled {today.day} {today:%B %Y}."
