# ADR 0004: Court dates are calendar dates

**Status:** Accepted · 2025-03-10

## Context

A filing date, a service date, and a due date are days on the court's calendar. Storing them as
timestamps made a filing near midnight land on the wrong day when converted between time zones,
and attorneys read the shifted date as an error.

## Decision

- Filing, service, and due dates are `date` values without a time, in the court's calendar: ISO 8601
  (`2026-04-07`) in the API, `Date` columns in the database.
- Deadline rules count calendar days from a date and return a date.
- Only `recorded_at`, the moment the service stored an entry, is a timestamp; it is UTC (ADR 0003).

## Consequences

- No time zone conversion touches a court date.
- A rule that needs "today" takes it from the clock's date (ADR 0003).
