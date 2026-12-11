"""Tests for the transform step of pipeline.py.

They use a small DataFrame made up here, so they need no database:
they run in seconds, on your codespace or on a CI runner.
"""

import pandas as pd
import pytest

from pipeline import transform


@pytest.fixture
def payments():
    return pd.DataFrame(
        {
            "payment_id": [1, 2, 3, 4],
            "month": ["2022-05", "2022-05", "2022-05", "2022-06"],
            "amount": [2.99, 4.99, 0.99, 5.99],
            "category": ["Action", "Action", "Comedy", "Action"],
        }
    )


def test_revenue_is_the_total_per_category_and_month(payments):
    summary = transform(payments, "")
    action_may = summary[(summary["month"] == "2022-05") & (summary["category"] == "Action")]
    assert action_may["revenue"].iloc[0] == 7.98
    assert action_may["rentals"].iloc[0] == 2


def test_average_payment_is_revenue_per_rental(payments):
    summary = transform(payments, "")
    action_may = summary[(summary["month"] == "2022-05") & (summary["category"] == "Action")]
    assert action_may["avg_payment"].iloc[0] == 3.99


def test_report_month_keeps_only_that_month(payments):
    summary = transform(payments, "2022-06")
    assert list(summary["month"]) == ["2022-06"]


def test_highest_revenue_comes_first_within_a_month(payments):
    summary = transform(payments, "2022-05")
    assert list(summary["category"]) == ["Action", "Comedy"]
