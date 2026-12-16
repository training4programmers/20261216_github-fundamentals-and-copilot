from typing import Annotated

from fastapi import APIRouter, Query

from caselaw.api.deps import SessionDep, SettingsDep
from caselaw.domain.errors import CourtNotFound
from caselaw.domain.queries import DEFAULT_LIMIT
from caselaw.repositories import courts as courts_repo
from caselaw.schemas import CaseOut, CasePage, CourtOut
from caselaw.services.search import search_court_cases

router = APIRouter(prefix="/courts", tags=["courts"])


@router.get("", response_model=list[CourtOut])
def list_courts(session: SessionDep) -> list[CourtOut]:
    return [CourtOut.model_validate(court) for court in courts_repo.list_all(session)]


@router.get("/{court_id}", response_model=CourtOut)
def get_court(court_id: str, session: SessionDep) -> CourtOut:
    court = courts_repo.get(session, court_id)
    if court is None:
        raise CourtNotFound(f"No court with id {court_id}.")
    return CourtOut.model_validate(court)


@router.get("/{court_id}/cases", response_model=CasePage)
def list_court_cases(
    court_id: str,
    session: SessionDep,
    settings: SettingsDep,
    limit: Annotated[
        int, Query(ge=1, description="Page size, up to the service's configured maximum.")
    ] = DEFAULT_LIMIT,
    offset: Annotated[int, Query(ge=0, description="Cases to skip.")] = 0,
) -> CasePage:
    result = search_court_cases(session, settings, court_id, limit, offset)
    return CasePage(
        items=[CaseOut.from_model(case) for case in result.items],
        limit=result.limit,
        offset=result.offset,
        total=result.total,
    )
