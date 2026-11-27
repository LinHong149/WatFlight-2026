# WATFlight GV-01

[![CircleCI](https://dl.circleci.com/status-badge/img/circleci/V2nnfAVP1GuvqRttkom1Lo/EGU21HdnAKsbvze2LizBMo/tree/main.svg?style=svg)](https://dl.circleci.com/status-badge/redirect/circleci/V2nnfAVP1GuvqRttkom1Lo/EGU21HdnAKsbvze2LizBMo/tree/main)

Software for GV-01, WATFlight's hydrogen fuel cell electric UAV: the autonomy
stack, SITL simulation and ground software, plus autopilot parameter files.

## Layout

| Path | Contents |
| --- | --- |
| `src/gv01/autonomy` | Mode manager, health monitor, mission supervisor, failsafe logic |
| `src/gv01/sim` | SITL vehicle models, wind and fault injection scenarios |
| `src/gv01/ground` | Telemetry display, mode indication, log capture and replay |
| `params/` | Autopilot parameter files, one per stage and configuration |
| `tests/` | pytest suite |

## Prerequisites

- Python 3.13 (pinned in `.python-version`)
- [uv](https://docs.astral.sh/uv/) for dependency management

Install uv if you don't have it:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Setup

Clone the repo and install dependencies into a local virtual environment:

```bash
uv sync
```

This creates `.venv/` with the project and dev tools (pytest, ruff) from
`uv.lock`. Re-run it after pulling changes to `pyproject.toml` or `uv.lock`.

## Running tests locally

Run the whole suite:

```bash
uv run pytest
```

Run a single file or test:

```bash
uv run pytest tests/test_autonomy.py
```

```bash
uv run pytest tests/test_autonomy.py::test_autonomy_requires_all_health_checks
```

Useful flags:

| Flag | Effect |
| --- | --- |
| `-v` | Show each test name as it runs |
| `-x` | Stop at the first failure |
| `-k <expr>` | Run tests whose name matches `<expr>` |
| `--lf` | Re-run only the tests that failed last time |

Tests live in `tests/` and are named `test_*.py`. Add new ones there; CI
discovers them automatically.

## Linting and formatting

CI fails on lint errors and unformatted code, so run both before pushing:

```bash
uv run ruff check .
```

```bash
uv run ruff format --check .
```

To fix automatically:

```bash
uv run ruff check --fix . && uv run ruff format .
```

## Continuous integration

Every push and pull request runs the `python` job in `.circleci/config.yml` on
CircleCI: dependency install, `ruff check`, `ruff format --check`, then pytest
through CircleCI Smarter Testing (`.circleci/test-suites.yml`). Test results
appear in the job's Tests tab.

To reproduce the CI test run exactly, install the CircleCI CLI and run:

```bash
circleci testsuite run "pytest"
```

Dependency updates arrive weekly as Dependabot pull requests.

## Adding dependencies

```bash
uv add <package>
```

```bash
uv add --dev <package>
```

Commit the updated `pyproject.toml` and `uv.lock` together. Check the licence
of any new dependency before merging (spec SOFT-09).
