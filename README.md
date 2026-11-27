# KDP Launch Tracker CLI

A local-first command-line tool for KDP authors tracking launch tasks, ad spend, reviews, and royalties per book. Data stays in a JSON file on your machine — no accounts, no API keys, nothing leaves your computer.

Built by **Asdale Dynamics, LLC** (Dylan Asdale, registered nurse turned AI author, Indiana) as part of its open-source small-business and author tools.

## Usage

Install in editable mode:

```bash
pip install -e .
```

Add a book to track:

```bash
kdp-tracker add-book "The Massive AI Manual" --author "Dylan Asdale"
```

List your books:

```bash
kdp-tracker list-books
```

Add a launch task:

```bash
kdp-tracker add-task 1 "Upload ebook file"
kdp-tracker add-task 1 "Set paperback price"
kdp-tracker add-task 1 "Launch Amazon Ads campaign"
```

Mark a task done:

```bash
kdp-tracker done-task 1 1
```

Record ad spend:

```bash
kdp-tracker record 1 ad-spend --amount 47.00 --note "Amazon Ads launch week"
```

Record review count:

```bash
kdp-tracker record 1 reviews --count 12 --note "Weekly check"
```

Record royalties:

```bash
kdp-tracker record 1 royalties --amount 210.00 --note "October royalties"
```

See a report for one book:

```bash
kdp-tracker report 1
```

See full details including every task and entry:

```bash
kdp-tracker show 1
```

Export everything to CSV (opens in Excel, Google Sheets, etc.):

```bash
kdp-tracker export-csv kdp_report.csv
```

Use a different data file:

```bash
kdp-tracker --data-file my_books.json list-books
```

## Commands

| Command | Purpose |
|---------|---------|
| `add-book TITLE [--author NAME] [--asin ID]` | Add a book to track |
| `list-books` | List all tracked books with headline numbers |
| `show ID` | Show full details for one book |
| `add-task ID DESCRIPTION` | Add a launch task to a book |
| `done-task ID TASK_ID` | Mark a launch task as done |
| `record ID ad-spend --amount N [--date D] [--note N]` | Record ad spend for a book |
| `record ID reviews --count N [--date D] [--note N]` | Record review count for a book |
| `record ID royalties --amount N [--date D] [--note N]` | Record royalties for a book |
| `report ID` | Show summary report (spend, royalties, profit, reviews, tasks) |
| `export-csv PATH` | Export all books to CSV |

All data is stored in `kdp_data.json` in the current folder by default, or in the path given with `--data-file`.

## Running the tests

The tracker includes automated tests for the math (royalty estimates, ad spend totals, review gain, task completion):

```bash
python -m pytest
```

## Data format

Data lives in plain JSON, so you can inspect or back it up anytime:

```json
{
  "version": 1,
  "books": [
    {
      "id": 1,
      "title": "The Massive AI Manual",
      "tasks": [{"id": 1, "description": "Upload ebook file", "done": true}],
      "ad_spend": [{"amount": 47.00, "date": "2026-11-01", "note": "Amazon Ads"}],
      "reviews": [{"count": 12, "date": "2026-11-05"}],
      "royalties": [{"amount": 210.00, "date": "2026-11-15"}]
    }
  ]
}
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See [LICENSE](LICENSE).

Credited to Asdale Dynamics, LLC — beginner-friendly AI education, books and guides, and practical tools for authors and small businesses. Learn more at dylanasdale.github.io.
