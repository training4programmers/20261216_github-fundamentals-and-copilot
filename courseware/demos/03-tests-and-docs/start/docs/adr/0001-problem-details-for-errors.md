# ADR 0001: Problem details for errors

**Status:** Accepted · 2025-02-17; amended 2026-02-16 for closed matters

## Context

The matter-tracking front end and the nightly reporting job both call this service. They need to
tell a missing matter from a state conflict from a request that is wrong, and show the user a
message that says which.

## Decision

- Every error response is `application/problem+json` (RFC 9457) with `type`, `title`, `status`,
  `detail`, and `code`. `type` is `https://problems.dockets.example/` plus the code with hyphens.
  `api/errors.py` builds every error response.
- 404 for an unknown matter, 409 when the matter's current state or an existing record doesn't
  allow the change (a closed matter, a duplicate docket number), and 422 for a request that fails
  validation or breaks a business rule (an entry filed before its matter opened).
- The `code` is stable and part of the contract with the front end: new codes may be added,
  existing ones are never renamed.

## Consequences

- A new business rule that rejects a request raises `RuleViolation` or `MatterConflict` with its own
  code; the API needs no change.
- Validation failures list each offending field under `errors`.
