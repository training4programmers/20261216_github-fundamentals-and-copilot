"""Database tables.

Timestamps use `UTCDateTime`: SQLite has no timezone-aware datetime type, so values are stored as
naive UTC and come back as aware UTC. Comparing a naive value with an aware one raises `TypeError`,
so nothing outside this module ever sees a naive datetime.
"""

import enum
from datetime import UTC, date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy import Enum as SAEnum
from sqlalchemy.engine import Dialect
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import TypeDecorator

from caselaw.db import Base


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


class CourtLevel(enum.IntEnum):
    """Where a court sits in its jurisdiction's hierarchy. A higher value outranks a lower one."""

    TRIAL = 1
    APPELLATE = 2
    SUPREME = 3


class TreatmentKind(enum.StrEnum):
    """How a citing case treats the case it cites."""

    FOLLOWED = "followed"
    CITED = "cited"
    DISTINGUISHED = "distinguished"
    CRITICIZED = "criticized"
    QUESTIONED = "questioned"
    OVERRULED = "overruled"


def _enum_values(kind: type[enum.StrEnum]) -> list[str]:
    return [member.value for member in kind]


class Court(Base):
    __tablename__ = "courts"

    id: Mapped[str] = mapped_column(String(20), primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    # Westmark | Calder
    jurisdiction: Mapped[str] = mapped_column(String(20))
    level: Mapped[CourtLevel] = mapped_column(SAEnum(CourtLevel, native_enum=False, length=10))
    # How the court appears in a citation's parenthetical, for example "Wm. Ct. App.".
    citation_abbreviation: Mapped[str] = mapped_column(String(20))


class Case(Base):
    __tablename__ = "cases"

    id: Mapped[str] = mapped_column(String(20), primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    # The canonical citation string (docs/adr/0001-canonical-citations.md).
    citation: Mapped[str] = mapped_column(String(40), unique=True)
    court_id: Mapped[str] = mapped_column(ForeignKey("courts.id"))
    decided_on: Mapped[date] = mapped_column(Date)
    docket_number: Mapped[str] = mapped_column(String(40))
    summary: Mapped[str] = mapped_column(Text)
    # Comma-separated topic names, for example "contracts,negligence". Use `topic_list` to read.
    topics: Mapped[str] = mapped_column(String(200), default="")

    @property
    def topic_list(self) -> list[str]:
        return [topic for topic in self.topics.split(",") if topic]


class Treatment(Base):
    """One citing case's treatment of one cited case."""

    __tablename__ = "treatments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    citing_case_id: Mapped[str] = mapped_column(ForeignKey("cases.id"), index=True)
    cited_case_id: Mapped[str] = mapped_column(ForeignKey("cases.id"), index=True)
    treatment: Mapped[TreatmentKind] = mapped_column(
        SAEnum(TreatmentKind, native_enum=False, length=20, values_callable=_enum_values)
    )
    pinpoint_page: Mapped[int | None] = mapped_column(Integer, default=None)
    recorded_at: Mapped[datetime] = mapped_column(UTCDateTime)
