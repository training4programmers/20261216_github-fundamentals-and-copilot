"""Test helpers shared by the test modules."""

from datetime import datetime, timedelta
from typing import Any


class FrozenClock:
    """A clock that only moves when a test moves it."""

    def __init__(self, at: datetime) -> None:
        if at.tzinfo is None:
            raise ValueError("FrozenClock needs a timezone-aware datetime")
        self._now = at

    def now(self) -> datetime:
        return self._now

    def advance(self, delta: timedelta) -> None:
        self._now += delta


def matter_body(**overrides: Any) -> dict[str, Any]:
    """A new matter in the Westmark District Court."""
    body: dict[str, Any] = {
        "docket_number": "WM-CV-2026-01200",
        "caption": "Synthetic Plaintiff v. Synthetic Defendant",
        "court_id": "WM-DIST",
        "opened_on": "2026-04-01",
        "responsible_attorney": "Marguerite Voss",
    }
    body.update(overrides)
    return body


def entry_body(**overrides: Any) -> dict[str, Any]:
    """A motion filed and served on a Tuesday, so its opposition falls due on a Tuesday."""
    body: dict[str, Any] = {
        "entry_type": "motion",
        "filed_on": "2026-04-07",
        "served_on": "2026-04-07",
        "description": "Synthetic motion",
    }
    body.update(overrides)
    return body
