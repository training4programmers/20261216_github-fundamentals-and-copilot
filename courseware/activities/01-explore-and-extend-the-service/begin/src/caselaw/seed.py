"""Synthetic seed data for local runs and tests.

Every court, case, party, judge, docket number, and citation here is invented, and so are the
jurisdictions (Westmark and Calder). No real case or person may appear in this repository, in
tests, or in prompts.
"""

from datetime import UTC, date, datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from caselaw.models import Case, Court, CourtLevel, Treatment, TreatmentKind

# (id, name, jurisdiction, level, abbreviation in a citation's parenthetical)
SEED_COURTS: tuple[tuple[str, str, str, CourtLevel, str], ...] = (
    ("WM-SUP", "Supreme Court of Westmark", "Westmark", CourtLevel.SUPREME, "Wm."),
    ("WM-APP", "Westmark Court of Appeals", "Westmark", CourtLevel.APPELLATE, "Wm. Ct. App."),
    ("WM-DIST", "Westmark District Court", "Westmark", CourtLevel.TRIAL, "Wm. Dist. Ct."),
    ("CD-SUP", "Supreme Court of Calder", "Calder", CourtLevel.SUPREME, "Cald."),
    ("CD-APP", "Calder Court of Appeals", "Calder", CourtLevel.APPELLATE, "Cald. Ct. App."),
)

