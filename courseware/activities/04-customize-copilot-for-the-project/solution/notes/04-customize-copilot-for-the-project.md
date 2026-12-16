# Activity 04 notes: customizing Copilot for the project

## Repository instructions

The generated `.github/copilot-instructions.md` ran to 94 lines. Corrections before saving:

- It said tests run with `pytest` and installs use `poetry`. The service's commands are `.venv\Scripts\python -m pytest` and `.venv\Scripts\python -m pip install -r requirements.txt`; changed both.
- It listed a `utils/` package and a `controllers/` layer. Neither exists; the layers are `api/`, `services/`, `repositories/`, `domain/`, and `models.py`.
- It said errors are raised with `HTTPException`. ADR 0002 says `api/errors.py` builds every error response and routers build no error bodies; rewrote the line.
- It copied the full text of ADR 0004. Replaced each ADR with one pointer line.
- It claimed 100% test coverage is required. Nothing in the repository says so; removed.

Trimmed to 39 lines.

## Evidence the customizations were applied

- Repository instructions: in a new Ask chat with no files attached, "Where should a new service method get the current time, and how should it report a case that doesn't exist? Name the instruction file your answer follows." answered `clock.Clock`, named ADR 0004, and warned against `datetime.now()`. It said to raise `CaseNotFound` and let `api/errors.py` build the problem-details response (ADR 0002), and named `.github/copilot-instructions.md`. The **Completed *n* steps** line listed `copilot-instructions.md`.
- Path-specific instructions: in a new Ask chat with `tests/test_courts_api.py` attached, "Write one more test for tests/test_courts_api.py that checks GET /courts/{court_id} for a court the existing tests don't cover. Name the instruction files you followed." picked `CD-SUP` and produced a function with `-> None`, the `client` fixture, and assertions on the name, `jurisdiction`, and `level` 3. It named `tests.instructions.md`, and the **Completed *n* steps** line listed it. The test followed every rule; it wasn't added to the file.
- Skill: typing `/` listed `new-endpoint`. `/new-endpoint GET /cases/{case_id}/cited-references: the cases that this case treats, newest decision first, 404 case_not_found for an unknown case` answered with the route in `api/cases.py`, a service method on `CaseService`, a query in `repositories/treatments.py`, a schema, a 404 from `CaseNotFound`, tests through `client`, an `Invoke-RestMethod` example under *Run the service* in the README, and a CHANGELOG line, in that order.
- Custom agent: `adr-reviewer` appeared in the agents dropdown. It has no edit tools, and its answer proposed fixes in words only.

## Reviewer findings on a sample change

Change: in `src/caselaw/api/cases.py`, `citing_references` was edited to build `citing_case_citation` with `" ".join(citing.citation.split())`. With the change in place, `.venv\Scripts\python -m pytest -q` still showed `42 passed`: the only citation rule `tests/test_conventions.py` checks is that no module other than `domain/citations.py` imports `re`.

- `src/caselaw/api/cases.py:75`, ADR 0001: the router splits the citation and joins the parts again, which formats citation text outside `domain/citations.py`. The stored citation is already canonical, so the router should pass it through unchanged.
- No other violations in the file.

The edit was undone after the review.
