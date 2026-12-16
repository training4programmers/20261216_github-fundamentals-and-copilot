"""Request and response bodies."""

from datetime import date, datetime
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field

from caselaw.models import Case, CourtLevel, TreatmentKind


class CourtOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    jurisdiction: str
    level: Annotated[CourtLevel, Field(description="1 trial, 2 appellate, 3 supreme.")]
    citation_abbreviation: str


class CaseOut(BaseModel):
    id: str
    title: str
    citation: str
    court_id: str
    decided_on: date
    docket_number: str
    summary: str
    topics: list[str]

    @classmethod
    def from_model(cls, case: Case) -> "CaseOut":
        return cls(
            id=case.id,
            title=case.title,
            citation=case.citation,
            court_id=case.court_id,
            decided_on=case.decided_on,
            docket_number=case.docket_number,
            summary=case.summary,
            topics=case.topic_list,
        )


class CitationOut(BaseModel):
    case_id: str
    style: Literal["full", "short"]
    citation: str


class CasePage(BaseModel):
    items: list[CaseOut]
    limit: int
    offset: int
    total: Annotated[int, Field(description="Cases matching the search, across all pages.")]


class CitingReferenceOut(BaseModel):
    treatment_id: int
    citing_case_id: str
    citing_case_title: str
    citing_case_citation: str
    court_id: str
    court_name: str
    decided_on: date
    treatment: TreatmentKind
    pinpoint_page: int | None


class SignalOut(BaseModel):
    case_id: str
    signal: Literal["negative", "caution", "positive", "neutral"]
    reason: str
    case_ids: Annotated[list[str], Field(description="The citing cases that decided the signal.")]


class TreatmentCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    citing_case_id: Annotated[str, Field(min_length=1, max_length=20, examples=["CASE-1016"])]
    cited_case_id: Annotated[str, Field(min_length=1, max_length=20, examples=["CASE-1003"])]
    treatment: TreatmentKind
    pinpoint_page: Annotated[
        int | None, Field(gt=0, description="Page of the cited case the treatment refers to.")
    ] = None


class TreatmentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    citing_case_id: str
    cited_case_id: str
    treatment: TreatmentKind
    pinpoint_page: int | None
    recorded_at: datetime
