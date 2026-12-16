"""FastAPI dependencies. Everything comes from `app.state`, which `create_app` fills."""

from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, Request
from sqlalchemy.orm import Session

from dockets.services.docket_service import DocketService


def get_session(request: Request) -> Iterator[Session]:
    session = request.app.state.session_factory()
    try:
        yield session
    finally:
        session.close()


SessionDep = Annotated[Session, Depends(get_session)]


def get_docket_service(request: Request, session: SessionDep) -> DocketService:
    return DocketService(session, request.app.state.settings, request.app.state.clock)


DocketServiceDep = Annotated[DocketService, Depends(get_docket_service)]
