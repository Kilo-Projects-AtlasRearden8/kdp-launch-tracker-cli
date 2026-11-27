"""Pure math helpers for KDP launch tracking (royalties, ad spend, reviews)."""

from typing import Any


def total_ad_spend(book: dict[str, Any]) -> float:
    """Sum of all ad spend entries for a book."""
    return round(sum(float(entry["amount"]) for entry in book.get("ad_spend", [])), 2)


def total_royalties(book: dict[str, Any]) -> float:
    """Sum of all royalty entries for a book."""
    return round(sum(float(entry["amount"]) for entry in book.get("royalties", [])), 2)


def net_profit(book: dict[str, Any]) -> float:
    """Royalties minus ad spend for a book."""
    return round(total_royalties(book) - total_ad_spend(book), 2)


def latest_review_count(book: dict[str, Any]) -> int:
    """Most recent review count recorded, or 0 if none."""
    reviews = book.get("reviews", [])
    if not reviews:
        return 0
    return int(reviews[-1]["count"])


def review_gain(book: dict[str, Any]) -> int:
    """Growth between the first and latest review count, or 0 if fewer than 2 entries."""
    reviews = book.get("reviews", [])
    if len(reviews) < 2:
        return 0
    return int(reviews[-1]["count"]) - int(reviews[0]["count"])


def task_stats(book: dict[str, Any]) -> dict[str, Any]:
    """Task completion stats: done count, total count, percent complete."""
    tasks = book.get("tasks", [])
    total = len(tasks)
    done = sum(1 for task in tasks if task.get("done", False))
    percent = round((done / total) * 100, 1) if total else 0.0
    return {"done": done, "total": total, "percent": percent}


def royalty_estimate(list_price: float, royalty_rate: float, delivery_cost: float = 0.0) -> float:
    """Estimated KDP royalty per sale: price * rate - delivery cost.

    KDP pays a percentage of the list price (commonly 35% or 70% for ebooks)
    minus per-megabyte delivery costs. This helper models that calculation.
    """
    return round(float(list_price) * float(royalty_rate) - float(delivery_cost), 2)