# (id, title, citation, court id, decided on, docket number, summary, topics)
SEED_CASES: tuple[tuple[str, str, str, str, date, str, str, str], ...] = (
    (
        "CASE-1001",
        "Pellman v. Ostrander Mutual Insurance Co.",
        "188 Wm. 412",
        "WM-SUP",
        date(2019, 6, 14),
        "SC-2018-0231",
        "An insurer that delays a claim decision without a stated reason breaches the duty of "
        "good faith and owes the insured the interest the delay cost.",
        "insurance,contracts",
    ),
    (
        "CASE-1002",
        "Dunmore Holdings v. Tavish Property Group",
        "191 Wm. 77",
        "WM-SUP",
        date(2020, 9, 22),
        "SC-2019-0457",
        "A landlord who accepts partial rent after serving a notice to quit waives the notice "
        "unless the lease says otherwise in plain terms.",
        "landlord-tenant",
    ),
    (
        "CASE-1003",
        "Okafor v. Westmark Department of Labor",
        "195 Wm. 301",
        "WM-SUP",
        date(2022, 3, 18),
        "SC-2021-0112",
        "An agency's interpretation of its own wage-notice rule is reviewed for reasonableness, "
        "not replaced by the court's reading.",
        "administrative-law,employment",
    ),
    (
        "CASE-1004",
        "In re Marlowe Data Services Subpoena",
        "199 Wm. 140",
        "WM-SUP",
        date(2023, 11, 9),
        "SC-2022-0390",
        "A subpoena for customer records must be narrowed to the accounts tied to the "
        "investigation before a data processor is compelled to comply.",
        "data-privacy",
    ),
    (
        "CASE-1005",
        "Stanhope v. Greaves Freight Lines",
        "203 Wm. 55",
        "WM-SUP",
        date(2025, 5, 15),
        "SC-2024-0068",
        "A carrier owes a duty of reasonable care to the driver of another vehicle at a loading "
        "dock it controls.",
        "negligence",
    ),
    (
        "CASE-1006",
        "Whitcombe v. Aldous Health Plan",
        "205 Wm. 389",
        "WM-SUP",
        date(2026, 2, 26),
        "SC-2025-0204",
        "A health plan must give the reason for a coverage denial in terms the member can answer.",
        "insurance",
    ),
    (
        "CASE-1007",
        "Ferrand v. Isle Harbor Shipping Co.",
        "84 Cald. 233",
        "CD-SUP",
        date(2019, 10, 3),
        "S-2018-0715",
        "A forum clause in a shipping contract binds a consignee that accepted the goods under "
        "the contract's terms.",
        "contracts",
    ),
    (
        "CASE-1008",
        "Calloway v. Marsh End Estates",
        "88 Cald. 19",
        "CD-SUP",
        date(2021, 4, 8),
        "S-2020-0233",
        "A tenant may withhold rent for a failure to repair only after written notice and a "
        "reasonable time to cure.",
        "landlord-tenant",
    ),
    (
        "CASE-1009",
        "Tremaine Analytics v. Office of the Calder Information Commissioner",
        "91 Cald. 270",
        "CD-SUP",
        date(2024, 3, 31),
        "S-2023-0546",
        "The commissioner may order a data broker to delete records it holds without a lawful "
        "basis, but may not bar it from collecting new records.",
        "data-privacy,administrative-law",
    ),
    (
        "CASE-1010",
        "Rourke v. Linden Falls Municipal Transit",
        "93 Cald. 102",
        "CD-SUP",
        date(2025, 8, 21),
        "S-2024-0301",
        "A public transit operator is liable for a platform injury when it knew of the hazard "
        "and did not warn riders.",
        "negligence",
    ),
    (
        "CASE-1011",
        "Harlow v. Brandt Logistics Co.",
        "41 Wm. App. 3d 212",
        "WM-APP",
        date(2023, 7, 12),
        "AP-2022-1144",
        "A warehouse operator that sets the pace of loading work owes its workers reasonable "
        "care against injuries the pace makes foreseeable.",
        "negligence,employment",
    ),
    (
        "CASE-1012",
        "Vance v. Corriveau Staffing",
        "38 Wm. App. 3d 90",
        "WM-APP",
        date(2021, 12, 2),
        "AP-2020-0987",
        "A staffing agency and the business it places a worker with are joint employers for "
        "overtime if both control the worker's schedule.",
        "employment",
    ),
    (
        "CASE-1013",
        "Sorrel Bakeries v. Ludgate Realty Trust",
        "29 Wm. App. 2d 455",
        "WM-APP",
        date(2019, 2, 27),
        "AP-2018-0412",
        "A commercial tenant's duty to pay rent continues during repairs unless the lease "
        "provides an abatement.",
        "landlord-tenant,contracts",
    ),
    (
        "CASE-1014",
        "Imrie v. Dacre Casualty Group",
        "44 Wm. App. 3d 301",
        "WM-APP",
        date(2024, 9, 30),
        "AP-2023-1305",
        "An exclusion for water damage does not reach a loss caused by a failed pump that the "
        "policy separately covers.",
        "insurance",
    ),
    (
        "CASE-1015",
        "Brightwater Clinics v. Penhallow",
        "45 Wm. App. 3d 18",
        "WM-APP",
        date(2025, 1, 30),
        "AP-2024-0074",
        "A clinic's patient-records vendor contract must restrict the vendor's use of records to "
        "the services the clinic ordered.",
        "data-privacy,contracts",
    ),
    (
        "CASE-1016",
        "Teague v. Northmoor Water Authority",
        "47 Wm. App. 3d 160",
        "WM-APP",
        date(2026, 3, 31),
        "AP-2025-0618",
        "A water authority's rate decision must rest on findings the record supports and the "
        "authority must publish its reasons.",
        "administrative-law",
    ),
    (
        "CASE-1017",
        "Ashgrove v. Penrose Hauling Ltd.",
        "17 Cald. App. 2d 340",
        "CD-APP",
        date(2020, 5, 27),
        "A-2019-0521",
        "A hauler that lets a driver exceed the hours limit is negligent toward other road "
        "users when fatigue causes a collision.",
        "negligence",
    ),
    (
        "CASE-1018",
        "Valdane v. Corbel Software Inc.",
        "19 Cald. App. 2d 71",
        "CD-APP",
        date(2022, 8, 16),
        "A-2021-0809",
        "A software license that lets the vendor collect usage data must say what data it "
        "collects and for how long it keeps it.",
        "contracts,data-privacy",
    ),
    (
        "CASE-1019",
        "Merrow v. Keld & Associates",
        "20 Cald. App. 2d 208",
        "CD-APP",
        date(2023, 2, 9),
        "A-2022-0044",
        "A non-compete clause that covers clients the employee never served is unenforceable "
        "as written.",
        "employment,contracts",
    ),
    (
        "CASE-1020",
        "Quill v. Hartsmere Apartments",
        "12 Wm. Dist. 77",
        "WM-DIST",
        date(2024, 4, 18),
        "DC-2023-4410",
        "A landlord must return a deposit within thirty days or itemize the deductions in writing.",
        "landlord-tenant",
    ),
    (
        "CASE-1021",
        "Nasseri v. Oakhollow Insurance Co.",
        "12 Wm. Dist. 305",
        "WM-DIST",
        date(2025, 3, 14),
        "DC-2024-1127",
        "An insurer that relies on a late-notice defense must show the delay prejudiced its "
        "investigation.",
        "insurance",
    ),
    (
        "CASE-1022",
        "Lindqvist v. Brandt Logistics Co.",
        "13 Wm. Dist. 41",
        "WM-DIST",
        date(2025, 10, 27),
        "DC-2025-0833",
        "A delivery driver injured on a fixed route may sue the carrier for negligence "
        "without first exhausting the workers' compensation claim.",
        "employment,negligence",
    ),
)

