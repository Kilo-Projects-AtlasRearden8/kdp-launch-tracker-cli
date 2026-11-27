"""Tests for local JSON storage in kdp_tracker.storage."""

import os

from kdp_tracker.storage import (
    add_book,
    add_task,
    find_book,
    load,
    mark_task_done,
    record_ad_spend,
    record_royalties,
    record_reviews,
    save,
)


def _book(data):
    return data["books"][0]


def test_load_missing_file_returns_empty(tmp_path):
    path = tmp_path / "missing.json"
    data = load(str(path))
    assert data == {"version": 1, "books": []}


def test_save_and_load_roundtrip(tmp_path):
    path = str(tmp_path / "data.json")
    data = load(path)
    book = add_book(data, "The Massive AI Manual", author="Dylan Asdale", asin="B00TEST")
    task = add_task(data, book["id"], "Upload ebook file")
    record_ad_spend(data, book["id"], 47.00, note="Amazon Ads")
    record_reviews(data, book["id"], 12)
    record_royalties(data, book["id"], 210.00)
    save(path, data)

    loaded = load(path)
    assert len(loaded["books"]) == 1
    assert _book(loaded)["title"] == "The Massive AI Manual"
    assert _book(loaded)["asin"] == "B00TEST"
    assert len(_book(loaded)["tasks"]) == 1
    assert _book(loaded)["tasks"][0]["description"] == "Upload ebook file"
    assert len(_book(loaded)["ad_spend"]) == 1
    assert _book(loaded)["ad_spend"][0]["amount"] == 47.00
    assert len(_book(loaded)["reviews"]) == 1
    assert _book(loaded)["reviews"][0]["count"] == 12
    assert len(_book(loaded)["royalties"]) == 1
    assert _book(loaded)["royalties"][0]["amount"] == 210.00


def test_find_book_returns_none_for_missing_id(tmp_path):
    data = load(str(tmp_path / "x.json"))
    assert find_book(data, 999) is None


def test_mark_task_done_flips_flag(tmp_path):
    path = str(tmp_path / "data.json")
    data = load(path)
    book = add_book(data, "Test Book")
    task = add_task(data, book["id"], "Do thing")
    assert task["done"] is False
    assert mark_task_done(data, book["id"], task["id"]) is True
    save(path, data)
    loaded = load(path)
    updated_task = [t for t in _book(loaded)["tasks"] if t["id"] == task["id"]][0]
    assert updated_task["done"] is True


def test_mark_task_done_unknown_task_returns_false(tmp_path):
    data = load(str(tmp_path / "x.json"))
    book = add_book(data, "Test Book")
    assert mark_task_done(data, book["id"], 999) is False


def test_records_reject_unknown_book(tmp_path):
    data = load(str(tmp_path / "x.json"))
    assert record_ad_spend(data, 999, 10.00) is None
    assert record_reviews(data, 999, 5) is None
    assert record_royalties(data, 999, 10.00) is None


def test_default_date_used_when_none(tmp_path):
    data = load(str(tmp_path / "x.json"))
    book = add_book(data, "Test Book")
    entry = record_ad_spend(data, book["id"], 5.00)
    assert entry["date"] and len(entry["date"]) == 10
