from fastapi.testclient import TestClient


def test_list_courts_returns_the_seeded_courts(client: TestClient) -> None:
    courts = client.get("/courts").json()

    assert [c["id"] for c in courts] == ["CD-APP", "CD-SUP", "WM-APP", "WM-DIST", "WM-SUP"]


def test_a_court_has_its_level_and_citation_abbreviation(client: TestClient) -> None:
    court = client.get("/courts/WM-APP").json()

    assert court["jurisdiction"] == "Westmark"
    assert court["level"] == 2
    assert court["citation_abbreviation"] == "Wm. Ct. App."


def test_an_unknown_court_is_a_problem_404(client: TestClient) -> None:
    response = client.get("/courts/XX-NONE")

    assert response.status_code == 404
    assert response.headers["content-type"].startswith("application/problem+json")
    assert response.json()["code"] == "court_not_found"
