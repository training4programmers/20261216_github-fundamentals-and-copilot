"""Test helpers shared by the test modules."""

from datetime import date, datetime, timedelta
from typing import Any

from caselaw.models import CourtLevel, TreatmentKind
from caselaw.services.citator_rules import TreatmentView


class FrozenClock:
    """A clock that only moves when a test moves it."""

    def __init__(self, at: datetime) -> None:
        if at.tzinfo is None:
            raise ValueError("FrozenClock needs a timezone-aware datetime")
        self._now = at

    def now(self) -> datetime:
        return self._now

    def set(self, at: datetime) -> None:
        self._now = at

    def advance(self, delta: timedelta) -> None:
        self._now += delta


def treatment_body(**overrides: Any) -> dict[str, Any]:
    """A valid treatment: CASE-1016 (2026) following CASE-1003 (2022), whose citation starts on
    page 301."""
    body: dict[str, Any] = {
        "citing_case_id": "CASE-1016",
        "cited_case_id": "CASE-1003",
        "treatment": "followed",
        "pinpoint_page": 310,
    }
    body.update(overrides)
    return body


def case_ids(page: dict[str, Any]) -> list[str]:
    """The ids of the cases in a search response, in order."""
    return [item["id"] for item in page["items"]]


def view(
    treatment: TreatmentKind,
    *,
    citing_case_id: str = "CASE-9001",
    citing_level: CourtLevel = CourtLevel.APPELLATE,
    cited_level: CourtLevel = CourtLevel.APPELLATE,
) -> TreatmentView:
    """A treatment as the citator rules see it."""
    return TreatmentView(
        treatment=treatment,
        citing_case_id=citing_case_id,
        citing_court_level=citing_level,
        cited_court_level=cited_level,
        citing_decided_on=date(2025, 1, 1),
    )
