from datetime import date

import pytest

from dockets.config import DeadlineRule, default_deadline_rules
from dockets.services.deadline_rules import compute_deadline

RULES = default_deadline_rules()
TUESDAY = date(2026, 4, 7)


@pytest.mark.parametrize(
    ("entry_type", "kind", "due_on", "rule"),
    [
        ("complaint", "answer_due", date(2026, 4, 28), "answer-21d"),
        ("motion", "opposition_due", date(2026, 4, 21), "opposition-14d"),
        ("opposition", "reply_due", date(2026, 4, 14), "reply-7d"),
        ("order", "compliance_due", date(2026, 5, 7), "compliance-30d"),
    ],
)
def test_each_entry_type_counts_from_the_service_date(
    entry_type: str, kind: str, due_on: date, rule: str
) -> None:
    deadline = compute_deadline(entry_type, TUESDAY, RULES)

    assert deadline is not None
    assert (deadline.kind, deadline.due_on, deadline.rule) == (kind, due_on, rule)


@pytest.mark.parametrize("entry_type", ["answer", "notice"])
def test_other_entry_types_create_no_deadline(entry_type: str) -> None:
    assert compute_deadline(entry_type, TUESDAY, RULES) is None


def test_no_service_date_means_no_deadline_yet() -> None:
    assert compute_deadline("complaint", None, RULES) is None


def test_a_saturday_result_moves_to_monday() -> None:
    rules = {"motion": DeadlineRule(rule="test-11d", kind="opposition_due", days_after_service=11)}

    deadline = compute_deadline("motion", date(2026, 4, 7), rules)

    assert deadline is not None
    assert deadline.due_on == date(2026, 4, 20)  # Saturday the 18th


def test_a_sunday_result_moves_to_monday() -> None:
    rules = {"motion": DeadlineRule(rule="test-12d", kind="opposition_due", days_after_service=12)}

    deadline = compute_deadline("motion", date(2026, 4, 7), rules)

    assert deadline is not None
    assert deadline.due_on == date(2026, 4, 20)  # Sunday the 19th


def test_a_saturday_service_date_rolls_its_deadline_to_monday() -> None:
    deadline = compute_deadline("complaint", date(2026, 3, 7), RULES)

    assert deadline is not None
    assert deadline.due_on == date(2026, 3, 30)  # Saturday the 28th
