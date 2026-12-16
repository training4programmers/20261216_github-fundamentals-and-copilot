from fastapi.testclient import TestClient


def test_an_open_matter_has_three_caption_lines(client: TestClient) -> None:
    response = client.get("/matters/MAT-1001/caption")

    assert response.status_code == 200
    assert response.json() == {
        "matter_id": "MAT-1001",
        "lines": [
            "IN THE WESTMARK DISTRICT COURT",
            "HARLOW v. BRANDT LOGISTICS CO.",
            "Case No. WM-CV-2026-00412",
        ],
    }


def test_an_appeal_uses_no_without_case(client: TestClient) -> None:
    lines = client.get("/matters/MAT-1004/caption").json()["lines"]

    assert lines[0] == "IN THE WESTMARK COURT OF APPEAL"
    assert lines[2] == "No. WM-AP-2026-00071"


def test_a_closed_matter_ends_with_the_closed_marker(client: TestClient) -> None:
    lines = client.get("/matters/MAT-1007/caption").json()["lines"]

    assert lines[-1] == "(CLOSED)"
    assert len(lines) == 4


def test_an_unknown_matter_is_a_404(client: TestClient) -> None:
    response = client.get("/matters/MAT-9999/caption")

    assert response.status_code == 404
    assert response.headers["content-type"] == "application/problem+json"
