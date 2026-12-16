from sqlalchemy import select
from sqlalchemy.orm import Session

from caselaw.models import Court


def get(session: Session, court_id: str) -> Court | None:
    return session.get(Court, court_id)


def list_all(session: Session) -> list[Court]:
    return list(session.scalars(select(Court).order_by(Court.id)))
