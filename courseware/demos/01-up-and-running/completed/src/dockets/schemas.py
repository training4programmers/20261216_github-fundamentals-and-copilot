"""Request and response bodies. Dates are ISO 8601 calendar dates (`2026-04-07`)."""

from datetime import date, datetime
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field

from dockets.domain.entry_types import EntryType


class CourtOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    jurisdiction: str


class MatterCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    docket_number: Annotated[
        str, Field(pattern=r"^[A-Z]{2}-[A-Z]{2}-\d{4}-\d{5}$", examples=["WM-CV-2026-00412"])
    ]
    caption: Annotated[str, Field(min_length=1, max_length=200)]
    court_id: Annotated[str, Field(min_length=1, max_length=20)]
    # Defaults to today's date from the service's clock.
    opened_on: date | None = None
    responsible_attorney: Annotated[str, Field(min_length=1, max_length=100)]


class MatterOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    docket_number: str
    caption: str
    court_id: str
    opened_on: date
    status: Literal["open", "closed"]
    responsible_attorney: str


class EntryCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    entry_type: EntryType
    filed_on: date
    served_on: date | None = None
    description: Annotated[str, Field(min_length=1, max_length=300)]


class EntryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    matter_id: str
    entry_type: EntryType
    filed_on: date
    served_on: date | None
    description: str
    recorded_at: datetime


class DeadlineOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    matter_id: str
    entry_id: int
    kind: str
    due_on: date
    rule: str


class UpcomingDeadlineOut(DeadlineOut):
    docket_number: str
    caption: str
    # Calendar days from today to `due_on`: 0 when due today, negative when past due.
    days_remaining: int


class EntryRecordedOut(BaseModel):
    """The recorded entry and the deadline it created, if its type has a rule and it was served."""

    entry: EntryOut
    deadline: DeadlineOut | None
