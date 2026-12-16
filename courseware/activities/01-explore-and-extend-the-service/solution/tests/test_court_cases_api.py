from fastapi.testclient import TestClient

from tests.support import case_ids


def test_a_court_lists_its_cases_newest_first(client: TestClient) -> None:
    page = client.get("/courts/CD-SUP/cases").json()

    assert case_ids(page) == ["CASE-1010", "CASE-1009", "CASE-1008", "CASE-1007"]
    assert page["total"] == 4
    assert page["limit"] == 20
    assert page["offset"] == 0


def test_a_court_lists_only_its_own_cases(client: TestClient) -> None:
    page = client.get("/courts/WM-DIST/cases").json()

    assert {item["court_id"] for item in page["items"]} == {"WM-DIST"}
    assert page["total"] == 3


def test_a_court_with_a_page_size_reports_the_total_across_pages(client: TestClient) -> None:
    page = client.get("/courts/WM-APP/cases", params={"limit": 2, "offset": 1}).json()

    assert case_ids(page) == ["CASE-1015", "CASE-1014"]
    assert page["total"] == 6
    assert page["limit"] == 2
    assert page["offset"] == 1


def test_an_offset_past_the_last_case_returns_no_items(client: TestClient) -> None:
    page = client.get("/courts/CD-APP/cases", params={"offset": 10}).json()

    assert page["items"] == []
    assert page["total"] == 3


def test_an_unknown_court_is_a_problem_404(client: TestClient) -> None:
    response = client.get("/courts/XX-NONE/cases")

    assert response.status_code == 404
    assert response.headers["content-type"].startswith("application/problem+json")
    assert response.json()["code"] == "court_not_found"


def test_a_limit_of_zero_is_rejected(client: TestClient) -> None:
    response = client.get("/courts/WM-APP/cases", params={"limit": 0})

    assert response.status_code == 422
