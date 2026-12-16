from sqlalchemy import func, select
from sqlalchemy.orm import Session

from dockets.models import Matter


def get(session: Session, matter_id: str) -> Matter | None:
    return session.get(Matter, matter_id)


def list_matters(
    session: Session, *, status: str | None = None, court_id: str | None = None
) -> list[Matter]:
    query = select(Matter).order_by(Matter.id)
    if status is not None:
        query = query.where(Matter.status == status)
    if court_id is not None:
        query = query.where(Matter.court_id == court_id)
    return list(session.scalars(query))


def docket_number_exists(session: Session, docket_number: str) -> bool:
    query = select(func.count()).select_from(Matter).where(Matter.docket_number == docket_number)
    return bool(session.scalar(query))


def count(session: Session) -> int:
    return session.scalar(select(func.count()).select_from(Matter)) or 0


def add(session: Session, matter: Matter) -> None:
    session.add(matter)
