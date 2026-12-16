from datetime import timedelta

from fastapi.testclient import TestClient

from tests.support import FrozenClock, entry_body


def overdue(client: TestClient) -> list[dict]:
    response = client.get("/deadlines/overdue")
    assert response.status_code == 200
    return response.json()


def test_overdue_deadlines_are_listed_most_overdue_first(client: TestClient) -> None:
    # Today is 2026-04-07; MAT-1001's reply is due today, so it isn't overdue.
    deadlines = overdue(client)

    assert [(d["matter_id"], d["due_on"], d["days_remaining"]) for d in deadlines] == [
        ("MAT-1005", "2026-02-06", -60),
        ("MAT-1001", "2026-03-05", -33),
        ("MAT-1002", "2026-03-30", -8),
        ("MAT-1001", "2026-04-01", -6),
    ]
    assert deadlines[0]["docket_number"] == "CD-CV-2026-00298"
    assert deadlines[0]["caption"] == "Ostrander v. Kellmar Industrial Supply"


def test_closed_matters_are_excluded(client: TestClient) -> None:
    client.post("/matters/MAT-1005/close")

    assert "MAT-1005" not in [d["matter_id"] for d in overdue(client)]


def test_a_deadline_due_today_becomes_overdue_tomorrow(
    client: TestClient, clock: FrozenClock
) -> None:
    assert "2026-04-07" not in [d["due_on"] for d in overdue(client)]

    clock.advance(timedelta(days=1))

    assert "2026-04-07" in [d["due_on"] for d in overdue(client)]


def test_a_new_deadline_in_the_future_is_not_overdue(client: TestClient) -> None:
    client.post("/matters/MAT-1001/entries", json=entry_body())

    assert "2026-04-21" not in [d["due_on"] for d in overdue(client)]
