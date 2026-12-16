from fastapi.testclient import TestClient


def test_list_courts(client: TestClient) -> None:
    courts = client.get("/courts").json()

    assert [c["id"] for c in courts] == ["CD-DIST", "WM-APP", "WM-DIST"]
    assert courts[2] == {
        "id": "WM-DIST",
        "name": "Westmark District Court",
        "jurisdiction": "Westmark",
    }


def test_health(client: TestClient) -> None:
    assert client.get("/health").json() == {"status": "ok"}
