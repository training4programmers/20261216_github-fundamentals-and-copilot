# ADR 0002: Problem details for every error

**Status:** Accepted · 2025-02-03; amended 2026-02-10 for treatment rules

## Context

Client teams parse our errors to decide whether to retry, show the researcher a message, or
escalate. With free-form error bodies they had to match on the message text.

## Decision

Every error response is `application/problem+json` (RFC 9457) with `type`, `title`, `status`,
`detail`, and a machine-readable `code`. `type` is `https://problems.caselaw.example/` plus the code
with hyphens. `api/errors.py` builds every error response; routers never build error bodies.

| Status | When |
|---|---|
| 404 | A court or case doesn't exist |
| 422 | The request failed validation, a search can't be honored (for example a `limit` over the maximum), or a treatment broke a business rule |

## Consequences

- A new rejection reason is a new code in `services/treatment_rules.py` with a title in
  `REJECTION_TITLES`; the API needs no change.
- Clients can switch on `code` without parsing `detail`.
