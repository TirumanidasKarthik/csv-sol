import csv
from pathlib import Path

from csv_sol.core.models import CSVTable


def read_csv(path: str | Path, has_header: bool = True) -> CSVTable:
    table = CSVTable()
    with open(path, newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.reader(handle))

    if not rows:
        return table

    if has_header and rows and len(rows[0]) > 0:
        first_row = rows[0]
        if all(cell.strip() for cell in first_row):
            if len(rows) > 1:
                maybe_header = first_row
                remaining_rows = rows[1:]
                if all(cell != "" for cell in maybe_header):
                    table.headers = maybe_header
                    table.rows = remaining_rows
                    return table

    table.rows = rows
    return table
