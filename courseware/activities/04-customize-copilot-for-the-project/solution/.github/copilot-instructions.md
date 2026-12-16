# Case Law Research Service

FastAPI service (Python 3.11 or later, Pydantic v2, SQLAlchemy 2.1 sync on SQLite) for a legal research platform. It searches court decisions, lists the cases that cite a decision, records treatments, and computes a citator signal. All data is synthetic (Westmark and Calder).

## Commands (Windows, from the repository root)

- Set up: `py -m venv .venv`, then `.venv\Scripts\python -m pip install -r requirements.txt`
- Test: `.venv\Scripts\python -m pytest`
- Lint: `.venv\Scripts\python -m ruff check` and `.venv\Scripts\python -m ruff format --check`
- Dependencies: `.venv\Scripts\python scripts/check_dependencies.py`
- Run: `.venv\Scripts\python -m fastapi dev src/caselaw/main.py`

## Layers (`src/caselaw/`)

- `api/` turns HTTP into service calls and builds responses. It holds no rules.
- `services/` owns the transaction and the rules. Rules are small pure functions in `services/*_rules.py` that run from the `DEFAULT_RULES` tuple in order; the first match decides.
- `repositories/` holds queries and inserts. A repository never commits.
- `domain/` holds shared types: citations, the search query, and the errors the services raise.
- `models.py` holds the tables, `schemas.py` the request and response bodies, `config.py` the `CASELAW_*` settings, `seed.py` the synthetic data.

## Conventions every change follows

- Add or change a route in `api/`, keep the logic in `services/`, and keep queries in `repositories/`.
- A new error is a class in `domain/errors.py`, or a rule code with a title in `REJECTION_TITLES`; `api/errors.py` builds every response.
- Take the current time from the injected `Clock`; never call `datetime.now()`, `date.today()`, or `time.time()`.
- Parse and format citations only in `domain/citations.py`; no other module imports `re`.
- A rules module never imports SQLAlchemy or a repository, and never reads the clock.
- New behavior comes with tests that fail without it, and a line in `README.md` and `CHANGELOG.md`.
- No new dependency unless `dependency-policy.toml` lists it. Test data is synthetic.
- Keep Ruff clean (line length 100) and use type hints on every function.

## Decisions (`docs/adr/`)

- `0001-canonical-citations.md`: citations are stored in one canonical form and handled only in `domain/citations.py`.
- `0002-problem-details-for-errors.md`: every error is `application/problem+json` with a `code`, built in `api/errors.py`.
- `0003-rules-as-pure-ordered-functions.md`: rules take plain views and return a result or `None`.
- `0004-injected-utc-clock.md`: `clock.Clock` is the only source of time, and datetimes are timezone-aware UTC.

`docs/ARCHITECTURE.md` describes the layers and the rule order in detail.
