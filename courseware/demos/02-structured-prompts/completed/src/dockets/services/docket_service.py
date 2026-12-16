"""Matters, docket entries, and the deadlines recording an entry creates."""

from dataclasses import dataclass
from datetime import date

from sqlalchemy.orm import Session

from dockets.clock import Clock
from dockets.config import Settings
from dockets.domain.entry_types import EntryType
from dockets.domain.errors import MatterConflict, MatterNotFound, RuleViolation
from dockets.models import Court, Deadline, DocketEntry, Matter
from dockets.repositories import courts as courts_repo
from dockets.repositories import deadlines as deadlines_repo
from dockets.repositories import entries as entries_repo
from dockets.repositories import matters as matters_repo
from dockets.services.caption_rules import format_caption
from dockets.services.deadline_rules import compute_deadline

FIRST_MATTER_NUMBER = 1001


@dataclass(frozen=True)
class MatterRequest:
    docket_number: str
    caption: str
    court_id: str
    responsible_attorney: str
    opened_on: date | None = None


@dataclass(frozen=True)
class EntryRequest:
    entry_type: EntryType
    filed_on: date
    description: str
    served_on: date | None = None


class DocketService:
    """Owns the transaction for every change."""

    def __init__(self, session: Session, settings: Settings, clock: Clock) -> None:
        self._session = session
        self._settings = settings
        self._clock = clock

    def today(self) -> date:
        return self._clock.now().date()

    def list_courts(self) -> list[Court]:
        return courts_repo.list_all(self._session)

    def list_matters(
        self, *, status: str | None = None, court_id: str | None = None
    ) -> list[Matter]:
        return matters_repo.list_matters(self._session, status=status, court_id=court_id)

    def get_matter(self, matter_id: str) -> Matter:
        matter = matters_repo.get(self._session, matter_id)
        if matter is None:
            raise MatterNotFound(f"No matter with id {matter_id}.")
        return matter

    def caption_lines(self, matter_id: str) -> list[str]:
        """The lines of the matter's court caption."""
        matter = self.get_matter(matter_id)
        court = courts_repo.get(self._session, matter.court_id)
        assert court is not None
        return format_caption(
            court_name=court.name,
            caption=matter.caption,
            docket_number=matter.docket_number,
            status=matter.status,
        )

    def open_matter(self, request: MatterRequest) -> Matter:
        if courts_repo.get(self._session, request.court_id) is None:
            raise RuleViolation(
                "court_not_found", "Court not found", f"No court with id {request.court_id}."
            )
        if matters_repo.docket_number_exists(self._session, request.docket_number):
            raise MatterConflict(
                "docket_number_exists",
                "Docket number already in use",
                f"A matter with docket number {request.docket_number} already exists.",
            )
        number = FIRST_MATTER_NUMBER + matters_repo.count(self._session)
        matter = Matter(
            id=f"MAT-{number}",
            docket_number=request.docket_number,
            caption=request.caption,
            court_id=request.court_id,
            opened_on=request.opened_on or self.today(),
            status="open",
            responsible_attorney=request.responsible_attorney,
        )
        matters_repo.add(self._session, matter)
        self._session.commit()
        return matter

    def close_matter(self, matter_id: str) -> Matter:
        matter = self.get_matter(matter_id)
        if matter.status == "closed":
            raise MatterConflict(
                "matter_already_closed",
                "Matter already closed",
                f"Matter {matter.id} is already closed.",
            )
        matter.status = "closed"
        self._session.commit()
        return matter

    def list_entries(self, matter_id: str) -> list[DocketEntry]:
        self.get_matter(matter_id)
        return entries_repo.list_for_matter(self._session, matter_id)

    def list_deadlines(self, matter_id: str) -> list[Deadline]:
        self.get_matter(matter_id)
        return deadlines_repo.list_for_matter(self._session, matter_id)

    def record_entry(
        self, matter_id: str, request: EntryRequest
    ) -> tuple[DocketEntry, Deadline | None]:
        """Record an entry and, when a rule applies, the deadline it creates, in one transaction."""
        matter = self.get_matter(matter_id)
        if matter.status == "closed":
            raise MatterConflict(
                "matter_closed",
                "Matter closed",
                f"Matter {matter.id} is closed; no more entries can be recorded.",
            )
        if request.filed_on < matter.opened_on:
            raise RuleViolation(
                "filed_before_opened",
                "Entry filed before the matter opened",
                f"Filed {request.filed_on}, but matter {matter.id} opened on {matter.opened_on}.",
            )
        if request.served_on is not None and request.served_on < request.filed_on:
            raise RuleViolation(
                "served_before_filed",
                "Entry served before it was filed",
                f"Served {request.served_on}, but filed {request.filed_on}.",
            )
        entry = DocketEntry(
            matter_id=matter.id,
            entry_type=request.entry_type.value,
            filed_on=request.filed_on,
            served_on=request.served_on,
            description=request.description,
            recorded_at=self._clock.now(),
        )
        entries_repo.add(self._session, entry)
        deadline = self._create_deadline(entry)
        self._session.commit()
        return entry, deadline

    def upcoming_deadlines(self, within_days: int) -> list[tuple[Deadline, Matter]]:
        """Deadlines on open matters due from today through `within_days` days from today."""
        today = self.today()
        end = date.fromordinal(today.toordinal() + within_days)
        return deadlines_repo.list_due_between(self._session, today, end)

    def _create_deadline(self, entry: DocketEntry) -> Deadline | None:
        computed = compute_deadline(
            entry.entry_type, entry.served_on, self._settings.deadline_rules
        )
        if computed is None:
            return None
        deadline = Deadline(
            matter_id=entry.matter_id,
            entry_id=entry.id,
            kind=computed.kind,
            due_on=computed.due_on,
            rule=computed.rule,
        )
        deadlines_repo.add(self._session, deadline)
        return deadline
