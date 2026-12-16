"""The citation endpoint and the full and short formatters behind it.

The formatters are imported inside each test, so a missing formatter fails that test alone.
"""

import pytest
from fastapi.testclient import TestClient

FULL_CASES = [
    ("Dunmore Holdings v. Tavish Property Group", "191 Wm. 77", "Wm.", 2020, None,
     "Dunmore Holdings v. Tavish Property Group, 191 Wm. 77 (2020)"),
    ("Dunmore Holdings v. Tavish Property Group", "191 Wm. 77", "Wm.", 2020, 80,
     "Dunmore Holdings v. Tavish Property Group, 191 Wm. 77, 80 (2020)"),
    ("Harlow v. Brandt Logistics Co.", "41 Wm. App. 3d 212", "Wm. Ct. App.", 2023, 215,
     "Harlow v. Brandt Logistics Co., 41 Wm. App. 3d 212, 215 (Wm. Ct. App. 2023)"),
    ("Brennock v. Salt Marsh Cooperative", "97 Cald. 15", "Cald.", 2025, 18,
     "Brennock v. Salt Marsh Cooperative, 97 Cald. 15, 18 (2025)"),
    ("Ashgrove v. Penrose Hauling Ltd.", "17 Cald. App. 2d 340", "Cald. Ct. App.", 2020, None,
     "Ashgrove v. Penrose Hauling Ltd., 17 Cald. App. 2d 340 (Cald. Ct. App. 2020)"),
]  # fmt: skip

SHORT_CASES = [
    ("Okafor v. Westmark Department of Labor", "195 Wm. 301", 305, "Okafor, 195 Wm. at 305"),
    ("Fenwick Orchards v. Lathom County", "52 Wm. App. 3d 8", 11,
     "Fenwick Orchards, 52 Wm. App. 3d at 11"),
]  # fmt: skip


@pytest.mark.parametrize(("title", "citation", "court", "year", "pin", "expected"), FULL_CASES)
def test_full_citation_formatter(title, citation, court, year, pin, expected) -> None:
    from caselaw.domain.citations import format_full_citation, parse_citation

    assert format_full_citation(title, parse_citation(citation), court, year, pin) == expected


@pytest.mark.parametrize(("title", "citation", "pin", "expected"), SHORT_CASES)
def test_short_citation_formatter(title, citation, pin, expected) -> None:
    from caselaw.domain.citations import format_short_citation, parse_citation

    assert format_short_citation(title, parse_citation(citation), pin) == expected


def get_citation(client: TestClient, case_id: str, **params: object):
    return client.get(f"/cases/{case_id}/citation", params=params)


def test_full_citation_is_the_default_style(client: TestClient) -> None:
    response = get_citation(client, "CASE-1002")

    assert response.status_code == 200
    assert response.json() == {
        "case_id": "CASE-1002",
        "style": "full",
        "citation": "Dunmore Holdings v. Tavish Property Group, 191 Wm. 77 (2020)",
    }


def test_full_citation_with_a_pin_for_an_appellate_case(client: TestClient) -> None:
    body = get_citation(client, "CASE-1011", style="full", pin=215).json()

    assert body["citation"] == (
        "Harlow v. Brandt Logistics Co., 41 Wm. App. 3d 212, 215 (Wm. Ct. App. 2023)"
    )


def test_calder_supreme_court_citation_holds_only_the_year(client: TestClient) -> None:
    body = get_citation(client, "CASE-1007", pin=236).json()

    assert body["citation"].endswith("84 Cald. 233, 236 (2019)")


def test_short_citation(client: TestClient) -> None:
    body = get_citation(client, "CASE-1003", style="short", pin=305).json()

    assert body == {
        "case_id": "CASE-1003",
        "style": "short",
        "citation": "Okafor, 195 Wm. at 305",
    }


def test_short_citation_without_a_pin_is_rejected(client: TestClient) -> None:
    response = get_citation(client, "CASE-1003", style="short")

    assert response.status_code == 422
    assert response.json()["code"] == "pinpoint_required"


@pytest.mark.parametrize("style", ["full", "short"])
def test_pin_before_the_first_page_is_rejected(client: TestClient, style: str) -> None:
    response = get_citation(client, "CASE-1003", style=style, pin=300)

    assert response.status_code == 422
    assert response.json()["code"] == "pinpoint_before_first_page"


def test_pin_on_the_first_page_is_accepted(client: TestClient) -> None:
    assert get_citation(client, "CASE-1003", style="short", pin=301).status_code == 200


def test_unknown_style_is_rejected(client: TestClient) -> None:
    response = get_citation(client, "CASE-1003", style="long")

    assert response.status_code == 422
    assert response.json()["code"] == "validation_error"


def test_unknown_case_is_not_found(client: TestClient) -> None:
    response = get_citation(client, "CASE-9999")

    assert response.status_code == 404
    assert response.json()["code"] == "case_not_found"
