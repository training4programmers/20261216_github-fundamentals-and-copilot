"""FastAPI dependencies. Everything comes from `app.state`, which `create_app` fills."""

from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, Request
from sqlalchemy.orm import Session

from caselaw.clock import Clock
from caselaw.config import Settings
from caselaw.services.case_service import CaseService
from caselaw.services.treatment_service import TreatmentService


def get_session(request: Request) -> Iterator[Session]:
    session = request.app.state.session_factory()
    try:
        yield session
    finally:
        session.close()


def get_settings(request: Request) -> Settings:
    return request.app.state.settings


def get_clock(request: Request) -> Clock:
    return request.app.state.clock


SessionDep = Annotated[Session, Depends(get_session)]
SettingsDep = Annotated[Settings, Depends(get_settings)]
ClockDep = Annotated[Clock, Depends(get_clock)]


def get_case_service(session: SessionDep) -> CaseService:
    return CaseService(session)


def get_treatment_service(session: SessionDep, clock: ClockDep) -> TreatmentService:
    return TreatmentService(session, clock)


CaseServiceDep = Annotated[CaseService, Depends(get_case_service)]
TreatmentServiceDep = Annotated[TreatmentService, Depends(get_treatment_service)]
