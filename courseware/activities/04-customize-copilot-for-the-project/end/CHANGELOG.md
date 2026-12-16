# Changelog

All notable changes to this service are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the service uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [2.3.0] - 2026-02-10

### Added
- `POST /treatments` records how one case treats another, with an optional pinpoint page.
- `GET /cases/{id}/citing-references`, newest citing case first.

## [2.2.0] - 2025-11-04

### Added
- `GET /cases/{id}/signal`, the citator signal computed from a case's recorded treatments.

### Changed
- Citator rules live in `services/citator_rules.py` as ordered pure functions (ADR 0003).

## [2.1.0] - 2025-08-19

### Added
- Search by `topic` and by decision date range (`decided_from`, `decided_to`).
- `total` in the search response.

## [2.0.0] - 2025-05-27

### Changed
- Cases are stored with a canonical citation, and `domain/citations.py` is the only code that
  parses or formats citations (ADR 0001). The `citation` field of a case is now always canonical.
- Search results are ordered by decision date, newest first, then by case id.

## [1.0.0] - 2025-02-03

### Added
- Courts and cases with search by words, court, and jurisdiction.
- Problem details for every error (ADR 0002).
