from csv_sol.core.models import CSVTable
from csv_sol.services.navigation import ViewState
from csv_sol.ui.renderer import render_table, render_with_cursor


def test_render_table_with_headers() -> None:
    table = CSVTable(headers=["name", "age"], rows=[["Alice", "30"]])

    preview = render_table(table)

    assert preview.lines[0] == "name  | age  "
    assert preview.lines[1] == "Alice | 30   "
    assert preview.warnings == []


def test_render_table_warns_when_limits_are_breached() -> None:
    headers = [f"col{i}" for i in range(11)]
    rows = [[f"r{row}-c{col}" for col in range(11)] for row in range(11)]
    table = CSVTable(headers=headers, rows=rows)

    preview = render_table(table, max_rows=10, max_cols=10)

    assert len(preview.lines) == 11
    assert preview.truncated_rows is True
    assert preview.truncated_columns is True
    assert preview.warnings == ["Preview is limited to 10 rows and 10 columns."]


def test_render_with_cursor_marks_selected_cell() -> None:
    table = CSVTable(headers=["name", "age"], rows=[["Alice", "30"]])
    state = ViewState(row=0, col=1)

    lines = render_with_cursor(table, state, max_rows=10, max_cols=10)

    assert lines[0].startswith("name")
    assert "\033[7m30   \033[0m" in lines[1]


def test_render_table_headerless_keeps_first_row_visible() -> None:
    table = CSVTable(rows=[["name", "age"], ["Alice", "30"]])

    preview = render_table(table)

    assert preview.lines[0] == "name  | age  "
    assert preview.lines[1] == "Alice | 30   "


def test_render_with_cursor_follows_selected_row() -> None:
    table = CSVTable(rows=[["row0", "0"], ["row1", "1"], ["row2", "2"]])
    state = ViewState(row=2, col=0)

    lines = render_with_cursor(table, state, max_rows=3, max_cols=2)

    assert any("row2" in line for line in lines)
