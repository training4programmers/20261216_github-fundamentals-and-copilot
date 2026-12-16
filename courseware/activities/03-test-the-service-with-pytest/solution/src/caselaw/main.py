"""Application factory. Run locally with `python -m fastapi dev src/caselaw/main.py`."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from caselaw.api import cases, courts, health, treatments
from caselaw.api.errors import install_error_handlers
from caselaw.clock import Clock, SystemClock
from caselaw.config import Settings
from caselaw.db import Base, make_engine, make_session_factory
from caselaw.seed import seed


def create_app(settings: Settings | None = None, clock: Clock | None = None) -> FastAPI:
    settings = settings or Settings()
    engine = make_engine(settings.database_url)
    session_factory = make_session_factory(engine)

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        Base.metadata.create_all(engine)
        if settings.seed_on_startup:
            with session_factory() as session:
                seed(session)
        yield
        engine.dispose()

    app = FastAPI(title="Case Law Research Service", version="2.3.0", lifespan=lifespan)
    app.state.settings = settings
    app.state.session_factory = session_factory
    app.state.clock = clock or SystemClock()

    install_error_handlers(app)
    app.include_router(health.router)
    app.include_router(courts.router)
    app.include_router(cases.router)
    app.include_router(treatments.router)
    return app


app = create_app()
