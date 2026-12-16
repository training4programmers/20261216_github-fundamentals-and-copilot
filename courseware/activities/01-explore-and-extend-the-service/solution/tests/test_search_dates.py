from fastapi.testclient import TestClient

from tests.support import case_ids


def test_decided_to_includes_a_case_decided_on_that_date(client: TestClient) -> None:
    page = client.get(
        "/cases",
        params={"terms": "broker", "decided_from": "2024-01-01", "decided_to": "2024-03-31"},
    ).json()

    assert case_ids(page) == ["CASE-1009"]


def test_decided_to_excludes_a_case_decided_the_next_day(client: TestClient) -> None:
    page = client.get(
        "/cases",
        params={"terms": "broker", "decided_from": "2024-01-01", "decided_to": "2024-03-30"},
    ).json()

    assert page["total"] == 0


def test_a_range_of_one_day_returns_the_cases_decided_that_day(client: TestClient) -> None:
    page = client.get(
        "/cases", params={"decided_from": "2026-03-31", "decided_to": "2026-03-31"}
    ).json()

    assert case_ids(page) == ["CASE-1016"]
