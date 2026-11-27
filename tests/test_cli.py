"""CLI-level tests for kdp_tracker.cli using a temporary data file."""

from kdp_tracker.cli import main


def _run(args, tmp_path):
    data_file = tmp_path / "cli_data.json"
    return main(["--data-file", str(data_file)] + args), data_file


def test_add_book_then_report(tmp_path, capsys):
    code, data_file = _run(["add-book", "The Massive AI Manual", "--author", "Dylan Asdale"], tmp_path)
    assert code == 0
    code, _ = _run(["report", "1"], tmp_path)
    assert code == 0
    out = capsys.readouterr().out
    assert "The Massive AI Manual" in out
    assert "net profit" in out


def test_record_missing_amount_errors(tmp_path, capsys):
    code, _ = _run(["add-book", "Book One"], tmp_path)
    assert code == 0
    code, _ = _run(["record", "1", "ad-spend"], tmp_path)
    assert code == 1
    out = capsys.readouterr().out
    assert "requires --amount" in out


def test_record_invalid_date_errors(tmp_path, capsys):
    code, _ = _run(["add-book", "Book One"], tmp_path)
    assert code == 0
    code, _ = _run(["record", "1", "ad-spend", "--amount", "5.00", "--date", "not-a-date"], tmp_path)
    assert code == 1
    out = capsys.readouterr().out
    assert "Invalid date" in out


def test_export_csv_creates_file(tmp_path):
    code, data_file = _run(["add-book", "Book One"], tmp_path)
    assert code == 0
    csv_path = tmp_path / "out.csv"
    code, _ = _run(["export-csv", str(csv_path)], tmp_path)
    assert code == 0
    assert csv_path.exists()
    content = csv_path.read_text()
    assert "Book One" in content
