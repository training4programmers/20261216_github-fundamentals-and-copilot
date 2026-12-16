"""Recording treatments."""

from collections.abc import Sequence
from dataclasses import dataclass

from sqlalchemy.orm import Session

from caselaw.clock import Clock
from caselaw.domain.citations import parse_citation
from caselaw.domain.errors import RuleRejected
from caselaw.models import Case, Treatment, TreatmentKind
from caselaw.repositories import cases as cases_repo
from caselaw.repositories import treatments as treatments_repo
from caselaw.services.treatment_rules import (
    DEFAULT_RULES,
    CaseView,
    Rule,
    TreatmentContext,
    first_violation,
)


@dataclass(frozen=True)
class TreatmentRequest:
    citing_case_id: str
    cited_case_id: str
    treatment: TreatmentKind
    pinpoint_page: int | None = None


def _view(case: Case | None) -> CaseView | None:
    if case is None:
        return None
    return CaseView(
        id=case.id, decided_on=case.decided_on, first_page=parse_citation(case.citation).page
    )


class TreatmentService:
    def __init__(
        self, session: Session, clock: Clock, rules: Sequence[Rule] = DEFAULT_RULES
    ) -> None:
        self._session = session
        self._clock = clock
        self._rules = rules

    def record(self, request: TreatmentRequest) -> Treatment:
        """Record that one case treated another, if every rule passes."""
        context = TreatmentContext(
            citing_case_id=request.citing_case_id,
            cited_case_id=request.cited_case_id,
            citing=_view(cases_repo.get(self._session, request.citing_case_id)),
            cited=_view(cases_repo.get(self._session, request.cited_case_id)),
            pinpoint_page=request.pinpoint_page,
        )
        violation = first_violation(context, self._rules)
        if violation is not None:
            raise RuleRejected(
                status=violation.status,
                code=violation.code,
                title=violation.title,
                detail=violation.detail,
            )
        treatment = treatments_repo.add(
            self._session,
            Treatment(
                citing_case_id=request.citing_case_id,
                cited_case_id=request.cited_case_id,
                treatment=request.treatment,
                pinpoint_page=request.pinpoint_page,
                recorded_at=self._clock.now(),
            ),
        )
        self._session.commit()
        return treatment
