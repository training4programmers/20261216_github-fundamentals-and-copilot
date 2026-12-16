"""The rules that turn a recorded docket entry into a response deadline.

Pure functions: no database and no clock. The periods come from `DeadlineRule` settings
(docs/adr/0002-deadline-rules-in-configuration.md). A deadline is computed in ordered steps: count
calendar days from the service date, then roll the result forward past a weekend.
"""

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import date, timedelta

from dockets.config import DeadlineRule

SATURDAY = 5
SUNDAY = 6


@dataclass(frozen=True)
class ComputedDeadline:
    kind: str
    due_on: date
    rule: str


def count_days(served_on: date, days_after_service: int) -> date:
    """Step 1: the date `days_after_service` calendar days after service."""
    return served_on + timedelta(days=days_after_service)


def roll_past_weekend(day: date) -> date:
    """Step 2: a Saturday or Sunday moves to the following Monday; other days are unchanged."""
    if day.weekday() == SATURDAY:
        return day + timedelta(days=2)
    if day.weekday() == SUNDAY:
        return day + timedelta(days=1)
    return day


def compute_deadline(
    entry_type: str, served_on: date | None, rules: Mapping[str, DeadlineRule]
) -> ComputedDeadline | None:
    """The deadline a recorded entry creates, or None.

    Entry types without a rule create no deadline. A type with a rule but no service date has
    nothing to count from yet, so it creates none either.
    """
    rule = rules.get(entry_type)
    if rule is None or served_on is None:
        return None
    due_on = roll_past_weekend(count_days(served_on, rule.days_after_service))
    return ComputedDeadline(kind=rule.kind, due_on=due_on, rule=rule.rule)
