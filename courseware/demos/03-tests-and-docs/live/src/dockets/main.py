"""Application factory. Run locally with `python -m fastapi dev src/dockets/main.py`."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from dockets.api import courts, deadlines, health, matters
from dockets.api.errors import install_error_handlers
from dockets.clock import Clock, SystemClock
from dockets.config import Settings
from dockets.db import Base, make_engine, make_session_factory
from dockets.seed import seed


def create_app(settings: Settings | None = None, clock: Clock | None = None) -> FastAPI:
    settings = settings or Settings()
    engine = make_engine(settings.database_url)
    session_factory = make_session_factory(engine)

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        Base.metadata.create_all(engine)
        if settings.seed_on_startup:
            with session_factory() as session:
                seed(session, settings)
        yield
        engine.dispose()

    app = FastAPI(title="Court Docket Service", version="1.6.0", lifespan=lifespan)
    app.state.settings = settings
    app.state.session_factory = session_factory
    app.state.clock = clock or SystemClock()

    install_error_handlers(app)
    app.include_router(health.router)
    app.include_router(courts.router)
    app.include_router(matters.router)
    app.include_router(deadlines.router)
    return app


app = create_app()
