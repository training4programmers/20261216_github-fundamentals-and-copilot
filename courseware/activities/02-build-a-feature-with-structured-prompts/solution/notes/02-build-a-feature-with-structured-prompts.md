# Notes: build a feature with structured prompts

## Task 1: the zero-shot prompt

Prompt: "Add an endpoint that returns a formatted citation for a case, full or short."

What it guessed that the team's examples and ADRs contradict:

- Put the formatting in the router, with an f-string, instead of `domain/citations.py` (ADR 0001 says only that module formats citations).
- Built the full form as `Title (Court Year), 191 Wm. 77`, in the wrong order, with the court abbreviation on every case.
- Made the pin optional for the short form and returned a blank page number.
- Raised `HTTPException(status_code=400)` for bad input; ADR 0002 wants problem details with a code.
- Used a path parameter for the style (`/cases/{id}/citation/short`).
- Added a new `re` pattern to split the title (the conventions test forbids `re` outside `domain/citations.py`).

## Task 2: the structured prompt

Constraints I found, with their sources:

- Only `domain/citations.py` parses or formats citations (ADR 0001), and it's the only module that imports `re` (`tests/test_conventions.py`).
- `api/errors.py` builds every error response as problem details with a `code`, and routers build none (ADR 0002).
- `api/` turns HTTP into service calls and holds no rules (`docs/ARCHITECTURE.md`).
- A new package needs an approved entry (`dependency-policy.toml`), so the formatters use only the standard library.

Prompt: goal (the two formatters, their errors, and their tests), context (`domain/citations.py`, `domain/errors.py`, ADRs 0001 and 0002, attached and named by path), the constraints above, the eight examples pasted as-is, and the output format (one block per file, then the tests).

What came back right: both formatter shapes, `PinpointRequired` and `PinpointBeforeFirstPage` in `domain/errors.py` with their codes, and a parametrized test per form. Example 4 failed on the first run.

Task 1 guesses the structured answer no longer made: formatting in the router, the wrong order of the full form, the optional short-form pin, the 400 error, and the new `re` pattern. The court abbreviation guess survived for the Calder supreme court (Example 4).

## Task 3: the endpoint and iteration

- Endpoint follow-up, with `services/case_service.py`, `api/cases.py`, and `schemas.py` attached: it returned the service method, the response schema, the route, and endpoint tests.
- The route returned 400 for an unknown style through a manual check. I removed the check with inline chat and typed `style` as `Literal["full", "short"]`, which FastAPI rejects with a 422.
- `test_full_citation_formatter` failed for Example 4: the formatter added `Cald.` to the parenthetical. Follow-up: "Example 4 shows year only when the reporter equals the court abbreviation. Fix the formatter and keep everything else."
- The conversation then rewrote the tests to match its wrong output. I started a new chat with the Task 2 prompt, the correction as a constraint, and the failing test file attached.
- Added CASE-1017 (Calder Court of Appeals) as a formatter test: `Ashgrove v. Penrose Hauling Ltd., 17 Cald. App. 2d 340 (Cald. Ct. App. 2020)`. It passed.
- Final: all tests pass (`test_case_citation.py`: 17 tests).

## Task 4: model comparison

Prompt, with no files attached and the `Citation` class and Examples 5 to 8 pasted below it: "Write only format_short_citation for domain/citations.py from Examples 5 to 7 below, including the pinpoint checks. Example 8 shows that a pin before the case's first page is rejected in every style. Use only what's in this prompt, and read no files." **Completed *n* steps** showed that neither model read `citations.py`.

| | Fast model | Reasoning model |
|---|---|---|
| Matches Examples 5 to 7 and rejects an early pin (Example 8) | Missed the first-page check on the pin | Yes, including both pin checks |
| Time | a few seconds | about 20 seconds |
| Cost | Low cost tier; the reply used a fraction of a credit | High cost tier; the reply used several times the fast model's credits |

Recommendation: the fast model for a formatter with examples this clear, checked against the tests; the reasoning model when a change crosses several layers or the rules conflict.
