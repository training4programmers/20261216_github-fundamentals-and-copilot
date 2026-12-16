from fastapi.testclient import TestClient

from tests.support import entry_body


def record(client: TestClient, matter_id: str = "MAT-1001", **overrides: object):
    return client.post(f"/matters/{matter_id}/entries", json=entry_body(**overrides))


def test_recording_a_motion_creates_an_opposition_deadline(client: TestClient) -> None:
    response = record(client)

    assert response.status_code == 201
    body = response.json()
    assert body["entry"]["entry_type"] == "motion"
    assert body["entry"]["recorded_at"] == "2026-04-07T11:15:00Z"
    assert body["deadline"]["kind"] == "opposition_due"
    assert body["deadline"]["due_on"] == "2026-04-21"
    assert body["deadline"]["entry_id"] == body["entry"]["id"]


def test_an_order_creates_no_deadline(client: TestClient) -> None:
    body = record(client, entry_type="order", served_on=None).json()

    assert body["deadline"] is None


def test_an_entry_without_a_service_date_creates_no_deadline_yet(client: TestClient) -> None:
    body = record(client, served_on=None).json()

    assert body["deadline"] is None


def test_a_closed_matter_takes_no_entries(client: TestClient) -> None:
    response = record(client, matter_id="MAT-1007")

    assert response.status_code == 409
    assert response.json()["code"] == "matter_closed"


def test_an_entry_filed_before_the_matter_opened_is_422(client: TestClient) -> None:
    response = record(client, matter_id="MAT-1003", filed_on="2026-10-30", served_on=None)

    assert response.status_code == 422
    assert response.json()["code"] == "filed_before_opened"


def test_an_entry_served_before_it_was_filed_is_422(client: TestClient) -> None:
    response = record(client, filed_on="2026-04-07", served_on="2026-04-06")

    assert response.status_code == 422
    assert response.json()["code"] == "served_before_filed"


def test_entries_are_listed_in_filing_order(client: TestClient) -> None:
    entries = client.get("/matters/MAT-1001/entries").json()

    assert [e["entry_type"] for e in entries] == [
        "complaint",
        "answer",
        "motion",
        "opposition",
        "order",
    ]


def test_a_matter_lists_its_deadlines_by_due_date(client: TestClient) -> None:
    deadlines = client.get("/matters/MAT-1001/deadlines").json()

    assert [(d["kind"], d["due_on"]) for d in deadlines] == [
        ("answer_due", "2026-03-05"),
        ("opposition_due", "2026-04-01"),
        ("reply_due", "2026-04-07"),
    ]
