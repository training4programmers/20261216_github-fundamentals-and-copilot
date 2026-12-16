from sqlalchemy import ColumnElement, func, literal, or_, select
from sqlalchemy.orm import Session

from caselaw.domain.queries import CaseQuery
from caselaw.models import Case, Court


def get(session: Session, case_id: str) -> Case | None:
    return session.get(Case, case_id)


def _conditions(query: CaseQuery) -> list[ColumnElement[bool]]:
    conditions: list[ColumnElement[bool]] = []
    for term in (query.terms or "").split():
        # `autoescape` makes a `%` or `_` in the term match itself, not act as a wildcard.
        conditions.append(
            or_(
                Case.title.icontains(term, autoescape=True),
                Case.summary.icontains(term, autoescape=True),
            )
        )
    if query.court_id is not None:
        conditions.append(Case.court_id == query.court_id)
    if query.jurisdiction is not None:
        conditions.append(Court.jurisdiction == query.jurisdiction)
    if query.topic is not None:
        # Topics are stored as "a,b,c"; wrapping both sides in commas matches whole topics only.
        conditions.append((literal(",") + Case.topics + literal(",")).contains(f",{query.topic},"))
    if query.decided_from is not None:
        conditions.append(Case.decided_on >= query.decided_from)
    if query.decided_to is not None:
        conditions.append(Case.decided_on <= query.decided_to)
    return conditions


def search(session: Session, query: CaseQuery) -> tuple[list[Case], int]:
    """Return one page of matching cases, newest decision first, and the total match count."""
    base = select(Case).join(Court, Court.id == Case.court_id).where(*_conditions(query))
    total = session.scalar(select(func.count()).select_from(base.subquery())) or 0
    page = base.order_by(Case.decided_on.desc(), Case.id).limit(query.limit).offset(query.offset)
    return list(session.scalars(page)), int(total)
