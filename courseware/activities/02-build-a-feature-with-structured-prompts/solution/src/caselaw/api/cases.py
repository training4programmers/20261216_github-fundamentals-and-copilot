from datetime import date
from typing import Annotated, Literal

from fastapi import APIRouter, Query

from caselaw.api.deps import CaseServiceDep, SessionDep, SettingsDep
from caselaw.domain.queries import DEFAULT_LIMIT, CaseQuery
from caselaw.schemas import CaseOut, CasePage, CitationOut, CitingReferenceOut, SignalOut
from caselaw.services.search import search_cases

router = APIRouter(prefix="/cases", tags=["cases"])


@router.get("", response_model=CasePage)
def search(
    session: SessionDep,
    settings: SettingsDep,
    terms: Annotated[
        str | None,
        Query(
            max_length=200,
            description="Words that must all appear, in any case, in the title or the summary.",
        ),
    ] = None,
    court_id: Annotated[str | None, Query(description="Only cases from this court.")] = None,
    jurisdiction: Annotated[
        str | None, Query(description="Only cases from this jurisdiction (Westmark or Calder).")
    ] = None,
    topic: Annotated[
        str | None,
        Query(pattern=r"^[a-z-]+$", description="Only cases tagged with this topic."),
    ] = None,
    decided_from: Annotated[
        date | None, Query(description="Earliest decision date, inclusive (YYYY-MM-DD).")
    ] = None,
    decided_to: Annotated[
        date | None, Query(description="Latest decision date, inclusive (YYYY-MM-DD).")
    ] = None,
    limit: Annotated[
        int, Query(ge=1, description="Page size, up to the service's configured maximum.")
    ] = DEFAULT_LIMIT,
    offset: Annotated[int, Query(ge=0, description="Cases to skip.")] = 0,
) -> CasePage:
    query = CaseQuery(
        terms=terms,
        court_id=court_id,
        jurisdiction=jurisdiction,
        topic=topic,
        decided_from=decided_from,
        decided_to=decided_to,
        limit=limit,
        offset=offset,
    )
    result = search_cases(session, settings, query)
    return CasePage(
        items=[CaseOut.from_model(case) for case in result.items],
        limit=result.limit,
        offset=result.offset,
        total=result.total,
    )


@router.get("/{case_id}", response_model=CaseOut)
def get_case(case_id: str, service: CaseServiceDep) -> CaseOut:
    return CaseOut.from_model(service.get(case_id))


@router.get("/{case_id}/citation", response_model=CitationOut)
def get_citation(
    case_id: str,
    service: CaseServiceDep,
    style: Annotated[
        Literal["full", "short"], Query(description="The form of the citation.")
    ] = "full",
    pin: Annotated[
        int | None, Query(ge=1, description="Page the citation points to; required for short.")
    ] = None,
) -> CitationOut:
    return CitationOut(
        case_id=case_id,
        style=style,
        citation=service.formatted_citation(case_id, style, pin),
    )


@router.get("/{case_id}/citing-references", response_model=list[CitingReferenceOut])
def citing_references(case_id: str, service: CaseServiceDep) -> list[CitingReferenceOut]:
    return [
        CitingReferenceOut(
            treatment_id=treatment.id,
            citing_case_id=citing.id,
            citing_case_title=citing.title,
            citing_case_citation=citing.citation,
            court_id=court.id,
            court_name=court.name,
            decided_on=citing.decided_on,
            treatment=treatment.treatment,
            pinpoint_page=treatment.pinpoint_page,
        )
        for treatment, citing, court in service.citing_references(case_id)
    ]


@router.get("/{case_id}/signal", response_model=SignalOut)
def get_signal(case_id: str, service: CaseServiceDep) -> SignalOut:
    signal = service.signal(case_id)
    return SignalOut(
        case_id=case_id,
        signal=signal.signal,
        reason=signal.reason,
        case_ids=list(signal.case_ids),
    )
