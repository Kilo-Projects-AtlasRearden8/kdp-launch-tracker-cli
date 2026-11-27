# STATUS

## What was built

A local-first Python CLI for KDP authors to track launch tasks, ad spend,
reviews, and royalties per book. Data is stored in a local JSON file
(`kdp_data.json` by default) with no accounts, no API keys, and no network
access.

Files:
- `kdp_tracker/__init__.py` — package marker and version
- `kdp_tracker/__main__.py` — run via `python3 -m kdp_tracker`
- `kdp_tracker/models.py` — dataclasses for books, tasks, ad spend, reviews, royalties (JSON serialization)
- `kdp_tracker/storage.py` — load/save the JSON data file, add books/tasks, mark tasks done, record entries, date validation
- `kdp_tracker/math.py` — pure math: total ad spend, total royalties, net profit, review gain, task stats, royalty estimate
- `kdp_tracker/cli.py` — argparse CLI with add-book, list-books, show, add-task, done-task, record, report, export-csv
- `tests/test_math.py` — 16 tests for math helpers
- `tests/test_storage.py` — 7 tests for storage roundtrips and edge cases
- `tests/test_cli.py` — 3 tests for CLI behavior and error handling
- `pyproject.toml` — packaging with `kdp-tracker` console script entry point
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `README.md` — usage instructions with copy-paste commands, credits Asdale Dynamics, LLC
- `idea.md` — quality-gate step 0 (VERDICT: BUILD)
- `STATUS.md` — this file

## How to run it

Install:

```bash
pip install -e .
```

Add a book:

```bash
kdp-tracker add-book "The Massive AI Manual" --author "Dylan Asdale"
```

Add a task and mark it done:

```bash
kdp-tracker add-task 1 "Upload ebook file"
kdp-tracker done-task 1 1
```

Record activity:

```bash
kdp-tracker record 1 ad-spend --amount 47.00 --note "Amazon Ads"
kdp-tracker record 1 reviews --count 12
kdp-tracker record 1 royalties --amount 210.00
```

View a report:

```bash
kdp-tracker report 1
```

Export to CSV:

```bash
kdp-tracker export-csv kdp_report.csv
```

Also runnable as `python3 -m kdp_tracker <command>`.

## Verification results

- `pip install -e .` — succeeds, `kdp-tracker` command available
- `python3 -m pytest` — 26 passed, 0 failed (16 math + 7 storage + 3 CLI)
- End-to-end CLI smoke test — add-book, add-task, done-task, record
  (ad-spend/reviews/royalties), report, export-csv all run correctly; CSV output verified
- Error handling verified — missing `--amount`, missing `--count`, and invalid
  `--date` all produce clean error messages and exit code 1 instead of crashing

## Known gaps

- No delete or edit commands for books, tasks, or entries (mistakes require editing the JSON file directly)
- Single JSON file is not concurrent-safe across multiple processes
- Royalty estimate is a simplified model (price * rate - delivery cost), not a replacement for KDP's actual royalty statements
