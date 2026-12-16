from typing import Annotated

from fastapi import APIRouter, Query

from dockets.api.deps import DocketServiceDep
from dockets.schemas import UpcomingDeadlineOut

router = APIRouter(prefix="/deadlines", tags=["deadlines"])


@router.get("/upcoming", response_model=list[UpcomingDeadlineOut])
def upcoming_deadlines(
    service: DocketServiceDep, within_days: Annotated[int, Query(ge=1, le=90)] = 14
) -> list[UpcomingDeadlineOut]:
    """Deadlines on open matters due from today through `within_days` days from today."""
    return [
        UpcomingDeadlineOut(
            id=deadline.id,
            matter_id=deadline.matter_id,
            entry_id=deadline.entry_id,
            kind=deadline.kind,
            due_on=deadline.due_on,
            rule=deadline.rule,
            docket_number=matter.docket_number,
            caption=matter.caption,
        )
        for deadline, matter in service.upcoming_deadlines(within_days)
    ]
