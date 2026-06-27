from pathlib import Path

from csv_sol.core.parser import read_csv


def test_read_csv_detects_headers(tmp_path: Path) -> None:
    path = tmp_path / "sample.csv"
    path.write_text("name,age\nAlice,30\nBob,25\n", encoding="utf-8")

    table = read_csv(path)

    assert table.headers == ["name", "age"]
    assert table.rows == [["Alice", "30"], ["Bob", "25"]]


def test_read_csv_can_treat_first_row_as_data(tmp_path: Path) -> None:
    path = tmp_path / "sample.csv"
    path.write_text("name,age\nAlice,30\nBob,25\n", encoding="utf-8")

    table = read_csv(path, has_header=False)

    assert table.headers is None
    assert table.rows == [["name", "age"], ["Alice", "30"], ["Bob", "25"]]
