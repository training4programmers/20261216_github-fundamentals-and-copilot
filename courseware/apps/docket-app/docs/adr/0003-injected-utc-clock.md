# ADR 0003: An injected UTC clock

**Status:** Accepted · 2025-03-03

## Context

Recorded timestamps and every "from today" query must be testable, and naive datetimes mixed with
aware ones raised `TypeError` at run time.

## Decision

- `clock.Clock` is the only source of the current time. `create_app` takes a clock and services
  receive it. Production uses `SystemClock`; tests use `FrozenClock` from `tests/support.py`.
- Every datetime is timezone-aware **UTC**; `models.UTCDateTime` stores UTC and returns aware values.
- "Today" for a query is the UTC date of the clock's current time.

## Consequences

- No code outside `clock.py` calls `datetime.now()`, `datetime.utcnow()`, `date.today()`, or
  `time.time()` (`tests/test_conventions.py`).
- Tests set the time explicitly and move it with `FrozenClock.advance`.
