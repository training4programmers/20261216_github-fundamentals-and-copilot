from fastapi import APIRouter

from caselaw.api.deps import SessionDep
from caselaw.domain.errors import CourtNotFound
from caselaw.repositories import courts as courts_repo
from caselaw.schemas import CourtOut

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
