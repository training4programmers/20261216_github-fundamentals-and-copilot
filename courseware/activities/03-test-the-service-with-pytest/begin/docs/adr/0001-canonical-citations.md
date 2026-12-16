# ADR 0001: Canonical citations

**Status:** Accepted · 2025-05-13

## Context

Editors and outside sources write the same citation many ways: `41 Wm. App. 3d 212`,
`41 Wm.App.3d 212`, `41  Wm. App. 3d  212`. Cases matched by citation text missed each other when the
spacing differed, and several modules had grown their own patterns for splitting a citation into
parts.

## Decision

A case is stored with its citation in the canonical form `<volume> <reporter> <page>`, with one
space between the parts and the reporter written as in `domain.citations.REPORTERS`. Only
`domain/citations.py` parses or formats citations: `parse_citation` accepts the canonical form and
tolerant variants and returns a `Citation`, and `format_citation` returns the canonical string.
Other modules receive a `Citation` or the canonical string and never match a pattern against
citation text.

## Consequences

- A reporter is added in one place, `REPORTERS`.
- `tests/test_conventions.py` checks that no module other than `domain/citations.py` imports `re`.
- Text that isn't a citation raises `InvalidCitation`, which the API reports as a 422 problem.
