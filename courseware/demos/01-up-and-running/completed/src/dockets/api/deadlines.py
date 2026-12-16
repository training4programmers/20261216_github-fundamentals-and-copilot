from datetime import date
from typing import Annotated

from fastapi import APIRouter, Query

from dockets.api.deps import DocketServiceDep
from dockets.models import Deadline, Matter
from dockets.schemas import UpcomingDeadlineOut

router = APIRouter(prefix="/deadlines", tags=["deadlines"])


def _to_upcoming_out(deadline: Deadline, matter: Matter, today: date) -> UpcomingDeadlineOut:
    return UpcomingDeadlineOut(
        id=deadline.id,
        matter_id=deadline.matter_id,
        entry_id=deadline.entry_id,
        kind=deadline.kind,
        due_on=deadline.due_on,
        rule=deadline.rule,
        docket_number=matter.docket_number,
        caption=matter.caption,
        days_remaining=(deadline.due_on - today).days,
    )


@router.get("/upcoming", response_model=list[UpcomingDeadlineOut])
def upcoming_deadlines(
    service: DocketServiceDep, within_days: Annotated[int, Query(ge=1, le=90)] = 14
) -> list[UpcomingDeadlineOut]:
    """Deadlines on open matters due from today through `within_days` days from today."""
    today = service.today()
    return [
        _to_upcoming_out(deadline, matter, today)
        for deadline, matter in service.upcoming_deadlines(within_days)
    ]


@router.get("/overdue", response_model=list[UpcomingDeadlineOut])
def overdue_deadlines(service: DocketServiceDep) -> list[UpcomingDeadlineOut]:
    """Deadlines on open matters due before today, the most overdue first."""
    today = service.today()
    return [
        _to_upcoming_out(deadline, matter, today)
        for deadline, matter in service.overdue_deadlines()
    ]
