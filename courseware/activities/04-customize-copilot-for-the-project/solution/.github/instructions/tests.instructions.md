---
description: Conventions for tests in this service
applyTo: "tests/**"
---

# Test conventions

- Tests are plain `pytest` functions named for the behavior, such as `test_an_unknown_court_is_a_problem_404`, with `-> None` and type hints on every parameter.
- Take shared fixtures (`client`, `session`, `service`, `clock`, `app`, `settings`) from `tests/conftest.py`. Add a new fixture there only when more than one test module needs it.
- Take shared helpers (`FrozenClock`, `treatment_body`, `case_ids`, `view`) from `tests/support.py`, and add a new helper there when two modules need it.
- Test an endpoint through the `client` fixture, not by calling a router function. Assert the status code and the specific fields or `code` in the body.
- Time is the `FrozenClock` fixture. Never read the real time in a test.
- Assert specific values (an id, a code, a count), not only that a response exists.
- One behavior per test.
- Test data is synthetic: use the seeded cases (`CASE-10xx`) and courts, or invent fictional ones. No real cases, people, or companies.
- An error response is a problem document: check `status_code`, the `application/problem+json` content type where it matters, and `code`.
