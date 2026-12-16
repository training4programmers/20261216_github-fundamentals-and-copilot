from fastapi import APIRouter

from caselaw.api.deps import TreatmentServiceDep
from caselaw.schemas import TreatmentCreate, TreatmentOut
from caselaw.services.treatment_service import TreatmentRequest

router = APIRouter(prefix="/treatments", tags=["treatments"])


@router.post("", response_model=TreatmentOut, status_code=201)
def record_treatment(body: TreatmentCreate, service: TreatmentServiceDep) -> TreatmentOut:
    treatment = service.record(
        TreatmentRequest(
            citing_case_id=body.citing_case_id,
            cited_case_id=body.cited_case_id,
            treatment=body.treatment,
            pinpoint_page=body.pinpoint_page,
        )
    )
    return TreatmentOut.model_validate(treatment)
