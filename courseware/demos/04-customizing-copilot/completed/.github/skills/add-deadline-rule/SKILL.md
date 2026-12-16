---
name: add-deadline-rule
description: Adds a deadline rule for a docket entry type the service doesn't yet give a deadline. Use when asked to add, create, or configure a response deadline for an entry type.
argument-hint: <entry_type> <deadline_kind> <days_after_service>
---

# Add a deadline rule

Arguments: the entry type, the deadline kind, and the calendar days after service. Ask for any
that are missing. The entry type must be a member of `EntryType` in `src/dockets/domain/entry_types.py`.

1. Read `docs/adr/0002-deadline-rules-in-configuration.md`. A new rule is a table entry, so don't
   edit `services/deadline_rules.py`.
2. Add the entry to `default_deadline_rules()` in `src/dockets/config.py`. Name the rule
   `<stem>-<days>d`, where the stem is the deadline kind without `_due`, as the existing rules do.
3. In `tests/test_deadline_rules.py`, add a row for the new rule to
   `test_each_entry_type_counts_from_the_service_date`, with the expected date as a `date(...)`
   literal. If the entry type is in `test_other_entry_types_create_no_deadline`, remove it there.
4. Add a row for the rule to the tables in `README.md` and `docs/ARCHITECTURE.md`.
5. Add an entry under `[Unreleased]` in `CHANGELOG.md`.
6. Run `.venv\Scripts\python -m pytest`, `.venv\Scripts\python -m ruff check`, and
   `.venv\Scripts\python -m ruff format --check`, and fix what fails.
7. Report each file changed and the due date the new test expects.
