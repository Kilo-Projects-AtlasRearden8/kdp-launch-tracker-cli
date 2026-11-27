"""Command line interface for the KDP launch tracker."""

import argparse
import csv
import sys
from typing import Optional

from . import __version__
from .math import (
    net_profit,
    review_gain,
    task_stats,
    total_ad_spend,
    total_royalties,
)
from .storage import (
    add_book,
    add_task,
    find_book,
    load,
    mark_task_done,
    parse_date,
    record_ad_spend,
    record_royalties,
    record_reviews,
    save,
)


def _task_line(book: dict) -> str:
    stats = task_stats(book)
    return f"{stats['done']}/{stats['total']} done ({stats['percent']}%)"


def _book_row(book: dict) -> str:
    profit = net_profit(book)
    return (
        f"#{book['id']} {book['title']}"
        f"\n    author: {book['author'] or '-'}  asin: {book['asin'] or '-'}"
        f"\n    tasks: {_task_line(book)}"
        f"\n    ad spend: ${total_ad_spend(book):.2f}  royalties: ${total_royalties(book):.2f}"
        f"\n    net profit: ${profit:.2f}  latest reviews: {book['reviews'][-1]['count'] if book['reviews'] else 0}"
    )


def cmd_add_book(args: argparse.Namespace, data: dict) -> int:
    book = add_book(data, args.title, args.author, args.asin)
    save(args.data_file, data)
    print(f"Added book #{book['id']}: {book['title']}")
    return 0


def cmd_list_books(args: argparse.Namespace, data: dict) -> int:
    if not data["books"]:
        print("No books yet. Add one with: kdp-tracker add-book \"Title\"")
        return 0
    for book in data["books"]:
        print(_book_row(book))
        print()
    return 0


def cmd_show(args: argparse.Namespace, data: dict) -> int:
    book = find_book(data, args.book_id)
    if book is None:
        print(f"No book with id #{args.book_id}")
        return 1
    print(_book_row(book))
    if book["tasks"]:
        print("  tasks:")
        for task in book["tasks"]:
            mark = "[x]" if task["done"] else "[ ]"
            print(f"    {mark} #{task['id']} {task['description']}")
    if book["ad_spend"]:
        print("  ad spend:")
        for entry in book["ad_spend"]:
            print(f"    ${entry['amount']:.2f} on {entry['date']} {entry['note']}")
    if book["reviews"]:
        print("  reviews:")
        for entry in book["reviews"]:
            print(f"    {entry['count']} reviews on {entry['date']} {entry['note']}")
    if book["royalties"]:
        print("  royalties:")
        for entry in book["royalties"]:
            print(f"    ${entry['amount']:.2f} on {entry['date']} {entry['note']}")
    return 0


def cmd_add_task(args: argparse.Namespace, data: dict) -> int:
    task = add_task(data, args.book_id, args.description)
    if task is None:
        print(f"No book with id #{args.book_id}")
        return 1
    save(args.data_file, data)
    print(f"Added task #{task['id']} to book #{args.book_id}: {task['description']}")
    return 0


def cmd_done_task(args: argparse.Namespace, data: dict) -> int:
    if not mark_task_done(data, args.book_id, args.task_id):
        print(f"Could not find task #{args.task_id} on book #{args.book_id}")
        return 1
    save(args.data_file, data)
    print(f"Marked task #{args.task_id} on book #{args.book_id} as done")
    return 0


def _money(entry_type: str) -> callable:
    if entry_type == "ad-spend":
        return record_ad_spend
    if entry_type == "royalties":
        return record_royalties
    raise ValueError(f"Unknown entry type: {entry_type}")


def cmd_record(args: argparse.Namespace, data: dict) -> int:
    try:
        date = parse_date(args.date)
    except ValueError:
        print(f"Invalid date '{args.date}'. Use YYYY-MM-DD.")
        return 1

    if args.kind == "reviews":
        if args.count is None:
            print("reviews requires --count N")
            return 1
        entry = record_reviews(data, args.book_id, args.count, date, args.note)
        if entry is None:
            print(f"No book with id #{args.book_id}")
            return 1
        save(args.data_file, data)
        print(
            f"Recorded {entry['count']} reviews for book #{args.book_id} on {entry['date']}"
        )
        return 0

    if args.amount is None:
        print(f"{args.kind} requires --amount N")
        return 1

    record = _money(args.kind)
    try:
        entry = record(data, args.book_id, args.amount, date, args.note)
    except ValueError:
        print(f"Invalid amount '{args.amount}'.")
        return 1
    if entry is None:
        print(f"No book with id #{args.book_id}")
        return 1
    save(args.data_file, data)
    print(
        f"Recorded {args.kind} of ${entry['amount']:.2f} for book #{args.book_id} on {entry['date']}"
    )
    return 0


