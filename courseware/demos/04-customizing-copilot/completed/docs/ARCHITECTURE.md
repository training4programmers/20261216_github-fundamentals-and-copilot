# Court Docket Service Architecture

The Court Docket Service keeps the litigation team's matters, the entries filed in each, and the
response deadlines those entries set. Attorneys and paralegals use it through the matter-tracking
front end, which calls this API. It runs as one FastAPI process with a relational database (SQLite
locally and in tests).

## Layers

```
api/            HTTP: routers, request/response schemas, problem+json errors
  └── services/ business logic: the docket service, the deadline rules
        └── repositories/   data access: queries and inserts, no rules
              └── models.py SQLAlchemy tables
```

- **`api/`** turns HTTP into service calls. It holds no rules.
- **`services/docket_service.py`** owns the transaction for every change: opening and closing
  matters and recording entries with their deadlines.
- **`services/deadline_rules.py`** computes a deadline from an entry type and a service date. It is
  pure: no database, no clock (ADR 0002).
- **`config.py`** reads `DOCKETS_*` environment variables, including the `DeadlineRule` table.
- **`clock.py`** is the only source of the current time (ADR 0003).

## Matters and entries

A **court** has an id (`WM-DIST`, `WM-APP`, `CD-DIST`), a name, and a jurisdiction. A **matter**
(`MAT-1001`) has a docket number, a caption, its court, the date it opened, a status (`open` or
`closed`), and a responsible attorney. A **docket entry** has a type (`complaint`, `answer`,
`motion`, `opposition`, `reply`, `order`, `notice`), the date it was filed, the date it was served
on the other side (if it was), and a description. A **deadline** belongs to a matter, points at the
entry that created it, and has a kind, a due date, and the id of the rule that computed it.

Filing, service, and due dates are calendar dates without a time (ADR 0004). `recorded_at`, the
moment the service stored an entry, is a UTC timestamp from the clock.

Closing a matter is final. Closing a closed matter is a 409.

## Recording an entry

`POST /matters/{matter_id}/entries` with the entry type, filing date, optional service date, and
description:

1. The router validates the body and calls `DocketService.record_entry`.
2. The service loads the matter. An unknown matter is a 404; a closed one is a 409 `matter_closed`.
3. It checks the dates: filed before the matter opened is a 422 `filed_before_opened`; served
   before filed is a 422 `served_before_filed`.
4. It stores the entry, then asks `deadline_rules.compute_deadline` for the entry's deadline.
5. If there is one, it stores the deadline, and the transaction commits.

The response is **201** with the entry and the deadline, or `null` when none applies.

## Deadline rules

Each step is a small function in `services/deadline_rules.py`, applied in this order:

| Order | Step | Function |
|---|---|---|
| 1 | Look up the rule for the entry type; no rule or no service date means no deadline | `compute_deadline` |
| 2 | Count the rule's calendar days from the service date | `count_days` |
| 3 | Move a Saturday or Sunday result to the following Monday | `roll_past_weekend` |

| Entry type | Kind | Rule | Days after service |
|---|---|---|---|
| `complaint` | `answer_due` | `answer-21d` | 21 |
| `motion` | `opposition_due` | `opposition-14d` | 14 |
| `opposition` | `reply_due` | `reply-7d` | 7 |
| `order` | `compliance_due` | `compliance-30d` | 30 |

## Upcoming deadlines

`GET /deadlines/upcoming?within_days=N` lists deadlines on open matters due from today through
today plus N days, both ends included. Today is the UTC date of the injected clock. N is 1 to 90.

## Errors

Errors are `application/problem+json` (ADR 0001): 404 for unknown matters, 409 when the matter's
state or an existing record doesn't allow the change, 422 for invalid requests and broken business
rules.

## Testing

Tests use an in-memory database seeded with the synthetic matters in `seed.py`, and a
`FrozenClock` set to 2026-04-07.

## Decisions

See [`docs/adr/`](adr/).
