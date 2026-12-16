# ADR 0002: Deadline rules live in configuration

**Status:** Accepted · 2025-12-08

## Context

Response periods differ by court and change when a court amends its rules. Paralegals asked for
changes that took a code release each time, and the arithmetic was mixed into the code that talks
to the database, which made it hard to test.

## Decision

- Rule periods live in settings: `Settings.deadline_rules` (`DOCKETS_DEADLINE_RULES`), a table keyed
  by entry type whose values are a rule id, a deadline kind, and the calendar days after service.
- `services/deadline_rules.py` applies the table as pure functions: values in, values out, with no
  database access and no clock. `DocketService` calls it and stores the result.
- The rule id of the table entry that computed a deadline is stored with the deadline.

## Consequences

- Changing a period is a configuration change; the stored `rule` id shows which rule produced each
  existing deadline.
- Rule modules (`services/*_rules.py`) don't import SQLAlchemy or repositories
  (`tests/test_conventions.py`), so their tests need no database.
