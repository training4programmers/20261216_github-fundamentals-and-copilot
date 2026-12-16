# Activity 03 notes: test the service with pytest

## Coverage

Command: `.venv\Scripts\python -m pytest -q --cov=caselaw --cov-branch --cov-report=term-missing`

Measured on Python 3.11. Python 3.15 reports the same missing lines, with baseline percentages up
to a point lower.

| Module | Baseline (42 tests) | After (93 tests) |
|---|---|---|
| `domain/citations.py` | 89%, lines 59 and 67 missing | 100% |
| `services/citator_rules.py` | 94%, lines 80 and 110 missing | 100% |

Line coverage alone reported 94% and 96% for the two modules and listed the same missing lines,
each a raise or return that no test reached: in `parse_citation`, the rejections of text that isn't
a citation and of a volume or page below 1; in `citator_rules.py`, the `caution` return for a case
distinguished by two citing cases and the fallback at the end of `signal_for` when no rule matches.
Branch coverage also counts the untaken branch into each of those lines, so its percentages are
lower.

## Parser tests

- Asked for parametrized tests of `parse_citation` in the style of the existing tests in
  `tests/test_citations.py`. Kept the cases for every reporter in `REPORTERS`, the spacing variants,
  and the rejected inputs (unknown reporter, wrong capitalization, volume or page of 0 or below,
  missing parts).
- Rejected: a test that only asserted `parse_citation(...)` returned a `Citation` instance. It
  passes for any parsed value, so it can't fail when the volume or page is wrong. Replaced with an
  equality check on all three fields.
- Rejected: a second test of `41 Wm. App. 3d 212`, which `test_parse_a_canonical_citation`
  already covers.
- Rejected: `pytest.raises(Exception)`. It also passes when the parser has a bug that raises
  `TypeError`. Narrowed to `InvalidCitation`.
- Looked for a change the tests miss: changed `_PARTS.fullmatch` to `_PARTS.match` in
  `parse_citation`, so text after a valid citation is ignored. No test failed. Added
  `191 Wm. 77 extra` to `test_parse_rejects_invalid_citations`, and with the change that row failed
  with `DID NOT RAISE InvalidCitation`. Undid the change.

## Citator edge cases

Cases covered: the rule order when a case is followed and criticized, a case distinguished once,
twice by the same citing case, and twice by different cases, an overruling by a court of the same,
a higher, and a lower level, and no treatments at all.

The first run of `tests/test_citator_edge_cases.py` failed in 5 tests, each involving an
overruling by a court below the cited case's court: three parametrized cases (trial overruling
appellate, appellate overruling supreme, trial overruling supreme), the test that names the citing
case, and the test that mixes it with a followed treatment. `signal_for` returned `negative`; the
tests expected `caution`.

Decision: the code was wrong, not the tests. The module docstring of `services/citator_rules.py`
and the signal table in `docs/ARCHITECTURE.md` both say rule 1 applies only to an overruling by a
court of the same or a higher level, and rule 2 covers an overruling by a lower court as `caution`.
`overruled` matched every `OVERRULED` treatment, so rule 2's lower-court clause never ran. Fixed by
adding `view.citing_court_level >= view.cited_court_level` to `overruled`. All 93 tests pass after
the change.

## Documentation

- Docstrings in `domain/citations.py`: `Citation`, `Citation.__str__`, `parse_citation` (its
  existing sentences kept, with the arguments, return value, and `InvalidCitation` added), and
  `format_citation`. Checked each statement against the code; Copilot's first draft said the
  reporter match is case-insensitive, which the code doesn't do.
- Checked `parse_citation`'s docstring against the rows in `tests/test_citations.py`. The
  `191 Wm. 77 extra` row falls under "isn't `<volume> <reporter> <page>`", so it needed no new
  sentence, and each remaining claim has a row.
- README API section and CHANGELOG entry, checked against `src/caselaw/api/`.
