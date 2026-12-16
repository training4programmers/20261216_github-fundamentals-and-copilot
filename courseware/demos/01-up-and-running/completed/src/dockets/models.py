"""Database tables.

Filing, service, and due dates are calendar dates without a time (docs/adr/0004). Only
`recorded_at` is a point in time: it uses `UTCDateTime` (stored as naive UTC, returned as aware
UTC), so nothing outside this module sees a naive datetime.
"""

from datetime import UTC, date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Integer, String
from sqlalchemy.engine import Dialect
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import TypeDecorator

from dockets.db import Base


class UTCDateTime(TypeDecorator[datetime]):
    impl = DateTime
    cache_ok = True

    def process_bind_param(self, value: datetime | None, dialect: Dialect) -> datetime | None:
        if value is None:
            return None
        if value.tzinfo is None:
            raise ValueError("Timestamps must be timezone-aware; use the injected Clock")
        return value.astimezone(UTC).replace(tzinfo=None)

    def process_result_value(self, value: datetime | None, dialect: Dialect) -> datetime | None:
        if value is None:
            return None
        return value.replace(tzinfo=UTC)


class Court(Base):
    __tablename__ = "courts"

    id: Mapped[str] = mapped_column(String(20), primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    jurisdiction: Mapped[str] = mapped_column(String(40))


class Matter(Base):
    __tablename__ = "matters"

    id: Mapped[str] = mapped_column(String(20), primary_key=True)
    docket_number: Mapped[str] = mapped_column(String(30), unique=True)
    caption: Mapped[str] = mapped_column(String(200))
    court_id: Mapped[str] = mapped_column(ForeignKey("courts.id"))
    opened_on: Mapped[date] = mapped_column(Date)
    # open | closed
    status: Mapped[str] = mapped_column(String(20))
    responsible_attorney: Mapped[str] = mapped_column(String(100))


class DocketEntry(Base):
    __tablename__ = "docket_entries"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    matter_id: Mapped[str] = mapped_column(ForeignKey("matters.id"))
    entry_type: Mapped[str] = mapped_column(String(20))
    filed_on: Mapped[date] = mapped_column(Date)
    # The date the filing was served on the other side; deadlines count from it.
    served_on: Mapped[date | None] = mapped_column(Date, default=None)
    description: Mapped[str] = mapped_column(String(300))
    recorded_at: Mapped[datetime] = mapped_column(UTCDateTime)


class Deadline(Base):
    __tablename__ = "deadlines"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    matter_id: Mapped[str] = mapped_column(ForeignKey("matters.id"))
    # The entry whose recording created the deadline.
    entry_id: Mapped[int] = mapped_column(ForeignKey("docket_entries.id"))
    kind: Mapped[str] = mapped_column(String(40))
    due_on: Mapped[date] = mapped_column(Date)
    # The id of the configured rule that computed `due_on`.
    rule: Mapped[str] = mapped_column(String(60))
