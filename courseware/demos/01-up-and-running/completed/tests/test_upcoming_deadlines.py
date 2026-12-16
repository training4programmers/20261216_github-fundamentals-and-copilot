import pytest
from fastapi.testclient import TestClient

from tests.support import entry_body


def upcoming(client: TestClient, within_days: int) -> list[dict]:
    response = client.get("/deadlines/upcoming", params={"within_days": within_days})
    assert response.status_code == 200
    return response.json()


def test_the_window_includes_today_and_its_last_day(client: TestClient) -> None:
    # Today is 2026-04-07: MAT-1001's reply is due today, MAT-1002's opposition on the 17th.
    deadlines = upcoming(client, 10)

    assert [(d["matter_id"], d["due_on"], d["days_remaining"]) for d in deadlines] == [
        ("MAT-1001", "2026-04-07", 0),
        ("MAT-1002", "2026-04-17", 10),
    ]
    assert deadlines[0]["docket_number"] == "WM-CV-2026-00412"
    assert deadlines[0]["caption"] == "Harlow v. Brandt Logistics Co."


def test_a_deadline_past_the_window_is_left_out(client: TestClient) -> None:
    assert [d["due_on"] for d in upcoming(client, 9)] == ["2026-04-07"]


def test_closed_matters_are_excluded(client: TestClient) -> None:
    client.post("/matters/MAT-1001/entries", json=entry_body())
    assert "2026-04-21" in [d["due_on"] for d in upcoming(client, 14)]

    client.post("/matters/MAT-1001/close")

    assert [d["matter_id"] for d in upcoming(client, 14)] == ["MAT-1002"]


@pytest.mark.parametrize("within_days", [0, 91])
def test_within_days_must_be_1_to_90(client: TestClient, within_days: int) -> None:
    response = client.get("/deadlines/upcoming", params={"within_days": within_days})

    assert response.status_code == 422
    assert response.json()["code"] == "validation_error"
