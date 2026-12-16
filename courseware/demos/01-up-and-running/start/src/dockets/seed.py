"""Synthetic seed data for local runs and tests.

Every court, party, attorney, and docket number here is invented; Westmark and Calder are
fictional jurisdictions. No real case or person may appear in this repository, in tests, or in
prompts. Deadlines are computed by the same rules the service applies to a newly recorded entry.
"""

from datetime import UTC, date, datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from dockets.config import Settings
from dockets.models import Court, Deadline, DocketEntry, Matter
from dockets.services.deadline_rules import compute_deadline

RECORDED_AT = datetime(2026, 1, 5, 9, 0, tzinfo=UTC)

COURTS: tuple[tuple[str, str, str], ...] = (
    ("CD-DIST", "Calder District Court", "Calder"),
    ("WM-APP", "Westmark Court of Appeal", "Westmark"),
    ("WM-DIST", "Westmark District Court", "Westmark"),
)

# (id, docket number, caption, court, opened on, status, responsible attorney)
MATTERS: tuple[tuple[str, str, str, str, date, str, str], ...] = (
    (
        "MAT-1001",
        "WM-CV-2026-00412",
        "Harlow v. Brandt Logistics Co.",
        "WM-DIST",
        date(2026, 2, 10),
        "open",
        "Marguerite Voss",
    ),
    (
        "MAT-1002",
        "WM-CV-2026-00587",
        "Castellane Mills v. Orrin Freight Partners",
        "WM-DIST",
        date(2026, 3, 2),
        "open",
        "Tobias Reinholt",
    ),
    (
        "MAT-1003",
        "WM-CV-2026-01034",
        "Dunmore Holdings v. Tessaly Property Group",
        "WM-DIST",
        date(2026, 11, 3),
        "open",
        "Marguerite Voss",
    ),
    (
        "MAT-1004",
        "WM-AP-2026-00071",
        "Brandt Logistics Co. v. Harlow",
        "WM-APP",
        date(2026, 3, 20),
        "open",
        "Imani Okafor-Lindqvist",
    ),
    (
        "MAT-1005",
        "CD-CV-2026-00298",
        "Ostrander v. Kellmar Industrial Supply",
        "CD-DIST",
        date(2026, 1, 14),
        "open",
        "Daniel Ashcombe",
    ),
    (
        "MAT-1006",
        "CD-CV-2026-00733",
        "Valmont Credit Cooperative v. Pryce",
        "CD-DIST",
        date(2026, 11, 23),
        "open",
        "Odalys Verrick",
    ),
    (
        "MAT-1007",
        "CD-CV-2025-01102",
        "Ferris v. Lindqvist Marine Services",
        "CD-DIST",
        date(2025, 9, 8),
        "closed",
        "Daniel Ashcombe",
    ),
    (
        "MAT-1008",
        "WM-CV-2026-00921",
        "Aldous Renewable Fuels v. Marchetti",
        "WM-DIST",
        date(2026, 9, 14),
        "open",
        "Tobias Reinholt",
    ),
)

