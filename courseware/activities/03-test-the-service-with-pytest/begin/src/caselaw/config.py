"""Service settings, read from environment variables prefixed with `CASELAW_`."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="CASELAW_")

    database_url: str = "sqlite:///./caselaw.db"
    seed_on_startup: bool = True
    # The largest page a search may ask for. Larger pages are rejected rather than truncated, so a
    # client never receives fewer results than it asked for without knowing.
    search_max_limit: int = Field(default=100, ge=1)
