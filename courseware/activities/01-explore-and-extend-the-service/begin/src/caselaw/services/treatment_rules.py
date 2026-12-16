"""The business rules a treatment must pass before it is recorded.

Each rule is a small function that looks at a `TreatmentContext` and returns a `RuleViolation`, or
`None` when the treatment passes. `DEFAULT_RULES` runs in order and the first violation wins, so
the order decides which reason a caller sees when more than one rule fails. Rules never query the
database; the service loads both cases into the context first.
"""

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from datetime import date

REJECTION_TITLES: dict[str, str] = {
    "case_not_found": "Case not found",
    "self_citation": "A case can't treat itself",
    "citing_case_predates_cited_case": "Citing case predates the cited case",
    "pinpoint_before_first_page": "Pinpoint before the first page",
}


@dataclass(frozen=True)
class RuleViolation:
    code: str
    detail: str
    status: int = 422

    @property
    def title(self) -> str:
        return REJECTION_TITLES[self.code]


@dataclass(frozen=True)
class CaseView:
    """The facts about one case that the treatment rules use."""

    id: str
    decided_on: date
    # The page the case's citation starts on.
    first_page: int


@dataclass(frozen=True)
class TreatmentContext:
    citing_case_id: str
    cited_case_id: str
    # None when the id didn't match a case.
    citing: CaseView | None
    cited: CaseView | None
    pinpoint_page: int | None


Rule = Callable[[TreatmentContext], RuleViolation | None]


def cases_must_exist(ctx: TreatmentContext) -> RuleViolation | None:
    for case_id, case in ((ctx.citing_case_id, ctx.citing), (ctx.cited_case_id, ctx.cited)):
        if case is None:
            return RuleViolation("case_not_found", f"No case with id {case_id}.", status=404)
    return None


def case_must_not_treat_itself(ctx: TreatmentContext) -> RuleViolation | None:
    if ctx.citing_case_id == ctx.cited_case_id:
        return RuleViolation("self_citation", f"Case {ctx.citing_case_id} can't treat itself.")
    return None


def citing_case_must_not_predate_cited_case(ctx: TreatmentContext) -> RuleViolation | None:
    if ctx.citing and ctx.cited and ctx.citing.decided_on < ctx.cited.decided_on:
        return RuleViolation(
            "citing_case_predates_cited_case",
            f"Case {ctx.citing.id} was decided on {ctx.citing.decided_on.isoformat()}, before "
            f"{ctx.cited.id} on {ctx.cited.decided_on.isoformat()}.",
        )
    return None


def pinpoint_must_not_precede_first_page(ctx: TreatmentContext) -> RuleViolation | None:
    if ctx.cited and ctx.pinpoint_page is not None and ctx.pinpoint_page < ctx.cited.first_page:
        return RuleViolation(
            "pinpoint_before_first_page",
            f"Case {ctx.cited.id} starts on page {ctx.cited.first_page}; "
            f"page {ctx.pinpoint_page} is before it.",
        )
    return None


DEFAULT_RULES: tuple[Rule, ...] = (
    cases_must_exist,
    case_must_not_treat_itself,
    citing_case_must_not_predate_cited_case,
    pinpoint_must_not_precede_first_page,
)


def first_violation(
    ctx: TreatmentContext, rules: Sequence[Rule] = DEFAULT_RULES
) -> RuleViolation | None:
    for rule in rules:
        violation = rule(ctx)
        if violation is not None:
            return violation
    return None
