# Identifying Edge Cases and Improving Coverage

An edge case is an input at or past the limit of a rule, such as a deadline that falls on a weekend or a search with no results. [Demo 03](../../demos/03-tests-and-docs/) turns an edge-case list into a parametrized test, and [Activity 03](../../activities/03-test-the-service-with-pytest/) applies the same steps to the citator rules.

---

## Ask for edge cases from the rules

Copilot invents edge cases from the code it sees, which covers what the code already handles. Ask for cases from the specification instead, and attach the files that hold it: the module with the docstring, the README section, the ADR, or the rule table.

```text
Using the rules in the module docstring of src/dockets/services/deadline_rules.py and in docs/adr/0004-court-dates-are-calendar-dates.md, list the edge cases for compute_deadline as a table: input, expected result, and the rule that gives it. Don't write code yet.
```

Review the list before any test exists. Remove cases the rules don't support, add cases Copilot missed, and then ask for the tests.

Common edge cases:

- **Boundaries:** the last valid value and the first invalid one (an entry filed on the day the matter opened, and the day before).
- **Empty and missing:** no rows, a missing optional field, a null service date.
- **Calendar effects:** weekends, month and year ends, a leap day, a period that crosses a holiday the rules don't mention.
- **State:** a closed matter, a duplicate key, a record that already exists.
- **Types and ranges:** zero, negative, and very large numbers; empty and very long strings.

---

## Parametrized tests

`@pytest.mark.parametrize` turns a table of edge cases into one test per row, each reported separately:

```python
@pytest.mark.parametrize(
    ("served_on", "due_on"),
    [
        (date(2026, 4, 7), date(2026, 4, 28)),   # Tuesday + 21 days: Tuesday
        (date(2026, 3, 7), date(2026, 3, 30)),   # Saturday + 21 days: Saturday, rolls to Monday
        (date(2026, 4, 12), date(2026, 5, 4)),   # Sunday + 21 days: Sunday, rolls to Monday
    ],
)
def test_answer_deadline_rolls_past_the_weekend(served_on: date, due_on: date) -> None:
    deadline = compute_deadline("complaint", served_on, RULES)

    assert deadline is not None
    assert deadline.due_on == due_on
```

Ask for this shape when many cases share one behavior. Each row's expected value should come from the specification or a hand calculation, not from running the code and pasting its output.

---

## A test fails: is the code or the test wrong?

When a generated edge-case test fails, don't let Copilot "fix" it until you know which side is wrong.

1. Find the rule: the docstring, the README, an ADR, the requirement.
2. Work the case by hand from the rule.
3. If the code disagrees with the rule, the code has a bug. Keep the test and fix the code.
4. If the test disagrees with the rule, the test is wrong. Correct the expected value.
5. If the rule is silent or ambiguous, the specification needs a decision. Ask the owner, record the answer in the documentation, and then settle the test.

Give Copilot the verdict in your follow-up: "The rule says a Sunday result moves to Monday; the code returns Sunday. Fix the code and keep the test." Without that, a model may edit the test to match the code, and the test then asserts the bug as expected behavior.

Test Explorer also offers a Copilot fix when you hover over a failing test. Its proposal can change the test, the code, or both, so make the same decision before you keep it.

For the exam: GH-300 material also fixes failing tests with `/fixTestFailure` in the Chat view.

---

## Measure coverage

Coverage shows which code the tests execute. With the `pytest-cov` plugin:

```powershell
.venv\Scripts\python -m pytest --cov=caselaw --cov-branch --cov-report=term-missing -q
```

The report lists each file with its statements, misses, branch figures, and the missing line numbers. The labs install `pytest-cov` from `requirements.txt`; other projects add it as a dependency.

- **Line coverage** counts statements that ran. An `if` with no `else` counts as fully covered when its body runs in every test, even though no test takes the path that skips it.
- **Branch coverage** (`--cov-branch`) also counts whether each decision went both ways, so it reports that skipped path.

Use `term-missing` to turn gaps into prompts. Attach the file the report names:

```text
The report lists uncovered lines in src/caselaw/api/errors.py. Read those lines and propose tests for the behavior they implement. For each test, say what rule it checks.
```

A coverage percentage doesn't show these gaps:

- A line can execute without any assertion about its result. A test with no assertions still raises coverage.
- It can't tell you a case is missing. A branch that handles the wrong condition is fully covered.
- A high number can be reached with tautological tests, so judge the tests (see [Generating Unit Tests](01-generating-unit-tests.md)).

Use coverage to find untested code, and don't set a target for Copilot to reach: it writes tests that execute lines without checking a rule.

---

## Security and performance suggestions

Copilot can review code for security and performance problems when you ask, and the output is a set of claims to verify.

```text
Review #selection for security problems. Consider input validation, SQL injection, and information leaked in error responses. For each finding give the line, the risk, and a fix. Say so if you find nothing.
```

```text
Review #selection for performance problems. Look for queries inside loops and for data loaded but not used. For each finding, explain how it scales with the number of rows.
```

Typical findings and how to verify them:

| Suggestion | Check |
|---|---|
| Validate input with a Pydantic constraint | Add a test that sends an invalid value and expects 422 |
| SQL built with string formatting is injectable | Confirm the code uses SQLAlchemy parameters or the ORM; ask for the line that concatenates, if any |
| N+1 queries: one query per row in a loop | Log or count queries in a test with a known row count; replace with one joined or batched query and compare |
| Error detail exposes internals | Request a failing case and read the response body |

Reject suggestions that don't apply to the code (a model may warn about injection in code that uses the ORM), and prefer a failing test that demonstrates the problem before you change code. Treat "no issues found" as one reviewer's opinion. Copilot's review doesn't replace code scanning or a security review.

---

## Summary

- Give Copilot the specification, ask for an edge-case table before any test, and review the table first.
- Cover boundaries, empty and missing values, calendar effects, state, and ranges, and use `parametrize` when cases share a behavior.
- When a test fails, decide from the rule whether the code or the test is wrong, and tell Copilot the verdict.
- Run `.venv\Scripts\python -m pytest --cov=caselaw --cov-branch --cov-report=term-missing`. Line coverage counts executed statements, and branch coverage counts decisions taken both ways.
- Coverage can't show missing cases or weak assertions. Use it to find untested code, and don't ask Copilot to reach a target.
- Ask for security and performance reviews, then verify each suggestion with a test or a measurement before changing code.
