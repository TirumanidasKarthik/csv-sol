import argparse
import os
import sys
from pathlib import Path


CLEAR_SCREEN = "\033[2J\033[H"

from csv_sol.core.csv_reader import read_csv
from csv_sol.services.navigation import ViewState
from csv_sol.ui.keyboard import key_to_action
from csv_sol.ui.renderer import render_table, render_with_cursor


try:
    import termios
    import tty
except ImportError:  # pragma: no cover
    termios = None
    tty = None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="View CSV files in the terminal")
    parser.add_argument("path", nargs="?", help="Path to a CSV file")
    parser.add_argument("--no-header", action="store_true", help="Treat the first row as data instead of a header")
    return parser


def _get_terminal_height() -> int:
    try:
        return max(5, int(os.get_terminal_size().lines) - 6)
    except OSError:
        return 18


def _read_key() -> str:
    if termios is None or tty is None:
        return input("Move or press q to quit: ").strip().lower()

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd)
        first = sys.stdin.read(1)
        if first == "\x1b":
            second = sys.stdin.read(1)
            third = sys.stdin.read(1)
            if second == "[" and third in "ABCD":
                mapping = {"A": "arrowup", "B": "arrowdown", "C": "arrowright", "D": "arrowleft"}
                return mapping[third]
            return first.lower()
        if first in {"\x04", "\x02", "\x06"}:
            return first
        return first.lower()
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if not args.path:
        parser.error("a CSV file path is required")

    csv_path = Path(args.path)
    if not csv_path.exists():
        parser.error(f"file not found: {csv_path}")

    table = read_csv(csv_path, has_header=not args.no_header)
    max_rows = min(_get_terminal_height(), max(1, len(table.rows)))
    preview = render_table(table, max_rows=max_rows, max_cols=10)

    state = ViewState()
    max_cols = min(10, max(1, table.column_count))
    state.clamp(len(table.rows), max_cols)

    while True:
        sys.stdout.write(CLEAR_SCREEN)
        sys.stdout.flush()
        for line in render_with_cursor(table, state, max_rows=max_rows, max_cols=10):
            print(line)
        for warning in preview.warnings:
            print(f"Warning: {warning}")
        print(f"\nCursor: row {state.row + 1}, col {state.col + 1}")

        if table.headers and state.col < len(table.headers):
            header = table.headers[state.col]
            value = ""
            if 0 <= state.row < len(table.rows):
                value = table.rows[state.row][state.col] if state.col < len(table.rows[state.row]) else ""
            print(f"Selected header: {header}")
            print(f"Selected value: {value}")
        else:
            if 0 <= state.row < len(table.rows):
                value = table.rows[state.row][state.col] if state.col < len(table.rows[state.row]) else ""
                print(f"Selected value: {value}")

        print("Keys: j/k up/down, h/l left/right, Ctrl+f/Ctrl+b page, q quit")

        key = _read_key()
        if key in {"q", "quit"}:
            confirm = input("Really quit? [y/N]: ").strip().lower()
            if confirm in {"y", "yes"}:
                break
            continue

        action = key_to_action(key)
        if action == "down":
            state.move_down()
            if state.row >= state.start_row + max_rows:
                state.start_row = state.row - max_rows + 1
        elif action == "up":
            state.move_up()
            if state.row < state.start_row:
                state.start_row = state.row
        elif action == "right":
            state.move_right()
        elif action == "left":
            state.move_left()
        elif action == "page_forward":
            state.page_forward(max_rows)
            state.row = min(state.row + max_rows, len(table.rows) - 1)
        elif action == "page_backward":
            state.page_backward(max_rows)
            state.row = max(0, state.row - max_rows)
        state.clamp(len(table.rows), max_cols)
        state.start_row = min(state.start_row, max(0, len(table.rows) - max_rows))
