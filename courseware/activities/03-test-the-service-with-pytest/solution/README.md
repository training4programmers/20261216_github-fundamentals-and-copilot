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

## API

Interactive documentation is at http://127.0.0.1:8000/docs while the service runs. Errors are
`application/problem+json` with a `code` (ADR 0002).

| Method and path | Purpose | Errors |
|---|---|---|
| `GET /health` | Returns `{"status": "ok"}` | |
| `GET /courts` | Lists the courts | |
| `GET /courts/{court_id}` | One court | 404 `court_not_found` |
| `GET /cases` | Searches cases; returns `items`, `limit`, `offset`, and `total` | 422 `invalid_search`, `validation_error` |
| `GET /cases/{case_id}` | One case, with its canonical citation | 404 `case_not_found` |
| `GET /cases/{case_id}/citing-references` | The cases that treat this case, newest first | 404 `case_not_found` |
| `GET /cases/{case_id}/signal` | The citator signal and the citing cases that decided it | 404 `case_not_found` |
| `POST /treatments` | Records how one case treats another; returns 201 | 404 `case_not_found`, 422 `self_citation`, `citing_case_predates_cited_case`, `pinpoint_before_first_page`, `validation_error` |

`GET /cases` takes `terms`, `court_id`, `jurisdiction`, `topic`, `decided_from`, `decided_to`,
`limit`, and `offset`. Results are ordered by decision date, newest first.

The signal is one of `negative`, `caution`, `positive`, or `neutral`. The first matching rule decides:

1. `negative`: overruled by a court of the same or a higher level.
2. `caution`: criticized or questioned, or overruled by a lower court.
3. `caution`: distinguished by two or more citing cases.
4. `positive`: followed at least once.
5. `neutral`: anything else.

Record a treatment:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/treatments -ContentType "application/json" -Body '{"citing_case_id": "CASE-1016", "cited_case_id": "CASE-1003", "treatment": "followed", "pinpoint_page": 310}'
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
