# Case Law Research Service

Case law search and citator signals for the research platform: a searchable collection of court
decisions, the references that cite each decision, and a signal that summarizes how later cases
have treated it.

## Requirements

- Python 3.11 or later
- Git

## Set up

```powershell
py -m venv .venv
```

```powershell
.venv\Scripts\python -m pip install -r requirements.txt
```

The first command makes `.venv` with the Python that `py` starts, normally the newest installed;
without `py`, use `python -m venv .venv`. `requirements.txt` pins every package, the development
tools included. The service itself isn't installed: the tests find it in `src/` (`pythonpath` in
`pyproject.toml`), and `fastapi dev` loads it from the path it's given.

## Run the tests and checks

```powershell
.venv\Scripts\python -m pytest
```

```powershell
.venv\Scripts\python -m ruff check
```

```powershell
.venv\Scripts\python -m ruff format --check
```

```powershell
.venv\Scripts\python scripts/check_dependencies.py
```

The same checks run in CI on every pull request (`.github/workflows/ci.yml`).

## Run the service

```powershell
.venv\Scripts\python -m fastapi dev src/caselaw/main.py
```

The API docs are at http://127.0.0.1:8000/docs. On first start the service creates `caselaw.db`
and seeds it with synthetic courts, cases, and treatments from the fictional jurisdictions of
Westmark and Calder (`src/caselaw/seed.py`). Delete the file to start over.

Search for cases decided in the first quarter of 2024 that mention a data broker:

```powershell
Invoke-RestMethod "http://127.0.0.1:8000/cases?terms=broker&decided_from=2024-01-01&decided_to=2024-03-31"
```

`decided_from` and `decided_to` are both inclusive. Results are newest decision first, and the
response reports `total`, the number of matching cases across all pages.

Read a case's citator signal:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/cases/CASE-1013/signal
```

## Configuration

Settings come from environment variables prefixed with `CASELAW_` (`src/caselaw/config.py`):

| Variable | Default |
|---|---|
| `CASELAW_DATABASE_URL` | `sqlite:///./caselaw.db` |
| `CASELAW_SEED_ON_STARTUP` | `true` |
| `CASELAW_SEARCH_MAX_LIMIT` | `100` (the largest page a search may ask for) |

## Project layout

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and the decisions in [docs/adr/](docs/adr/).

## Dependencies

Every direct dependency must be listed in `dependency-policy.toml` with its license and approval
reference. `scripts/check_dependencies.py` fails the build when one isn't.

## Contributing

Open a pull request against `main` using the template. Every change needs a linked issue, tests,
and an approving review.