# (matter, entry type, filed on, served on, description), in filing order per matter.
ENTRIES: tuple[tuple[str, str, date, date | None, str], ...] = (
    (
        "MAT-1001",
        "complaint",
        date(2026, 2, 10),
        date(2026, 2, 12),
        "Complaint for breach of contract",
    ),
    ("MAT-1001", "answer", date(2026, 3, 4), date(2026, 3, 4), "Answer and affirmative defenses"),
    (
        "MAT-1001",
        "motion",
        date(2026, 3, 18),
        date(2026, 3, 18),
        "Motion for partial summary judgment",
    ),
    (
        "MAT-1001",
        "opposition",
        date(2026, 3, 31),
        date(2026, 3, 31),
        "Opposition to partial summary judgment",
    ),
    ("MAT-1001", "order", date(2026, 4, 2), None, "Order setting hearing on the motion"),
    (
        "MAT-1002",
        "complaint",
        date(2026, 3, 2),
        date(2026, 3, 7),
        "Complaint for unpaid freight charges",
    ),
    ("MAT-1002", "notice", date(2026, 3, 9), None, "Notice of appearance for the defendant"),
    ("MAT-1002", "answer", date(2026, 3, 27), date(2026, 3, 27), "Answer"),
    (
        "MAT-1002",
        "motion",
        date(2026, 4, 1),
        date(2026, 4, 3),
        "Motion to compel production of shipping records",
    ),
    (
        "MAT-1003",
        "complaint",
        date(2026, 11, 3),
        date(2026, 12, 4),
        "Complaint for breach of lease",
    ),
    ("MAT-1003", "notice", date(2026, 12, 8), None, "Notice of appearance for the defendant"),
    ("MAT-1004", "notice", date(2026, 3, 20), None, "Notice of appeal"),
    (
        "MAT-1004",
        "motion",
        date(2026, 4, 10),
        date(2026, 4, 12),
        "Motion to extend the briefing schedule",
    ),
    (
        "MAT-1005",
        "complaint",
        date(2026, 1, 14),
        date(2026, 1, 16),
        "Complaint for product liability",
    ),
    ("MAT-1005", "answer", date(2026, 2, 5), date(2026, 2, 5), "Answer"),
    (
        "MAT-1005",
        "motion",
        date(2026, 6, 8),
        date(2026, 6, 8),
        "Motion to exclude expert testimony",
    ),
    (
        "MAT-1005",
        "opposition",
        date(2026, 6, 19),
        date(2026, 6, 19),
        "Opposition to the motion to exclude",
    ),
    (
        "MAT-1006",
        "complaint",
        date(2026, 11, 23),
        date(2026, 12, 11),
        "Complaint for repayment of a loan",
    ),
    (
        "MAT-1007",
        "complaint",
        date(2025, 9, 8),
        date(2025, 9, 10),
        "Complaint for breach of warranty",
    ),
    ("MAT-1007", "answer", date(2025, 9, 30), date(2025, 9, 30), "Answer"),
    ("MAT-1007", "order", date(2026, 1, 12), None, "Order of dismissal with prejudice"),
    (
        "MAT-1008",
        "complaint",
        date(2026, 9, 14),
        date(2026, 9, 16),
        "Complaint for breach of supply agreement",
    ),
    ("MAT-1008", "answer", date(2026, 10, 6), date(2026, 10, 6), "Answer and counterclaim"),
    (
        "MAT-1008",
        "motion",
        date(2026, 12, 2),
        date(2026, 12, 2),
        "Motion to dismiss the counterclaim",
    ),
)


def seed(session: Session, settings: Settings) -> None:
    """Insert the seed courts, matters, entries, and deadlines into an empty database."""
    if session.scalar(select(func.count()).select_from(Matter)):
        return
    for court_id, name, jurisdiction in COURTS:
        session.add(Court(id=court_id, name=name, jurisdiction=jurisdiction))
    for matter_id, docket_number, caption, court_id, opened_on, status, attorney in MATTERS:
        session.add(
            Matter(
                id=matter_id,
                docket_number=docket_number,
                caption=caption,
                court_id=court_id,
                opened_on=opened_on,
                status=status,
                responsible_attorney=attorney,
            )
        )
    session.flush()
    for matter_id, entry_type, filed_on, served_on, description in ENTRIES:
        entry = DocketEntry(
            matter_id=matter_id,
            entry_type=entry_type,
            filed_on=filed_on,
            served_on=served_on,
            description=description,
            recorded_at=RECORDED_AT,
        )
        session.add(entry)
        session.flush()
        computed = compute_deadline(entry_type, served_on, settings.deadline_rules)
        if computed is not None:
            session.add(
                Deadline(
                    matter_id=matter_id,
                    entry_id=entry.id,
                    kind=computed.kind,
                    due_on=computed.due_on,
                    rule=computed.rule,
                )
            )
    session.commit()
