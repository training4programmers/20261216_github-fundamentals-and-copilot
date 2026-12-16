# ADR 0003: Rules are pure, ordered functions

**Status:** Accepted · 2025-09-30

## Context

The first version of the signal logic queried the database from inside its conditions. Testing a
rule meant building a database, and the order the conditions ran in was an accident of how the code
was laid out.

## Decision

Business rules live in `services/*_rules.py` as small functions that take plain views (frozen
dataclasses) and return a result or `None`. A rule never takes a session, never imports SQLAlchemy
or a repository, and never reads the clock. The service loads what the rules need, builds the views,
and runs the rules from a tuple (`DEFAULT_RULES`); the first rule that matches decides. The order of
the tuple is the documented order of the rules.

## Consequences

- A rule is tested with a list of views and no database.
- Changing the order of the rules changes behavior, so the order is documented in
  `docs/ARCHITECTURE.md` and in the module docstring.
- `tests/test_conventions.py` checks that no rules module imports SQLAlchemy or the repositories.