def cmd_report(args: argparse.Namespace, data: dict) -> int:
    book = find_book(data, args.book_id)
    if book is None:
        print(f"No book with id #{args.book_id}")
        return 1
    gain = review_gain(book)
    print(f"Report for #{book['id']} {book['title']}")
    print(f"  author: {book['author'] or '-'}   asin: {book['asin'] or '-'}")
    print(f"  launch tasks: {_task_line(book)}")
    print(f"  total ad spend: ${total_ad_spend(book):.2f}")
    print(f"  total royalties: ${total_royalties(book):.2f}")
    print(f"  net profit: ${net_profit(book):.2f}")
    print(f"  review gain: {gain} (latest: {book['reviews'][-1]['count'] if book['reviews'] else 0})")
    return 0


def cmd_export_csv(args: argparse.Namespace, data: dict) -> int:
    with open(args.path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "book_id",
                "title",
                "author",
                "asin",
                "total_ad_spend",
                "total_royalties",
                "net_profit",
                "tasks_done",
                "tasks_total",
                "review_gain",
                "latest_reviews",
            ]
        )
        for book in data["books"]:
            stats = task_stats(book)
            latest = book["reviews"][-1]["count"] if book["reviews"] else 0
            writer.writerow(
                [
                    book["id"],
                    book["title"],
                    book["author"],
                    book["asin"] or "",
                    f"{total_ad_spend(book):.2f}",
                    f"{total_royalties(book):.2f}",
                    f"{net_profit(book):.2f}",
                    stats["done"],
                    stats["total"],
                    review_gain(book),
                    latest,
                ]
            )
    print(f"Exported {len(data['books'])} books to {args.path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="kdp-tracker",
        description="Local-first CLI for KDP authors tracking launch tasks, ad spend, reviews, and royalties per book.",
    )
    parser.add_argument("--version", action="version", version=f"kdp-tracker {__version__}")
    parser.add_argument(
        "--data-file",
        default="kdp_data.json",
        help="Path to the local JSON data file (default: kdp_data.json)",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("add-book", help="Add a book to track")
    p.add_argument("title", help="Book title")
    p.add_argument("--author", default="", help="Author name")
    p.add_argument("--asin", default=None, help="Amazon ASIN")
    p.set_defaults(func=cmd_add_book)

    p = sub.add_parser("list-books", help="List all tracked books")
    p.set_defaults(func=cmd_list_books)

    p = sub.add_parser("show", help="Show full details for one book")
    p.add_argument("book_id", type=int, help="Book id")
    p.set_defaults(func=cmd_show)

    p = sub.add_parser("add-task", help="Add a launch task to a book")
    p.add_argument("book_id", type=int, help="Book id")
    p.add_argument("description", help="Task description")
    p.set_defaults(func=cmd_add_task)

    p = sub.add_parser("done-task", help="Mark a launch task as done")
    p.add_argument("book_id", type=int, help="Book id")
    p.add_argument("task_id", type=int, help="Task id")
    p.set_defaults(func=cmd_done_task)

    p = sub.add_parser("record", help="Record ad spend, reviews, or royalties for a book")
    p.add_argument("book_id", type=int, help="Book id")
    p.add_argument(
        "kind",
        choices=["ad-spend", "reviews", "royalties"],
        help="What to record",
    )
    p.add_argument("--amount", type=float, help="Amount (for ad-spend and royalties)")
    p.add_argument("--count", type=int, help="Review count (for reviews)")
    p.add_argument("--date", default=None, help="Date YYYY-MM-DD (defaults to today)")
    p.add_argument("--note", default="", help="Optional note")
    p.set_defaults(func=cmd_record)

    p = sub.add_parser("report", help="Show a summary report for one book")
    p.add_argument("book_id", type=int, help="Book id")
    p.set_defaults(func=cmd_report)

    p = sub.add_parser("export-csv", help="Export all books to a CSV file")
    p.add_argument("path", help="Output CSV path")
    p.set_defaults(func=cmd_export_csv)

    return parser


def main(argv: Optional[list[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    data = load(args.data_file)
    return args.func(args, data)


if __name__ == "__main__":
    sys.exit(main())
