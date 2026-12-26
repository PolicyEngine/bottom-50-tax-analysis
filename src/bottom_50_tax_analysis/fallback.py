"""IRS SOI individual income tax fallback data.

Used when the live PolicyEngine-US microsimulation cannot run (e.g. in CI
without microdata access). All numbers are frozen snapshots of published
reports; update by editing this file and bumping ``snapshot_version``.

Sources:
    - IRS SOI Table 4.1: https://www.irs.gov/pub/irs-soi/23in41ts.xlsx
    - IRS SOI Table 4.2: https://www.irs.gov/pub/irs-soi/23in42ts.xls
"""

from __future__ import annotations

from typing import Any

snapshot_version = "2026-03-irs-tables-4-1-4-2"


def tax_foundation_snapshot() -> dict[str, Any]:
    """Return IRS income tax figures for tax year 2023, excluding dependent returns."""
    return {
        "tax_year": 2023,
        "source": (
            "IRS Statistics of Income, Tables 4.1 and 4.2 "
            "(Publication 1304, March 2026), tax year 2023"
        ),
        "snapshot_version": snapshot_version,
        # Federal individual income tax only.
        "income_tax": {
            "bottom_50_share": 0.032601,
            "top_50_share": 0.967399,
            "top_25_share": 0.863089,
            "top_10_share": 0.705426,
            "top_5_share": 0.592972,
            "top_1_share": 0.383980,
            "bottom_50_cutoff": 53_801,
            "top_25_cutoff": 105_604,
            "top_10_cutoff": 187_608,
            "top_5_cutoff": 272_209,
            "top_1_cutoff": 675_602,
            "average_tax_rate_top_1": 0.262682,
            "average_tax_rate_bottom_50": 0.037325,
            "total_tax_billions": 2_144.411,
        },
    }
