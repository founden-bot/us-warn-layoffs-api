"""Against the live site: every free table arrives, its columns fit Stata, and the files survive the round trip."""

import warnings

import pandas as pd
import pytest

import ailayoffs as al

FREE = {
    "weekly": (al.weekly, 25000),
    "register": (al.register, 400),
    "checked_cuts": (al.checked_cuts, 400),
    "stock_reactions": (al.stock_reactions, 250),
    "bankruptcies": (al.bankruptcies, 150),
    "coverage": (al.coverage, 900),
    "fields": (al.fields, 100),
    "listed_notices": (al.listed_notices, 100),
}


@pytest.fixture(autouse=True)
def no_key(monkeypatch):
    monkeypatch.delenv(al.KEY_VARIABLE, raising=False)


@pytest.mark.parametrize("name", list(FREE))
def test_free_table(name, tmp_path):
    read, at_least = FREE[name]
    frame = read()
    assert len(frame) >= at_least
    assert frame.columns.is_unique
    assert all(len(c) <= 32 and c.isidentifier() for c in frame.columns), list(frame.columns)
    # A column of days or numbers that came out empty means its format changed.
    for c in frame.columns:
        if c in al._DATES | al._WHOLE | al._DECIMAL | al._YES_NO:
            assert frame[c].notna().any(), c
            assert not pd.api.types.is_string_dtype(frame[c].dtype), c
    path = tmp_path / "file.dta"
    al.to_stata(frame, str(path))
    back = pd.read_stata(path)
    assert list(back.columns) == list(frame.columns) and len(back) == len(frame)
    for c in frame.columns:
        if c in al._DATES:
            assert (pd.to_datetime(back[c]).fillna(pd.Timestamp(0)) == frame[c].fillna(pd.Timestamp(0))).all(), c
        elif c in al._WHOLE | al._DECIMAL:
            assert (back[c].fillna(-9e9).astype(float) == frame[c].astype("float64").fillna(-9e9)).all(), c
        elif c not in al._YES_NO:
            assert (back[c] == frame[c].fillna("")).all(), c


def test_weekly_one_area():
    total = al.weekly("total")
    assert set(total["area"]) == {"TOTAL"}
    assert total["week_ending"].is_monotonic_increasing


def test_companies():
    frame = al.companies(["Boeing", "intel.com", "NYSE:F", "No Such Company Anywhere 9x"])
    assert list(frame["asked"])[:3] == ["Boeing", "intel.com", "NYSE:F"]
    assert list(frame["found"]) == [True, True, True, False]
    assert al.company(ticker="F")["company"] == "Ford"


def test_closed_without_a_key():
    for ask in (al.all_notices, al.job_titles, lambda: al.listed_notices(delisted=True)):
        with pytest.raises(al.AiLayoffsError) as told:
            ask()
        assert told.value.status == 401 and "request_key" in str(told.value)


def test_a_wrong_key_says_so():
    with pytest.raises(al.AiLayoffsError) as told:
        al.listed_notices(key="not-a-key")
    assert told.value.status == 401


def test_trial_window_is_said():
    frame = pd.DataFrame({"a": [1]})
    frame.attrs.update(plan="trial", starts_on="2026-07-01")
    with warnings.catch_warnings(record=True) as said:
        warnings.simplefilter("always")
        al._say_window(frame)
    assert "2026-07-01" in str(said[0].message)
