from fastapi.testclient import TestClient

from tests.support import treatment_body


def test_recording_a_treatment_returns_201_with_the_clock_time(client: TestClient) -> None:
    response = client.post("/treatments", json=treatment_body())

    assert response.status_code == 201
    body = response.json()
    assert body["treatment"] == "followed"
    assert body["recorded_at"].startswith("2026-03-16T14:30:00")


def test_a_recorded_treatment_appears_in_the_citing_references(client: TestClient) -> None:
    client.post("/treatments", json=treatment_body(citing_case_id="CASE-1022"))

    references = client.get("/cases/CASE-1003/citing-references").json()

    assert references[0]["citing_case_id"] == "CASE-1016"
    assert "CASE-1022" in [r["citing_case_id"] for r in references]


def test_an_unknown_case_is_a_404(client: TestClient) -> None:
    response = client.post("/treatments", json=treatment_body(cited_case_id="CASE-0000"))

    assert response.status_code == 404
    assert response.json()["code"] == "case_not_found"


def test_a_case_cannot_treat_itself(client: TestClient) -> None:
    response = client.post("/treatments", json=treatment_body(cited_case_id="CASE-1016"))

    assert response.status_code == 422
    assert response.json()["code"] == "self_citation"


def test_the_citing_case_must_not_predate_the_cited_case(client: TestClient) -> None:
    response = client.post(
        "/treatments",
        json=treatment_body(
            citing_case_id="CASE-1003", cited_case_id="CASE-1016", pinpoint_page=None
        ),
    )

    assert response.status_code == 422
    assert response.json()["code"] == "citing_case_predates_cited_case"


def test_a_pinpoint_before_the_first_page_is_rejected(client: TestClient) -> None:
    response = client.post("/treatments", json=treatment_body(pinpoint_page=300))

    assert response.status_code == 422
    assert response.json()["code"] == "pinpoint_before_first_page"


def test_an_unknown_treatment_kind_fails_validation(client: TestClient) -> None:
    response = client.post("/treatments", json=treatment_body(treatment="praised"))

    assert response.status_code == 422
    assert response.json()["code"] == "validation_error"
