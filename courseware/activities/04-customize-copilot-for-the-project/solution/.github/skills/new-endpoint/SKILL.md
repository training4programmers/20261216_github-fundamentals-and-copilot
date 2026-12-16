---
name: new-endpoint
description: Add an HTTP endpoint to the Case Law Research Service the way the team does it. Use when asked to add, extend, or expose a route, a read endpoint, or a resource under /cases, /courts, or /treatments.
argument-hint: "METHOD /path and what it returns"
---

# Add an endpoint

Follow these steps in order. Use the endpoint described in the request, and change nothing outside it.

## Read first

1. `docs/ARCHITECTURE.md` and the four decisions in `docs/adr/`.
2. The router nearest the new route in `src/caselaw/api/` (`cases.py`, `courts.py`, or `treatments.py`), its service in `src/caselaw/services/`, and its repository in `src/caselaw/repositories/`.
3. `src/caselaw/schemas.py` and `src/caselaw/domain/errors.py`.

## Steps

1. **Route.** Add the function to the router in `api/`. It takes the service or session through the dependencies in `api/deps.py`, calls one service method, and returns a response model. It holds no rules and builds no error body.
2. **Service.** Add the method to the service in `services/`. It raises an error from `domain/errors.py` when the request can't be honored. A new business rule is a small pure function in a `services/*_rules.py` module, added to its `DEFAULT_RULES` tuple in the documented order (ADR 0003).
3. **Repository.** Put the query in `repositories/`. It never commits and holds no rules.
4. **Schema.** Add the response model to `schemas.py`. Use existing fields and types where they fit.
5. **Errors.** An unknown court or case raises `CourtNotFound` or `CaseNotFound` (404). A rejected request is a 422 with a machine-readable `code` and a title (ADR 0002). Routers never build error bodies.
6. **Time and citations.** Take the time from the injected `Clock` (ADR 0004). Handle citations only through `domain/citations.py` (ADR 0001).
7. **Tests.** Add a test module `tests/test_<resource>_api.py` that calls the endpoint through the `client` fixture, using `tests/conftest.py` and `tests/support.py` as the existing tests do. Cover the success case with specific values, each error `code`, and an unknown id. Follow `.github/instructions/tests.instructions.md`.
8. **Docs.** Add an `Invoke-RestMethod` example for the endpoint under *Run the service* in `README.md`, in the form of the examples there, and a line under `[Unreleased]` in `CHANGELOG.md`. Update `docs/ARCHITECTURE.md` when the endpoint adds a rule or a layer behavior.

## Check

Run `.venv\Scripts\python -m pytest`, `.venv\Scripts\python -m ruff check`, and `.venv\Scripts\python -m ruff format --check`. Report each changed file and anything that departs from a decision.
