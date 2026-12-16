from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from dockets.models import Deadline, Matter


def add(session: Session, deadline: Deadline) -> None:
    session.add(deadline)
    session.flush()


def list_for_matter(session: Session, matter_id: str) -> list[Deadline]:
    query = (
        select(Deadline)
        .where(Deadline.matter_id == matter_id)
        .order_by(Deadline.due_on, Deadline.id)
    )
    return list(session.scalars(query))


def list_due_before(session: Session, day: date) -> list[tuple[Deadline, Matter]]:
    """Deadlines due before `day` on open matters, the earliest first."""
    query = (
        select(Deadline, Matter)
        .join(Matter, Matter.id == Deadline.matter_id)
        .where(Matter.status == "open", Deadline.due_on < day)
        .order_by(Deadline.due_on, Deadline.id)
    )
    return [(deadline, matter) for deadline, matter in session.execute(query)]


def list_due_between(session: Session, start: date, end: date) -> list[tuple[Deadline, Matter]]:
    """Deadlines due from `start` through `end`, both inclusive, on open matters."""
    query = (
        select(Deadline, Matter)
        .join(Matter, Matter.id == Deadline.matter_id)
        .where(Matter.status == "open", Deadline.due_on >= start, Deadline.due_on <= end)
        .order_by(Deadline.due_on, Deadline.id)
    )
    return [(deadline, matter) for deadline, matter in session.execute(query)]
