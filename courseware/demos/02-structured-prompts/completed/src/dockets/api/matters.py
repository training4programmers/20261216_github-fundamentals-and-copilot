from typing import Literal

from fastapi import APIRouter, status

from dockets.api.deps import DocketServiceDep
from dockets.schemas import (
    CaptionOut,
    DeadlineOut,
    EntryCreate,
    EntryOut,
    EntryRecordedOut,
    MatterCreate,
    MatterOut,
)
from dockets.services.docket_service import EntryRequest, MatterRequest

router = APIRouter(prefix="/matters", tags=["matters"])


@router.get("", response_model=list[MatterOut])
def list_matters(
    service: DocketServiceDep,
    status: Literal["open", "closed"] | None = None,
    court_id: str | None = None,
) -> list[MatterOut]:
    matters = service.list_matters(status=status, court_id=court_id)
    return [MatterOut.model_validate(matter) for matter in matters]


@router.post("", response_model=MatterOut, status_code=status.HTTP_201_CREATED)
def open_matter(body: MatterCreate, service: DocketServiceDep) -> MatterOut:
    matter = service.open_matter(
        MatterRequest(
            docket_number=body.docket_number,
            caption=body.caption,
            court_id=body.court_id,
            responsible_attorney=body.responsible_attorney,
            opened_on=body.opened_on,
        )
    )
    return MatterOut.model_validate(matter)


@router.get("/{matter_id}", response_model=MatterOut)
def get_matter(matter_id: str, service: DocketServiceDep) -> MatterOut:
    return MatterOut.model_validate(service.get_matter(matter_id))


@router.get("/{matter_id}/caption", response_model=CaptionOut)
def get_caption(matter_id: str, service: DocketServiceDep) -> CaptionOut:
    return CaptionOut(matter_id=matter_id, lines=service.caption_lines(matter_id))


@router.post("/{matter_id}/close", response_model=MatterOut)
def close_matter(matter_id: str, service: DocketServiceDep) -> MatterOut:
    return MatterOut.model_validate(service.close_matter(matter_id))


@router.get("/{matter_id}/entries", response_model=list[EntryOut])
def list_entries(matter_id: str, service: DocketServiceDep) -> list[EntryOut]:
    return [EntryOut.model_validate(entry) for entry in service.list_entries(matter_id)]


@router.post(
    "/{matter_id}/entries",
    response_model=EntryRecordedOut,
    status_code=status.HTTP_201_CREATED,
)
def record_entry(matter_id: str, body: EntryCreate, service: DocketServiceDep) -> EntryRecordedOut:
    entry, deadline = service.record_entry(
        matter_id,
        EntryRequest(
            entry_type=body.entry_type,
            filed_on=body.filed_on,
            served_on=body.served_on,
            description=body.description,
        ),
    )
    return EntryRecordedOut(
        entry=EntryOut.model_validate(entry),
        deadline=DeadlineOut.model_validate(deadline) if deadline else None,
    )


@router.get("/{matter_id}/deadlines", response_model=list[DeadlineOut])
def list_matter_deadlines(matter_id: str, service: DocketServiceDep) -> list[DeadlineOut]:
    return [DeadlineOut.model_validate(d) for d in service.list_deadlines(matter_id)]
