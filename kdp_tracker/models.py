"""Data models for the KDP launch tracker."""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Task:
    id: int
    description: str
    done: bool = False
    created_at: str = ""

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "description": self.description,
            "done": self.done,
            "created_at": self.created_at,
        }

    @staticmethod
    def from_dict(d: dict) -> "Task":
        return Task(
            id=int(d["id"]),
            description=str(d["description"]),
            done=bool(d.get("done", False)),
            created_at=str(d.get("created_at", "")),
        )


@dataclass
class MoneyEntry:
    amount: float
    date: str
    note: str = ""

    def to_dict(self) -> dict:
        return {"amount": self.amount, "date": self.date, "note": self.note}

    @staticmethod
    def from_dict(d: dict) -> "MoneyEntry":
        return MoneyEntry(
            amount=float(d["amount"]),
            date=str(d.get("date", "")),
            note=str(d.get("note", "")),
        )


@dataclass
class ReviewEntry:
    count: int
    date: str
    note: str = ""

    def to_dict(self) -> dict:
        return {"count": self.count, "date": self.date, "note": self.note}

    @staticmethod
    def from_dict(d: dict) -> "ReviewEntry":
        return ReviewEntry(
            count=int(d["count"]),
            date=str(d.get("date", "")),
            note=str(d.get("note", "")),
        )


@dataclass
class Book:
    id: int
    title: str
    author: str = ""
    asin: Optional[str] = None
    created_at: str = ""
    tasks: list[Task] = field(default_factory=list)
    ad_spend: list[MoneyEntry] = field(default_factory=list)
    reviews: list[ReviewEntry] = field(default_factory=list)
    royalties: list[MoneyEntry] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "asin": self.asin,
            "created_at": self.created_at,
            "tasks": [t.to_dict() for t in self.tasks],
            "ad_spend": [e.to_dict() for e in self.ad_spend],
            "reviews": [e.to_dict() for e in self.reviews],
            "royalties": [e.to_dict() for e in self.royalties],
        }

    @staticmethod
    def from_dict(d: dict) -> "Book":
        return Book(
            id=int(d["id"]),
            title=str(d["title"]),
            author=str(d.get("author", "")),
            asin=d.get("asin"),
            created_at=str(d.get("created_at", "")),
            tasks=[Task.from_dict(t) for t in d.get("tasks", [])],
            ad_spend=[MoneyEntry.from_dict(e) for e in d.get("ad_spend", [])],
            reviews=[ReviewEntry.from_dict(e) for e in d.get("reviews", [])],
            royalties=[MoneyEntry.from_dict(e) for e in d.get("royalties", [])],
        )
