"""Service settings, read from environment variables prefixed with `DOCKETS_`.

`DOCKETS_DEADLINE_RULES` replaces the whole rule table, so it must be a JSON object with every
entry type that creates a deadline (docs/adr/0002-deadline-rules-in-configuration.md).
"""

from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class DeadlineRule(BaseModel):
    """The deadline a recorded entry of one type creates, counted from its service date."""

    rule: str = Field(min_length=1, description="Identifier stored with every deadline it makes.")
    kind: str = Field(min_length=1, description="The deadline's kind, such as `answer_due`.")
    days_after_service: int = Field(gt=0, description="Calendar days from the service date.")


def default_deadline_rules() -> dict[str, DeadlineRule]:
    """Keyed by the entry type that triggers the rule."""
    return {
        "complaint": DeadlineRule(rule="answer-21d", kind="answer_due", days_after_service=21),
        "motion": DeadlineRule(rule="opposition-14d", kind="opposition_due", days_after_service=14),
        "opposition": DeadlineRule(rule="reply-7d", kind="reply_due", days_after_service=7),
        "order": DeadlineRule(rule="compliance-30d", kind="compliance_due", days_after_service=30),
    }


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="DOCKETS_")

    database_url: str = "sqlite:///./dockets.db"
    seed_on_startup: bool = True
    deadline_rules: dict[str, DeadlineRule] = Field(default_factory=default_deadline_rules)
