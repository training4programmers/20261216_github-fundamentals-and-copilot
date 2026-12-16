"""The citator signal: a summary of how later cases have treated a case.

The signal comes from the treatments recorded against a case. Each rule is a small function that
looks at the list of `TreatmentView` and returns a `Signal`, or `None` when it doesn't apply.
`DEFAULT_RULES` runs in order and the first rule that matches decides, so the order matters when a
case has been both followed and criticized.

1. negative: overruled by a court of the same or a higher level than the cited case's court.
2. caution: criticized or questioned; also overruled by a lower court. A lower court can't overrule
   a higher one, so that treatment counts as caution until it is corrected.
3. caution: distinguished by two or more citing cases.
4. positive: followed at least once.
5. neutral: anything else, including a case nothing cites.

Rules never query the database; the service loads the views first (see
docs/adr/0003-rules-as-pure-ordered-functions.md).
"""

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from datetime import date
from typing import Literal

from caselaw.models import CourtLevel, TreatmentKind

SignalName = Literal["negative", "caution", "positive", "neutral"]


@dataclass(frozen=True)
class TreatmentView:
    """One treatment of the case being assessed, with what the rules need to know about it."""

    treatment: TreatmentKind
    citing_case_id: str
    citing_court_level: CourtLevel
    cited_court_level: CourtLevel
    citing_decided_on: date


@dataclass(frozen=True)
class Signal:
    signal: SignalName
    reason: str
    # The citing cases that decided the signal.
    case_ids: tuple[str, ...] = ()


Rule = Callable[[Sequence[TreatmentView]], Signal | None]


def _ids(views: Sequence[TreatmentView]) -> tuple[str, ...]:
    return tuple(dict.fromkeys(view.citing_case_id for view in views))


def overruled(views: Sequence[TreatmentView]) -> Signal | None:
    matches = [
        view
        for view in views
        if view.treatment == TreatmentKind.OVERRULED
        and view.citing_court_level >= view.cited_court_level
    ]
    if matches:
        return Signal("negative", "Overruled by a later decision.", _ids(matches))
    return None


def criticized_or_questioned(views: Sequence[TreatmentView]) -> Signal | None:
    matches = [
        view
        for view in views
        if view.treatment in (TreatmentKind.CRITICIZED, TreatmentKind.QUESTIONED)
        or (
            view.treatment == TreatmentKind.OVERRULED
            and view.citing_court_level < view.cited_court_level
        )
    ]
    if matches:
        return Signal("caution", "Criticized or questioned by a later decision.", _ids(matches))
    return None


def distinguished_repeatedly(views: Sequence[TreatmentView]) -> Signal | None:
    matches = [view for view in views if view.treatment == TreatmentKind.DISTINGUISHED]
    if len(_ids(matches)) >= 2:
        return Signal("caution", "Distinguished by two or more later decisions.", _ids(matches))
    return None


def followed(views: Sequence[TreatmentView]) -> Signal | None:
    matches = [view for view in views if view.treatment == TreatmentKind.FOLLOWED]
    if matches:
        return Signal("positive", "Followed by a later decision.", _ids(matches))
    return None


def otherwise_neutral(views: Sequence[TreatmentView]) -> Signal | None:
    return Signal("neutral", "No treatment that changes how far the case can be relied on.")


DEFAULT_RULES: tuple[Rule, ...] = (
    overruled,
    criticized_or_questioned,
    distinguished_repeatedly,
    followed,
    otherwise_neutral,
)


def signal_for(views: Sequence[TreatmentView], rules: Sequence[Rule] = DEFAULT_RULES) -> Signal:
    """The signal of the first rule that matches. The last default rule always matches."""
    for rule in rules:
        signal = rule(views)
        if signal is not None:
            return signal
    return Signal("neutral", "No rule applied.")
