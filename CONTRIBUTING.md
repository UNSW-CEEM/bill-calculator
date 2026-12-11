# Contributing to bill-calculator

## Development setup

You'll need [uv](https://docs.astral.sh/uv/) and git.

<!-- TODO: fill in the clone URL once the repo is on GitHub (setup step 12). -->

```bash
git clone https://github.com/<org>/bill-calculator.git
cd bill-calculator
uv sync                    # create .venv and install the package with the dev tools
uv run pre-commit install  # run the checks automatically on each commit
```

`pre-commit install` only affects your own copy of the repo, so run it again after every fresh clone.

## Checks

| Task | Command |
| --- | --- |
| Run the tests | `uv run pytest` |
| Run the tests with a coverage report | `uv run pytest --cov` |
| Lint, fixing what can be fixed automatically | `uv run ruff check --fix` |
| Format | `uv run ruff format` |
| Run every pre-commit check on all files | `uv run pre-commit run --all-files` |

When you commit, the pre-commit hooks run ruff and some basic file checks on the staged files. The tests are not part of the hooks, so run them yourself before opening a pull request.

GitHub Actions runs the same pre-commit checks on every push to `main` and every pull request. It also runs the tests on Linux, macOS and Windows, with each Python version from 3.12 to 3.15. The workflow is in `.github/workflows/ci.yml`.

## Dependencies

Add runtime dependencies with `uv add <package>`, and dev tools with `uv add --dev <package>`. Commit `uv.lock` together with `pyproject.toml`.

bill-calculator is BSD-3-Clause licensed, so required dependencies must have permissive licences too, such as MIT, BSD or Apache-2.0. Packages with GPL licences can only be optional extras, which users choose to install separately.

If you upgrade ruff, set the ruff `rev` in `.pre-commit-config.yaml` to the same version.

## Docstrings and comments

Docstrings in this repo use [Google style](https://google.github.io/styleguide/pyguide.html#38-comments-and-docstrings), and ruff checks their format.

- Sections go in this order: `Args`, `Returns`, `Raises`, `I/O Example`.
- Don't repeat types in `Args` or `Returns`: the type hints already give them.
- Give units for every physical quantity where first mentioned in a docstring (kW, kWh, $/kWh).
- State the sign convention wherever positive and negative values mean different things, such as charging and discharging, or import and export.
- Add an `I/O Example` whenever the structure of input data (e.g. DataFrames, dicts) matters. Show a small written-out example of each input and of the result, with `# comments` on any rows that need explaining.
- Public functions need a full docstring. Private helpers (names starting with `_`) only need a short (one-line is usually fine) summary, plus an `I/O Example` if it helps. The exception is a helper that is called from several places or takes flexible arguments: give it a full docstring, with an example that shows the general case.

```python
def calculate_usage_charges(
    net_load: pd.DataFrame, tariff_rates: pd.DataFrame
) -> pd.DataFrame:
    """Calculate each site's usage charge for each interval.

    Args:
        net_load: Energy flow between each site and the grid for each interval,
            in kWh. Positive values are imports from the grid; negative values
            are exports.
        tariff_rates: Import and feed-in rates for each interval, in $/kWh.

    Returns:
        Usage charge for each site and interval, in $. Positive values are costs
        to the customer; negative values are credits for exports.

    I/O Example:
        net_load:
            site_id  interval_end         net_kwh
            A        2025-01-01 12:30:00  -1.5     # exporting excess solar
            A        2025-01-01 18:00:00   0.8

        tariff_rates:
            interval_end         import_rate  feed_in_rate
            2025-01-01 12:30:00  0.30         0.05
            2025-01-01 18:00:00  0.45         0.05

        returns:
            site_id  interval_end         charge_dollars
            A        2025-01-01 12:30:00  -0.075          # credit for exports
            A        2025-01-01 18:00:00   0.36
    """
```

Comments should explain code that isn't obvious from reading it. The reasoning behind a change belongs in the commit message or the pull request description, not in comments.

Write docs, docstrings and comments in Australian English.
