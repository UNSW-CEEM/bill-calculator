# bill-calculator

bill-calculator is a Python package, imported as `bill_calculator`, that calculates electricity bills and savings for many different tariff and CER (consumer energy resources) scenarios. The project is at the setup stage and under active development.

<!-- TODO: add the planned structure (e.g. package API, then CLI or scripts, then any UI), and any existing code that will move in. -->

## Commands

- `uv sync`: install the package and dev tools into `.venv`
- `uv run pytest`: run the tests (add `--cov` for a coverage report)
- `uv run ruff check --fix` and `uv run ruff format`: lint and format

Use uv for everything Python-related, never pip or conda.

## Layout

- `src/bill_calculator/`: the package
- `tests/`: pytest tests
- `notes/`: gitignored planning notes, which may not exist in every clone

## Conventions

Follow CONTRIBUTING.md, included here:

@CONTRIBUTING.md

Comments and docstrings are for people using or reading the code. Keep them short, and don't use them to explain your own reasoning or decisions.
