"""The shape of a case search, shared by the service and the repository."""

from dataclasses import dataclass
from datetime import date

DEFAULT_LIMIT = 20


@dataclass(frozen=True)
class CaseQuery:
    """Filters and paging for a case search.

    Every filter that is set must match. `decided_from` and `decided_to` are both inclusive: a case
    decided on either date is in range.
    """

    # Whitespace-separated words; each must appear (any case) in a case's title or summary.
    terms: str | None = None
    court_id: str | None = None
    jurisdiction: str | None = None
    topic: str | None = None
    decided_from: date | None = None
    decided_to: date | None = None
    limit: int = DEFAULT_LIMIT
    offset: int = 0
