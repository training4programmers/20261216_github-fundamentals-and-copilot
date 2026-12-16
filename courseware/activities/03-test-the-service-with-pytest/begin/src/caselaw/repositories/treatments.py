from sqlalchemy import select
from sqlalchemy.orm import Session

from caselaw.models import Case, Court, Treatment


def add(session: Session, treatment: Treatment) -> Treatment:
    session.add(treatment)
    session.flush()
    return treatment


def citing_rows(session: Session, cited_case_id: str) -> list[tuple[Treatment, Case, Court]]:
    """The treatments of a case with their citing cases and courts, newest citing case first."""
    statement = (
        select(Treatment, Case, Court)
        .join(Case, Case.id == Treatment.citing_case_id)
        .join(Court, Court.id == Case.court_id)
        .where(Treatment.cited_case_id == cited_case_id)
        .order_by(Case.decided_on.desc(), Treatment.id)
    )
    return [(treatment, case, court) for treatment, case, court in session.execute(statement)]
