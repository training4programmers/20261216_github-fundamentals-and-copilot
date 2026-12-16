"""Reading a case, the references that cite it, and its citator signal."""

from sqlalchemy.orm import Session

from caselaw.domain.citations import (
    format_full_citation,
    format_short_citation,
    parse_citation,
)
from caselaw.domain.errors import CaseNotFound
from caselaw.models import Case, Court, Treatment
from caselaw.repositories import cases as cases_repo
from caselaw.repositories import courts as courts_repo
from caselaw.repositories import treatments as treatments_repo
from caselaw.services.citator_rules import Signal, TreatmentView, signal_for


class CaseService:
    def __init__(self, session: Session) -> None:
        self._session = session

    def get(self, case_id: str) -> Case:
        case = cases_repo.get(self._session, case_id)
        if case is None:
            raise CaseNotFound(f"No case with id {case_id}.")
        return case

    def formatted_citation(self, case_id: str, style: str, pin: int | None) -> str:
        """The case's citation in the `full` or `short` form."""
        case = self.get(case_id)
        citation = parse_citation(case.citation)
        if style == "short":
            return format_short_citation(case.title, citation, pin)
        court = courts_repo.get(self._session, case.court_id)
        assert court is not None
        return format_full_citation(
            case.title, citation, court.citation_abbreviation, case.decided_on.year, pin
        )

    def citing_references(self, case_id: str) -> list[tuple[Treatment, Case, Court]]:
        """Each treatment of the case with the citing case and its court, newest citing first."""
        self.get(case_id)
        return treatments_repo.citing_rows(self._session, case_id)

    def signal(self, case_id: str) -> Signal:
        case = self.get(case_id)
        cited_court = courts_repo.get(self._session, case.court_id)
        assert cited_court is not None
        views = [
            TreatmentView(
                treatment=treatment.treatment,
                citing_case_id=citing.id,
                citing_court_level=citing_court.level,
                cited_court_level=cited_court.level,
                citing_decided_on=citing.decided_on,
            )
            for treatment, citing, citing_court in treatments_repo.citing_rows(
                self._session, case_id
            )
        ]
        return signal_for(views)
