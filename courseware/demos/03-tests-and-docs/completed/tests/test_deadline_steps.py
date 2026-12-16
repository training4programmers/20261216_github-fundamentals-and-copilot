from datetime import date

import pytest

from dockets.config import DeadlineRule
from dockets.services.deadline_rules import compute_deadline, count_days, roll_past_weekend


@pytest.mark.parametrize(
    ("served_on", "days", "expected"),
    [
        (date(2026, 4, 7), 1, date(2026, 4, 8)),  # Tuesday to Wednesday
        (date(2026, 4, 7), 10, date(2026, 4, 17)),  # Tuesday to Friday
        (date(2026, 4, 10), 1, date(2026, 4, 11)),  # Friday to Saturday, not rolled by this step
        (date(2026, 4, 10), 3, date(2026, 4, 13)),  # Friday to Monday
    ],
)
def test_count_days_adds_calendar_days_without_skipping_weekends(
    served_on: date, days: int, expected: date
) -> None:
    assert count_days(served_on, days) == expected


@pytest.mark.parametrize(
    ("day", "expected"),
    [
        (date(2026, 4, 11), date(2026, 4, 13)),  # Saturday to Monday
        (date(2026, 4, 12), date(2026, 4, 13)),  # Sunday to Monday
    ],
)
def test_roll_past_weekend_moves_saturday_and_sunday_to_monday(day: date, expected: date) -> None:
    assert roll_past_weekend(day) == expected


@pytest.mark.parametrize(
    "day",
    [
        date(2026, 4, 13),  # Monday
        date(2026, 4, 14),  # Tuesday
        date(2026, 4, 15),  # Wednesday
        date(2026, 4, 16),  # Thursday
        date(2026, 4, 17),  # Friday
    ],
)
def test_roll_past_weekend_leaves_weekdays_alone(day: date) -> None:
    assert roll_past_weekend(day) == day


@pytest.mark.parametrize(
    ("days", "served_on", "due_on"),
    [
        pytest.param(3, date(2026, 4, 10), date(2026, 4, 13), id="friday-plus-3-is-monday"),
        pytest.param(1, date(2026, 4, 10), date(2026, 4, 13), id="friday-plus-1-rolls"),
        pytest.param(2, date(2026, 4, 10), date(2026, 4, 13), id="friday-plus-2-rolls"),
        pytest.param(10, date(2026, 4, 7), date(2026, 4, 17), id="ten-days-lands-on-friday"),
        pytest.param(7, date(2026, 4, 11), date(2026, 4, 20), id="saturday-service-rolls"),
        pytest.param(14, date(2026, 4, 12), date(2026, 4, 27), id="sunday-service-rolls"),
        pytest.param(21, date(2026, 12, 15), date(2027, 1, 5), id="crosses-the-year-boundary"),
        pytest.param(10, date(2026, 12, 23), date(2027, 1, 4), id="new-year-saturday-rolls"),
        pytest.param(14, date(2028, 2, 15), date(2028, 2, 29), id="lands-on-a-leap-day"),
        pytest.param(14, date(2027, 2, 15), date(2027, 3, 1), id="no-leap-day-in-2027"),
        pytest.param(14, date(2032, 2, 15), date(2032, 3, 1), id="leap-day-sunday-rolls"),
    ],
)
def test_edge_case_deadlines(days: int, served_on: date, due_on: date) -> None:
    rules = {
        "motion": DeadlineRule(rule=f"test-{days}d", kind="opposition_due", days_after_service=days)
    }

    deadline = compute_deadline("motion", served_on, rules)

    assert deadline is not None
    assert deadline.due_on == due_on
