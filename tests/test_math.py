"""Tests for the pure math helpers in kdp_tracker.math."""

from kdp_tracker.math import (
    net_profit,
    review_gain,
    royalty_estimate,
    task_stats,
    total_ad_spend,
    total_royalties,
)

EMPTY_BOOK = {
    "tasks": [],
    "ad_spend": [],
    "reviews": [],
    "royalties": [],
}


def test_total_ad_spend_sums_entries():
    book = {
        "ad_spend": [{"amount": 10.00}, {"amount": 25.50}, {"amount": 4.25}],
        "royalties": [],
    }
    assert total_ad_spend(book) == 39.75


def test_total_ad_spend_empty_is_zero():
    assert total_ad_spend(EMPTY_BOOK) == 0.0


def test_total_royalties_sums_entries():
    book = {
        "ad_spend": [],
        "royalties": [{"amount": 100.00}, {"amount": 33.33}],
    }
    assert total_royalties(book) == 133.33


def test_total_royalties_empty_is_zero():
    assert total_royalties(EMPTY_BOOK) == 0.0


def test_net_profit_is_royalties_minus_ad_spend():
    book = {
        "ad_spend": [{"amount": 50.00}],
        "royalties": [{"amount": 200.00}],
    }
    assert net_profit(book) == 150.00


def test_net_profit_can_be_negative():
    book = {
        "ad_spend": [{"amount": 80.00}],
        "royalties": [{"amount": 20.00}],
    }
    assert net_profit(book) == -60.00


def test_review_gain_between_first_and_latest():
    book = {
        "reviews": [{"count": 3}, {"count": 7}, {"count": 12}],
    }
    assert review_gain(book) == 9


def test_review_gain_with_one_entry_is_zero():
    book = {"reviews": [{"count": 5}]}
    assert review_gain(book) == 0


def test_review_gain_empty_is_zero():
    assert review_gain(EMPTY_BOOK) == 0


def test_task_stats_empty():
    assert task_stats(EMPTY_BOOK) == {"done": 0, "total": 0, "percent": 0.0}


def test_task_stats_all_done():
    book = {
        "tasks": [
            {"done": True},
            {"done": True},
            {"done": False},
        ]
    }
    assert task_stats(book) == {"done": 2, "total": 3, "percent": 66.7}


def test_royalty_estimate_70_percent_no_delivery():
    assert royalty_estimate(9.99, 0.70) == 6.99


def test_royalty_estimate_35_percent():
    assert royalty_estimate(4.99, 0.35) == 1.75


def test_royalty_estimate_subtracts_delivery_cost():
    assert royalty_estimate(9.99, 0.70, 0.15) == 6.84


def test_royalty_estimate_rounds_to_cents():
    assert royalty_estimate(10.00, 0.333) == 3.33
