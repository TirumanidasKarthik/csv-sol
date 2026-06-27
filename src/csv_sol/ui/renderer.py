import os
from dataclasses import dataclass, field
from typing import List

from csv_sol.core.models import CSVTable
from csv_sol.services.navigation import ViewState


@dataclass
class TablePreview:
    lines: List[str]
    warnings: List[str] = field(default_factory=list)
    truncated_rows: bool = False
    truncated_columns: bool = False


def _get_terminal_width() -> int:
    try:
        return int(os.get_terminal_size().columns)
    except OSError:
        return 80


def render_table(table: CSVTable, max_rows: int = 100, max_cols: int = 10, start_row: int = 0) -> TablePreview:
    lines: List[str] = []
    warnings: List[str] = []
    truncated_rows = len(table.rows) > max_rows
    truncated_columns = table.column_count > max_cols

    if truncated_rows or truncated_columns:
        warnings.append("Preview is limited to 10 rows and 10 columns.")

    visible_headers = table.headers[:max_cols] if table.headers else None
    start_index = max(0, start_row)
    visible_rows = table.rows[start_index : start_index + max_rows]

    default_cell_width = 12
    terminal_width = _get_terminal_width()
    separator_width = 3 * max(1, max_cols - 1)
    estimated_width = max_cols * default_cell_width + separator_width

    if estimated_width > terminal_width:
        while max_cols > 1 and estimated_width > terminal_width:
            default_cell_width = max(4, default_cell_width - 1)
            estimated_width = max_cols * default_cell_width + separator_width

    def format_cell(value: str, width: int) -> str:
        if len(value) > width:
            return value[: max(0, width - 3)] + "..."
        return value.ljust(width)

    def format_row(values: List[str]) -> str:
        normalized = values[:max_cols]
        return " | ".join(format_cell(value, default_cell_width) for value in normalized)

    if visible_headers is not None:
        lines.append(format_row(visible_headers))

    for row in visible_rows:
        visible_cells = row[:max_cols]
        lines.append(format_row(visible_cells))

    return TablePreview(
        lines=lines,
        warnings=warnings,
        truncated_rows=truncated_rows,
        truncated_columns=truncated_columns,
    )


def render_with_cursor(table: CSVTable, state: ViewState, max_rows: int = 100, max_cols: int = 10) -> List[str]:
    start_row = max(0, state.start_row)
    preview = render_table(table, max_rows=max_rows, max_cols=max_cols, start_row=start_row)
    lines = preview.lines[:]

    if not lines:
        return []

    def highlight_cell(text: str) -> str:
        return f"\033[7m{text}\033[0m"

    header_offset = 1 if table.headers else 0
    visible_row = state.row - start_row

    if table.headers:
        parts = lines[0].split(" | ")
        if state.col < len(parts):
            parts[state.col] = highlight_cell(parts[state.col])
        lines[0] = " | ".join(parts)

    for row_index, line in enumerate(lines[header_offset:], start=0):
        parts = line.split(" | ")
        if 0 <= visible_row < len(table.rows) and row_index == visible_row and state.col < len(parts):
            parts[state.col] = highlight_cell(parts[state.col])
        lines[row_index + header_offset] = " | ".join(parts)

    return lines
