# Court Docket Service

FastAPI service that records docket entries and computes response deadlines. Python 3.11 or later,
SQLAlchemy on SQLite, pytest, Ruff. Read `docs/ARCHITECTURE.md` first and follow the ADRs in
`docs/adr/`.

## Commands

Run everything with the Python in `.venv`:

- Tests: `.venv\Scripts\python -m pytest`
- Lint: `.venv\Scripts\python -m ruff check`
- Format check: `.venv\Scripts\python -m ruff format --check`
- Dependencies: `.venv\Scripts\python scripts/check_dependencies.py`
- Run: `.venv\Scripts\python -m fastapi dev src/dockets/main.py`

## Layers

`api/` (HTTP only, no rules) calls `services/`, which calls `repositories/` (queries, no rules),
which use `models.py`. `DocketService` owns every transaction. `config.py` reads `DOCKETS_*`
settings, and `clock.py` is the only source of the current time.

## Rules

- Deadline rules are small ordered pure functions in `services/deadline_rules.py`. Periods come
  from the `DeadlineRule` table in `config.py` (ADR 0002), never from constants in code.
- Rule modules import neither SQLAlchemy nor repositories, and never read the clock.
- Court dates are `date` values, not datetimes (ADR 0004). Deadlines roll past weekends only;
  holidays aren't considered.
- Errors are `application/problem+json` built in `api/errors.py` (ADR 0001). A new rejection
  raises `RuleViolation` or `MatterConflict` with its own code. Existing codes are never renamed.
- Get the time from the injected `Clock` (ADR 0003). Tests use `FrozenClock` from `tests/support.py`.

## Changes

- Every change needs tests, and a bug fix needs a test that fails without it.
- Test data is synthetic: no real parties, courts, or attorneys.
- Add no dependency unless `dependency-policy.toml` approves it.
- Record user-visible changes under `[Unreleased]` in `CHANGELOG.md`.