# (citing case id, cited case id, treatment, pinpoint page in the cited case)
SEED_TREATMENTS: tuple[tuple[str, str, TreatmentKind, int | None], ...] = (
    ("CASE-1003", "CASE-1013", TreatmentKind.OVERRULED, 460),
    ("CASE-1012", "CASE-1013", TreatmentKind.FOLLOWED, 459),
    ("CASE-1012", "CASE-1002", TreatmentKind.FOLLOWED, 79),
    ("CASE-1016", "CASE-1002", TreatmentKind.CRITICIZED, 80),
    ("CASE-1014", "CASE-1001", TreatmentKind.FOLLOWED, 415),
    ("CASE-1021", "CASE-1001", TreatmentKind.FOLLOWED, 413),
    ("CASE-1006", "CASE-1001", TreatmentKind.CITED, 420),
    ("CASE-1015", "CASE-1004", TreatmentKind.DISTINGUISHED, 142),
    ("CASE-1016", "CASE-1004", TreatmentKind.DISTINGUISHED, 145),
    ("CASE-1022", "CASE-1005", TreatmentKind.DISTINGUISHED, 58),
    ("CASE-1022", "CASE-1011", TreatmentKind.FOLLOWED, 215),
    ("CASE-1011", "CASE-1012", TreatmentKind.QUESTIONED, 92),
    ("CASE-1018", "CASE-1007", TreatmentKind.CRITICIZED, 240),
    ("CASE-1019", "CASE-1007", TreatmentKind.CITED, 236),
    ("CASE-1017", "CASE-1007", TreatmentKind.CITED, 240),
    ("CASE-1010", "CASE-1008", TreatmentKind.OVERRULED, 22),
    ("CASE-1010", "CASE-1009", TreatmentKind.FOLLOWED, 275),
    ("CASE-1018", "CASE-1017", TreatmentKind.CITED, 345),
    ("CASE-1019", "CASE-1017", TreatmentKind.FOLLOWED, 342),
    ("CASE-1015", "CASE-1014", TreatmentKind.CITED, 305),
    ("CASE-1004", "CASE-1003", TreatmentKind.CITED, 305),
    ("CASE-1016", "CASE-1003", TreatmentKind.FOLLOWED, 303),
    ("CASE-1021", "CASE-1020", TreatmentKind.CITED, 80),
    ("CASE-1020", "CASE-1013", TreatmentKind.CITED, None),
)

# The seed isn't a request, so its treatments carry a fixed time rather than one from the clock.
RECORDED_AT = datetime(2026, 4, 1, 9, 0, tzinfo=UTC)


def seed(session: Session) -> None:
    """Insert the seed courts, cases, and treatments into an empty database."""
    if session.scalar(select(func.count()).select_from(Court)):
        return
    for court_id, name, jurisdiction, level, abbreviation in SEED_COURTS:
        session.add(
            Court(
                id=court_id,
                name=name,
                jurisdiction=jurisdiction,
                level=level,
                citation_abbreviation=abbreviation,
            )
        )
    for case_id, title, citation, court_id, decided_on, docket, summary, topics in SEED_CASES:
        session.add(
            Case(
                id=case_id,
                title=title,
                citation=citation,
                court_id=court_id,
                decided_on=decided_on,
                docket_number=docket,
                summary=summary,
                topics=topics,
            )
        )
    for citing_id, cited_id, kind, pinpoint in SEED_TREATMENTS:
        session.add(
            Treatment(
                citing_case_id=citing_id,
                cited_case_id=cited_id,
                treatment=kind,
                pinpoint_page=pinpoint,
                recorded_at=RECORDED_AT,
            )
        )
    session.commit()
