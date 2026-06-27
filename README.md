# csv-sol

csv-sol is a lightweight terminal-based CSV viewer for Linux. It lets you open CSV files, navigate them interactively, and inspect values in a compact table view without leaving the terminal.

It was developed entirely through a vibe-coding approach: rapid iteration, hands-on experimentation, and practical refinement until the experience felt right.

## Features

- Open CSV files directly from the command line
- Render tables with fixed-width columns and ellipsis for long values
- Show headers when available
- Navigate with vim-style keys such as `j`, `k`, `h`, and `l`
- Move through larger files with page navigation using Ctrl+f and Ctrl+b
- Highlight the active cell and show the selected value in a detail pane
- Support headerless CSV files with `--no-header`
- Clear and redraw the screen so the output stays tidy while browsing

## Installation

Using `uv`:

```bash
uv pip install -e .
```

Or install from a built package:

```bash
uv build
pip install dist/csv_sol-0.1.0-py3-none-any.whl
```

## Usage

Run the tool with a CSV file:

```bash
csv-sol examples/sample.csv
```

Optional flag for headerless CSVs:

```bash
csv-sol --no-header data.csv
```

## Keyboard controls

- `j` / `k` : move down / up
- `h` / `l` : move left / right
- Arrow keys: same as `j`, `k`, `h`, `l`
- Ctrl+f / Ctrl+b : page forward / backward
- `q` : quit

## Project structure

```text
csv-sol/
├── pyproject.toml
├── README.md
├── src/
│   └── csv_sol/
│       ├── app.py
│       ├── main.py
│       ├── core/
│       │   ├── csv_reader.py
│       │   ├── models.py
│       │   └── parser.py
│       ├── services/
│       │   └── navigation.py
│       └── ui/
│           ├── keyboard.py
│           ├── renderer.py
│           └── __init__.py
├── tests/
│   ├── test_parser.py
│   ├── test_renderer.py
│   ├── test_keyboard.py
│   └── test_navigation.py
└── examples/
    └── sample.csv
```

## Development

Run tests:

```bash
uv run pytest -q
```

Build the package:

```bash
uv build
```

## Notes

The project is intentionally modular so future enhancements such as filtering, searching, sorting, or richer keyboard commands can be added without rewriting the core experience.
