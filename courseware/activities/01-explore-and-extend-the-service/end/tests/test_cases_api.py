from fastapi.testclient import TestClient

from tests.support import case_ids


def test_search_without_filters_returns_every_case_newest_first(client: TestClient) -> None:
    page = client.get("/cases", params={"limit": 100}).json()

    assert page["total"] == 22
    assert case_ids(page)[:3] == ["CASE-1016", "CASE-1006", "CASE-1022"]


def test_search_terms_match_the_title(client: TestClient) -> None:
    page = client.get("/cases", params={"terms": "brandt"}).json()

    assert case_ids(page) == ["CASE-1022", "CASE-1011"]


def test_search_terms_match_the_summary_without_regard_to_case(client: TestClient) -> None:
    page = client.get("/cases", params={"terms": "SUBPOENA"}).json()

    assert case_ids(page) == ["CASE-1004"]


def test_every_search_term_must_appear(client: TestClient) -> None:
    page = client.get("/cases", params={"terms": "rent partial"}).json()

    assert case_ids(page) == ["CASE-1002"]


def test_search_by_court(client: TestClient) -> None:
    page = client.get("/cases", params={"court_id": "CD-SUP"}).json()

    assert case_ids(page) == ["CASE-1010", "CASE-1009", "CASE-1008", "CASE-1007"]


def test_search_by_jurisdiction(client: TestClient) -> None:
    page = client.get("/cases", params={"jurisdiction": "Calder", "limit": 100}).json()

    assert page["total"] == 7
    assert all(case_id.startswith("CASE-10") for case_id in case_ids(page))
    assert "CASE-1001" not in case_ids(page)


def test_search_by_topic_matches_whole_topics(client: TestClient) -> None:
    page = client.get("/cases", params={"topic": "data-privacy"}).json()

    assert case_ids(page) == ["CASE-1015", "CASE-1009", "CASE-1004", "CASE-1018"]


def test_decided_from_includes_the_start_date(client: TestClient) -> None:
    page = client.get("/cases", params={"decided_from": "2025-10-27"}).json()

    assert case_ids(page) == ["CASE-1016", "CASE-1006", "CASE-1022"]


def test_decided_to_well_after_a_case_includes_it(client: TestClient) -> None:
    page = client.get(
        "/cases", params={"decided_from": "2024-01-01", "decided_to": "2024-12-31"}
    ).json()

    assert case_ids(page) == ["CASE-1014", "CASE-1020", "CASE-1009"]


def test_pagination_reports_the_total_and_returns_the_requested_page(client: TestClient) -> None:
    page = client.get("/cases", params={"limit": 5, "offset": 5}).json()

    assert (page["limit"], page["offset"], page["total"]) == (5, 5, 22)
    assert len(page["items"]) == 5


def test_cases_decided_on_the_same_day_are_ordered_by_id(client: TestClient) -> None:
    page = client.get("/cases", params={"topic": "negligence", "limit": 3}).json()

    assert case_ids(page) == ["CASE-1022", "CASE-1010", "CASE-1005"]


def test_a_limit_of_zero_is_rejected(client: TestClient) -> None:
    response = client.get("/cases", params={"limit": 0})

    assert response.status_code == 422
    assert response.json()["code"] == "validation_error"


def test_a_limit_over_the_configured_maximum_is_rejected(client: TestClient) -> None:
    response = client.get("/cases", params={"limit": 101})

    assert response.status_code == 422
    assert response.json()["code"] == "invalid_search"


def test_case_detail_lists_topics_as_a_list(client: TestClient) -> None:
    case = client.get("/cases/CASE-1011").json()

    assert case["title"] == "Harlow v. Brandt Logistics Co."
    assert case["citation"] == "41 Wm. App. 3d 212"
    assert case["topics"] == ["negligence", "employment"]


def test_an_unknown_case_is_a_problem_404(client: TestClient) -> None:
    response = client.get("/cases/CASE-0000")

    assert response.status_code == 404
    assert response.json()["code"] == "case_not_found"


def test_citing_references_list_the_newest_citing_case_first(client: TestClient) -> None:
    references = client.get("/cases/CASE-1001/citing-references").json()

    assert [r["citing_case_id"] for r in references] == ["CASE-1006", "CASE-1021", "CASE-1014"]
    assert references[0]["treatment"] == "cited"
    assert references[0]["court_id"] == "WM-SUP"
    assert references[0]["pinpoint_page"] == 420


def test_citing_references_of_an_unknown_case_is_a_404(client: TestClient) -> None:
    assert client.get("/cases/CASE-0000/citing-references").status_code == 404
