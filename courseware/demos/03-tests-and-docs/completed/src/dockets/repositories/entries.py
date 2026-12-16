from sqlalchemy import select
from sqlalchemy.orm import Session

from dockets.models import DocketEntry


def add(session: Session, entry: DocketEntry) -> None:
    session.add(entry)
    # Flush so the autoincrement id exists for the deadline that references it.
    session.flush()


def list_for_matter(session: Session, matter_id: str) -> list[DocketEntry]:
    query = (
        select(DocketEntry)
        .where(DocketEntry.matter_id == matter_id)
        .order_by(DocketEntry.filed_on, DocketEntry.id)
    )
    return list(session.scalars(query))
