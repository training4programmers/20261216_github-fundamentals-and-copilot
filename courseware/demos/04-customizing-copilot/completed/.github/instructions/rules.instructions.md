---
description: Conventions for the deadline rule modules.
applyTo: "src/dockets/services/*_rules.py"
---

# Rule modules

- A rule is a small pure function: values in, values out. No database, no clock, no I/O. Don't
  import `sqlalchemy` or `dockets.repositories` (ADR 0002, checked by `tests/test_conventions.py`).
- Name each step in order in the docstring ("Step 1: ..."), and keep `compute_deadline` the only
  function that calls the steps in sequence.
- Take response periods from a `DeadlineRule`; never write a period such as `21` in a rule module.
- Work in `date` values and calendar days (ADR 0004). Don't convert to a datetime or a time zone.
- Add a test in `tests/test_deadline_rules.py` for every new step or rule: expected dates written
  as `date(...)` literals, with the weekday in a comment when the weekend matters.
