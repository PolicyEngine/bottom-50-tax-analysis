"""Tests for the IRS SOI income tax snapshot and its consumers."""

from __future__ import annotations

import json
import math
import re
from pathlib import Path

from bottom_50_tax_analysis import fallback

ROOT = Path(__file__).resolve().parents[1]


def test_snapshot_2023():
    snap = fallback.tax_foundation_snapshot()
    assert snap["tax_year"] == 2023
    income = snap["income_tax"]
    # IRS SOI Tables 4.1 and 4.2, in millions of dollars, rounded separately.
    total = 2_144_411
    taxes = {
        "bottom_50": 69_911,
        "top_50": 2_074_501,
        "top_25": 1_850_817,
        "top_10": 1_512_724,
        "top_5": 1_271_576,
        "top_1": 823_411,
    }
    assert income["total_tax_billions"] == total / 1000
    for group, tax in taxes.items():
        assert math.isclose(income[f"{group}_share"], tax / total, abs_tol=1e-6)
    for group, agi in {"top_1": 3_134_629, "bottom_50": 1_873_007}.items():
        rate = income[f"average_tax_rate_{group}"]
        assert math.isclose(rate, taxes[group] / agi, abs_tol=1e-6)
    assert income["bottom_50_cutoff"] == 53_801
    assert income["top_25_cutoff"] == 105_604
    assert income["top_10_cutoff"] == 187_608
    assert income["top_5_cutoff"] == 272_209
    assert income["top_1_cutoff"] == 675_602


def test_bottom_50_share_near_3_percent():
    snap = fallback.tax_foundation_snapshot()
    assert 0.02 <= snap["income_tax"]["bottom_50_share"] <= 0.05


def test_shares_sum_to_one():
    snap = fallback.tax_foundation_snapshot()
    a = snap["income_tax"]["bottom_50_share"]
    b = snap["income_tax"]["top_50_share"]
    assert math.isclose(a + b, 1.0, abs_tol=1e-6)


def test_top_shares_monotone():
    snap = fallback.tax_foundation_snapshot()
    ts = snap["income_tax"]
    assert (
        ts["top_1_share"]
        <= ts["top_5_share"]
        <= ts["top_10_share"]
        <= ts["top_25_share"]
        <= ts["top_50_share"]
    )


def test_bottom_50_cutoff_in_reasonable_range():
    snap = fallback.tax_foundation_snapshot()
    cutoff = snap["income_tax"]["bottom_50_cutoff"]
    assert 30_000 <= cutoff <= 100_000


def test_snapshot_only_income_tax():
    snap = fallback.tax_foundation_snapshot()
    assert set(snap) == {"tax_year", "source", "snapshot_version", "income_tax"}


def test_committed_results_match_snapshot():
    raw = (ROOT / "data/results.json").read_bytes()
    assert raw == (ROOT / "frontend/data/results.json").read_bytes()
    results = json.loads(raw)
    snap = fallback.tax_foundation_snapshot()
    if results["mode"] == "fallback":
        assert results["income_tax"] == snap["income_tax"]
    else:
        assert results["tax_foundation_2023"] == snap


def test_no_hardcoded_soi_year():
    for path in (ROOT / "frontend/app").rglob("*"):
        if path.suffix in {".js", ".jsx"}:
            assert not re.search(r"SOI[\s(]*\d{4}", path.read_text()), path
