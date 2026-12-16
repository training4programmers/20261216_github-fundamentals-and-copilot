# Generating Unit Tests

Copilot generates tests from the code and the files you attach, and a generated test can pass while asserting nothing useful. [Demo 03](../../demos/03-tests-and-docs/) generates and judges tests live, and [Activity 03](../../activities/03-test-the-service-with-pytest/) has you do the same in the Case Law Research Service.

---

## Ask for the tests you want

A request such as "write tests for this" leaves the framework, the file, the style, and the cases open. Name them:

- **Framework and command:** pytest, run with `.venv\Scripts\python -m pytest -q`.
- **Target:** the function or route. Select it and refer to it as `#selection`, or attach its file: type `#` in the chat box and pick the file, or use **Add Context**, or drag the file into the chat.
- **Location:** the test file, following the project's layout (`tests/test_<module>.py`).
- **Conventions:** fixtures and helpers the project already has, such as a frozen clock and request-body builders.
- **Cases:** the behaviors to cover, taken from the documented rules.

```text
Write pytest tests for compute_deadline in src/dockets/services/deadline_rules.py. Put them in tests/test_deadline_rules.py and follow the parametrize style already there. Cover a due date that crosses a month end and a service date on a Sunday. Don't change the existing tests or the source file.
```

Attach an existing test file as the model to follow. Copilot then reuses the project's imports, naming, and fixtures instead of inventing its own. Project instructions can state the standing rules (see [Repository and Path-Specific Custom Instructions](../module-04-cli-customization-and-team-management/05-custom-instructions.md) in Module 4); a path-specific instruction for `tests/**` applies them to chat and agent requests that involve test files, though not to inline suggestions.

VS Code's Local harness offers `/tests` for this work. `/setupTests`, which sets up a test framework, is available when it appears in the session's slash-command list (type `/` in the chat box). The default Copilot harness doesn't document `/tests`, so put the framework, target, and cases in the prompt, as above.

For the exam: GH-300 material sets up a test framework with `/setupTests` and generates tests with `/tests`.

---

## pytest basics for judging output

To judge generated tests, read these pytest constructs:

```python
def test_a_saturday_result_moves_to_monday() -> None:
    assert roll_past_weekend(date(2026, 4, 18)) == date(2026, 4, 20)
```

- A test is a function whose name starts with `test_`, in a file named `test_*.py`. A plain `assert` states the expectation; pytest shows both sides when it fails.
- A **fixture** is a function marked `@pytest.fixture` that supplies a value to tests that name it as a parameter. A project's `conftest.py` holds shared ones, such as a `client` or a `clock`.
- `@pytest.mark.parametrize` runs one test body over a table of inputs and expected outputs.
- `pytest.raises(SomeError)` asserts that code raises.
- A **frozen clock** is a test double that returns a fixed time, so a test about "today" gives the same answer every day.

Run one test file while you work with `.venv\Scripts\python -m pytest -q tests/test_deadline_rules.py`, and the full suite before you accept anything.

---

## Judge generated tests

Apply these checks before keeping a generated test.

1. **Would it fail if the code were wrong?** Change the code temporarily (flip a comparison, alter a constant) and see whether a test fails, or read each assertion and name the bug it would catch. Delete a test that passes against any implementation.
2. **Are the assertions specific?** Compare against the value the rule gives, such as the exact due date, not `is not None` or `status_code < 500`.
3. **Does it copy the implementation?** A test that recomputes the expected value with the same logic as the code (`assert result == served_on + timedelta(days=21)`, when the code does the same) repeats the code's mistakes. Derive expected values from the specification or from a worked example.
4. **Does it test the code, or a mock of the code?** A test that mocks the function under test and asserts the mock's return value tests nothing.
5. **Is it independent and repeatable?** It doesn't depend on test order, the real clock (a test that fails on weekends or after midnight), the network, or shared state.
6. **Does the name say the behavior?** A name such as `test_a_saturday_result_moves_to_monday` tells a reader what broke when it fails.
7. **Does it follow the project's style?** Helpers, fixtures, and layout match the neighbors.
8. **Does it repeat an existing test?** A second test of the same input and outcome catches nothing new, so delete it.

A tautology looks like this:

```python
def test_compute_deadline():
    result = compute_deadline("motion", date(2026, 4, 7), RULES)
    assert result == compute_deadline("motion", date(2026, 4, 7), RULES)
```

The expected value comes from the code under test, so the test passes whatever the code does. Assert the due date the rule gives instead: `assert result is not None` and `assert result.due_on == date(2026, 4, 21)`.

When you reject a test, tell Copilot why: "Assert the exact due date from the rule, not that a deadline exists."

---

## Integration tests through the HTTP API

Unit tests check rules in isolation. An integration test sends a real request through the routes, services, repositories, and an in-memory database, and checks the response. FastAPI's `TestClient` does this without a running server:

```python
from fastapi.testclient import TestClient

from tests.support import entry_body


def test_recording_a_motion_returns_its_deadline(client: TestClient) -> None:
    response = client.post("/matters/MAT-1001/entries", json=entry_body())

    assert response.status_code == 201
    body = response.json()
    assert body["entry"]["entry_type"] == "motion"
    assert body["deadline"]["due_on"] == "2026-04-21"
```

The `client` fixture builds the app with an in-memory database and a frozen clock, and `entry_body` is a helper that builds a valid request with overrides. Ask Copilot to use both:

```text
Add integration tests for POST /matters/{matter_id}/entries in tests/test_entries_api.py. Use the client fixture and the entry_body helper from tests/support.py. Cover a 404 for an unknown matter and a 422 for an unknown entry type, and assert the error code in the response body.
```

Check the HTTP status, the error `code`, and the body fields the contract promises; a status check alone passes on the wrong error.

---

## Summary

- Name the framework, target, file, conventions, and cases when asking for tests, and attach an existing test file as the style to follow.
- Read pytest at the level of assertions, fixtures, `parametrize`, `pytest.raises`, and a frozen clock.
- Judge each test by whether it would fail if the code were wrong, whether the assertions are specific, and whether it avoids copying the implementation's logic.
- Reject tautologies, repeats of existing tests, tests of mocks, and tests that depend on the real clock or on order.
- Test routes with `TestClient` and the project's `client` fixture, and assert status, error code, and body.
- Run the full suite before accepting generated tests.
