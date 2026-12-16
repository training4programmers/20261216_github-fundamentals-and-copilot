# Case Law Research Service Architecture

The Case Law Research Service holds court decisions for the research platform. It answers searches
over the decisions, lists the later cases that cite a decision, and computes a citator signal that
says how far a decision can still be relied on. It runs as one FastAPI process with a relational
database (SQLite locally and in tests).

## Layers

```
api/            HTTP: routers, request/response schemas, problem+json errors
  └── services/ business logic: search, rules, the transaction that records a treatment
        └── repositories/   data access: queries and inserts, no rules
              └── models.py SQLAlchemy tables
```

- **`api/`** turns HTTP into service calls and service results into HTTP. It holds no rules.
- **`services/`** owns the transaction. `TreatmentService.record` is the only code that creates
  treatments. `search_cases` checks a search's paging and date range before the repository runs it.
- **`repositories/`** hold queries. A repository never commits.
- **`domain/`** holds small types shared across layers: citations (`citations.py`), the search query
  (`queries.py`), and the service errors.
- **`config.py`** reads settings from `CASELAW_*` environment variables.
- **`clock.py`** is the only source of the current time (ADR 0004).

## Searching cases

`GET /cases` with any of the query parameters below:

1. The router validates the parameters and builds a `CaseQuery`.
2. `search_cases` rejects a `limit` outside 1 to `CASELAW_SEARCH_MAX_LIMIT`, a negative `offset`,
   and a `decided_from` after `decided_to` (422, code `invalid_search`).
3. The repository joins cases to their courts, applies every filter that is set, counts the
   matches, and returns one page ordered by `decided_on` descending, then `id`.
4. The response is `{ "items", "limit", "offset", "total" }`; `total` counts all matches, not just
   the page.

| Parameter | Matches |
|---|---|
| `terms` | Every whitespace-separated word appears, in any case, in the title or the summary |
| `court_id` | The case's court |
| `jurisdiction` | The court's jurisdiction (`Westmark` or `Calder`) |
| `topic` | The case carries this topic (whole topics only) |
| `decided_from` | Decided on or after this date; the date itself is included |
| `decided_to` | Decided on or before this date; the date itself is included |

## Recording a treatment

`POST /treatments` with `citing_case_id`, `cited_case_id`, `treatment`, and an optional
`pinpoint_page`:

1. The router validates the body (`schemas.TreatmentCreate`) and calls `TreatmentService.record`.
2. The service loads both cases and builds a `TreatmentContext`. The first page of the cited case
   comes from its citation, through `domain.citations.parse_citation`.
3. `treatment_rules.first_violation` runs the rules in `DEFAULT_RULES` order. The first violation
   wins and the API returns it as a problem response.
4. A treatment that passes is stored with `recorded_at` from the injected clock, and the
   transaction commits. The API returns 201.

| Order | Rule | Code | Status |
|---|---|---|---|
| 1 | Both cases exist | `case_not_found` | 404 |
| 2 | A case doesn't treat itself | `self_citation` | 422 |
| 3 | The citing case is decided on or after the cited case | `citing_case_predates_cited_case` | 422 |
| 4 | A pinpoint page isn't before the cited case's first page | `pinpoint_before_first_page` | 422 |

## The citator signal

`GET /cases/{id}/signal` loads the treatments recorded against the case, with the court level of
each citing case and of the cited case, and passes them to `citator_rules.signal_for`. The rules in
`services/citator_rules.py` run in this order, and the first rule that matches decides:

| Order | Signal | When |
|---|---|---|
| 1 | `negative` | The case was overruled by a court of the same or a higher level than its own court |
| 2 | `caution` | The case was criticized or questioned; or overruled by a lower court (a lower court can't overrule a higher one, so the treatment counts as caution until it is corrected) |
| 3 | `caution` | The case was distinguished by two or more citing cases |
| 4 | `positive` | The case was followed at least once |
| 5 | `neutral` | Anything else, including a case no other case cites |

The response names the citing cases that decided the signal in `case_ids`.

Court levels are `TRIAL` (1), `APPELLATE` (2), and `SUPREME` (3).

## Citations

A citation is `<volume> <reporter> <page>`, for example `191 Wm. 77` or `41 Wm. App. 3d 212`. Cases
store the canonical string (ADR 0001). `domain/citations.py` holds the table of reporters, parses
citations, and formats them; nothing else does.

## Data model

| Table | Holds |
|---|---|
| `courts` | name, jurisdiction, level, and the abbreviation the court takes in a citation's parenthetical |
| `cases` | title, canonical citation, court, decision date, docket number, summary, topics |
| `treatments` | citing case, cited case, treatment kind, pinpoint page, and when it was recorded |

Treatment kinds are `followed`, `cited`, `distinguished`, `criticized`, `questioned`, and
`overruled`. Decision dates are calendar dates; timestamps are stored as UTC (ADR 0004).

## Errors

Every error response is `application/problem+json` (ADR 0002): 404 for an unknown court or case,
and 422 for a request that fails validation, a search that can't be honored, or a treatment a rule
rejected.

## Testing

Tests use an in-memory database seeded with the synthetic courts and cases in `seed.py`, and a
`FrozenClock`. `tests/test_conventions.py` checks the ADR rules that can be checked mechanically.

## Decisions

See [`docs/adr/`](adr/).
