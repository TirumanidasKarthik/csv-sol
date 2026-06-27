# csv-sol

A modular Python terminal CSV viewer for Linux terminals, developed entirely through a vibe-coding approach.

## Development note

This tool was built by iterating quickly, experimenting in the terminal, and focusing on a fun, practical workflow rather than a rigid planning-first process.

## Goals
- Render CSV data in a terminal-friendly table view
- Show headers when present
- Support vim-style navigation
- Keep the architecture modular for future extensions

## Proposed structure

```text
csv-sol/
├── pyproject.toml
├── README.md
├── src/
│   └── csv_sol/
│       ├── __init__.py
│       ├── main.py
│       ├── app.py
│       ├── cli.py
│       ├── config.py
│       ├── core/
│       │   ├── __init__.py
│       │   ├── csv_reader.py
│       │   ├── models.py
│       │   └── parser.py
│       ├── services/
│       │   ├── __init__.py
│       │   ├── navigation.py
│       │   └── selection.py
│       └── ui/
│           ├── __init__.py
│           ├── renderer.py
│           ├── keyboard.py
│           └── layout.py
├── tests/
│   ├── test_parser.py
│   ├── test_renderer.py
│   └── test_navigation.py
└── examples/
    └── sample.csv
```

## Suggested responsibilities
- core: CSV parsing and data models
- services: navigation and selection behavior
- ui: screen rendering and keyboard handling
- app/cli/main: entry points and wiring

## Next steps
1. Create the package skeleton and entrypoint
2. Implement CSV loading and row/column models
3. Build a basic renderer with headers and scrolling
4. Add vim-style movement keys
5. Extend with filtering, searching, and sorting later
