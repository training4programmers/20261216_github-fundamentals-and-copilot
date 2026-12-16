# Changelog

All notable changes to this service are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the service uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- `GET /deadlines/overdue`: deadlines due before today on open matters, the most overdue first.
- `days_remaining` on every upcoming and overdue deadline: calendar days from today to the due
  date, negative when past due.

## [1.6.0] - 2026-03-30

### Added
- `GET /deadlines/upcoming`: deadlines due from today through the next 1 to 90 days, for open
  matters only.

## [1.5.0] - 2026-02-16

### Added
- `POST /matters/{id}/close`. Recording an entry on a closed matter is a 409 `matter_closed`.

## [1.4.0] - 2026-01-12

### Changed
- Deadline periods are read from `DOCKETS_DEADLINE_RULES`; the defaults are unchanged.

## [1.3.0] - 2025-10-21

### Changed
- A deadline that falls on a Saturday or Sunday moves to the following Monday.

## [1.2.0] - 2025-08-04

### Added
- A recorded opposition creates a `reply_due` deadline.
- `GET /matters/{id}/deadlines`.

## [1.1.0] - 2025-05-12

### Added
- A recorded complaint creates an `answer_due` deadline and a recorded motion an
  `opposition_due` deadline, counted from the service date.

## [1.0.0] - 2025-03-17

### Added
- Courts, matters, and docket entries.
