"""Local JSON storage for the KDP launch tracker."""

import json
import os
from datetime import datetime, timezone

from .models import Book, MoneyEntry, ReviewEntry, Task

DATA_VERSION = 1


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _today_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def parse_date(date_str: str | None) -> str:
    """Return a normalized YYYY-MM-DD date, defaulting to today.

    Raises ValueError if the provided date is not a valid calendar date.
    """
    if not date_str:
        return _today_iso()
    datetime.strptime(date_str, "%Y-%m-%d")  # validates calendar date
    return date_str


def empty_data() -> dict:
    return {"version": DATA_VERSION, "books": []}


def load(path: str) -> dict:
    """Load tracker data from a JSON file.

    A missing or unreadable file yields an empty data structure so the
    tool can be run fresh without any setup.
    """
    if not os.path.exists(path):
        return empty_data()
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (json.JSONDecodeError, OSError):
        return empty_data()
    if not isinstance(data, dict) or "books" not in data:
        return empty_data()
    return data


def save(path: str, data: dict) -> None:
    """Save tracker data to a JSON file atomically."""
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, sort_keys=True)
        handle.write("\n")
    os.replace(tmp_path, path)


def _next_book_id(data: dict) -> int:
    if not data["books"]:
        return 1
    return max(book["id"] for book in data["books"]) + 1


def _next_task_id(book: dict) -> int:
    if not book["tasks"]:
        return 1
    return max(task["id"] for task in book["tasks"]) + 1


def find_book(data: dict, book_id: int) -> dict | None:
    for book in data["books"]:
        if book["id"] == book_id:
            return book
    return None


def add_book(data: dict, title: str, author: str = "", asin: str | None = None) -> dict:
    book = {
        "id": _next_book_id(data),
        "title": title.strip(),
        "author": author.strip(),
        "asin": asin.strip() if asin else None,
        "created_at": _now_iso(),
        "tasks": [],
        "ad_spend": [],
        "reviews": [],
        "royalties": [],
    }
    data["books"].append(book)
    return book


def add_task(data: dict, book_id: int, description: str) -> dict | None:
    book = find_book(data, book_id)
    if book is None:
        return None
    task = {
        "id": _next_task_id(book),
        "description": description.strip(),
        "done": False,
        "created_at": _now_iso(),
    }
    book["tasks"].append(task)
    return task


def mark_task_done(data: dict, book_id: int, task_id: int) -> bool:
    book = find_book(data, book_id)
    if book is None:
        return False
    for task in book["tasks"]:
        if task["id"] == task_id:
            task["done"] = True
            return True
    return False


def record_ad_spend(
    data: dict,
    book_id: int,
    amount: float,
    date: str | None = None,
    note: str = "",
) -> dict | None:
    book = find_book(data, book_id)
    if book is None:
        return None
    entry = {
        "amount": round(float(amount), 2),
        "date": parse_date(date),
        "note": note.strip(),
    }
    book["ad_spend"].append(entry)
    return entry


def record_reviews(
    data: dict,
    book_id: int,
    count: int,
    date: str | None = None,
    note: str = "",
) -> dict | None:
    book = find_book(data, book_id)
    if book is None:
        return None
    entry = {
        "count": int(count),
        "date": parse_date(date),
        "note": note.strip(),
    }
    book["reviews"].append(entry)
    return entry


def record_royalties(
    data: dict,
    book_id: int,
    amount: float,
    date: str | None = None,
    note: str = "",
) -> dict | None:
    book = find_book(data, book_id)
    if book is None:
        return None
    entry = {
        "amount": round(float(amount), 2),
        "date": parse_date(date),
        "note": note.strip(),
    }
    book["royalties"].append(entry)
    return entry
