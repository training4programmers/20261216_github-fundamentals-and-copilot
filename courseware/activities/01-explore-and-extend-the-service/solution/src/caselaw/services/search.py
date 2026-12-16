"""Searching cases."""

from dataclasses import dataclass

from sqlalchemy.orm import Session

from caselaw.config import Settings
from caselaw.domain.errors import CourtNotFound, InvalidSearch
from caselaw.domain.queries import CaseQuery
from caselaw.models import Case
from caselaw.repositories import cases as cases_repo
from caselaw.repositories import courts as courts_repo


@dataclass(frozen=True)
class CasePageResult:
    items: list[Case]
    limit: int
    offset: int
    # How many cases match in all, not just on this page.
    total: int


def search_cases(session: Session, settings: Settings, query: CaseQuery) -> CasePageResult:
    """Run a search after checking that its paging and date range make sense."""
    if query.limit < 1 or query.limit > settings.search_max_limit:
        raise InvalidSearch(f"limit must be between 1 and {settings.search_max_limit}.")
    if query.offset < 0:
        raise InvalidSearch("offset must be 0 or more.")
    if query.decided_from and query.decided_to and query.decided_from > query.decided_to:
        raise InvalidSearch("decided_from must not be after decided_to.")
    items, total = cases_repo.search(session, query)
    return CasePageResult(items=items, limit=query.limit, offset=query.offset, total=total)


def search_court_cases(
    session: Session, settings: Settings, court_id: str, limit: int, offset: int
) -> CasePageResult:
    """List one court's cases, newest decision first, with the same paging rules as a search."""
    if courts_repo.get(session, court_id) is None:
        raise CourtNotFound(f"No court with id {court_id}.")
    return search_cases(session, settings, CaseQuery(court_id=court_id, limit=limit, offset=offset))
