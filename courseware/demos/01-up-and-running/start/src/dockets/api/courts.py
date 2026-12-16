from fastapi import APIRouter

from dockets.api.deps import DocketServiceDep
from dockets.schemas import CourtOut

router = APIRouter(prefix="/courts", tags=["courts"])


@router.get("", response_model=list[CourtOut])
def list_courts(service: DocketServiceDep) -> list[CourtOut]:
    return [CourtOut.model_validate(court) for court in service.list_courts()]
