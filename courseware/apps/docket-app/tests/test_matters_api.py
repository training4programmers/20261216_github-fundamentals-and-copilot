from fastapi.testclient import TestClient

from tests.support import matter_body


def test_list_matters(client: TestClient) -> None:
    matters = client.get("/matters").json()

    assert [m["id"] for m in matters] == [f"MAT-{n}" for n in range(1001, 1009)]
    assert matters[0]["caption"] == "Harlow v. Brandt Logistics Co."


def test_filter_matters_by_status(client: TestClient) -> None:
    closed = client.get("/matters", params={"status": "closed"}).json()

    assert [m["id"] for m in closed] == ["MAT-1007"]


def test_open_a_matter(client: TestClient) -> None:
    response = client.post("/matters", json=matter_body())

    assert response.status_code == 201
    body = response.json()
    assert body["id"] == "MAT-1009"
    assert body["status"] == "open"
    assert body["opened_on"] == "2026-04-01"


def test_a_matter_opens_today_by_default(client: TestClient) -> None:
    body = matter_body()
    del body["opened_on"]

    assert client.post("/matters", json=body).json()["opened_on"] == "2026-04-07"


def test_a_duplicate_docket_number_is_409(client: TestClient) -> None:
    response = client.post("/matters", json=matter_body(docket_number="WM-CV-2026-00412"))

    assert response.status_code == 409
    assert response.json()["code"] == "docket_number_exists"


def test_an_unknown_court_is_422(client: TestClient) -> None:
    response = client.post("/matters", json=matter_body(court_id="XX-DIST"))

    assert response.status_code == 422
    assert response.json()["code"] == "court_not_found"


def test_get_a_matter(client: TestClient) -> None:
    matter = client.get("/matters/MAT-1002").json()

    assert matter["docket_number"] == "WM-CV-2026-00587"
    assert matter["court_id"] == "WM-DIST"


def test_an_unknown_matter_is_a_404_problem(client: TestClient) -> None:
    response = client.get("/matters/MAT-9999")

    assert response.status_code == 404
    assert response.headers["content-type"] == "application/problem+json"
    assert response.json()["code"] == "matter_not_found"


def test_close_a_matter_once(client: TestClient) -> None:
    first = client.post("/matters/MAT-1001/close")
    second = client.post("/matters/MAT-1001/close")

    assert first.json()["status"] == "closed"
    assert second.status_code == 409
    assert second.json()["code"] == "matter_already_closed"
