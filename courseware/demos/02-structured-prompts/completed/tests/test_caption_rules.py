import pytest

from dockets.services.caption_rules import format_caption


@pytest.mark.parametrize(
    ("court_name", "caption", "docket_number", "status", "lines"),
    [
        (
            "Westmark District Court",
            "Harlow v. Brandt Logistics Co.",
            "WM-CV-2026-00412",
            "open",
            [
                "IN THE WESTMARK DISTRICT COURT",
                "HARLOW v. BRANDT LOGISTICS CO.",
                "Case No. WM-CV-2026-00412",
            ],
        ),
        (
            "Westmark Court of Appeal",
            "Brandt Logistics Co. v. Harlow",
            "WM-AP-2026-00071",
            "open",
            [
                "IN THE WESTMARK COURT OF APPEAL",
                "BRANDT LOGISTICS CO. v. HARLOW",
                "No. WM-AP-2026-00071",
            ],
        ),
        (
            "Calder District Court",
            "Ferris v. Lindqvist Marine Services",
            "CD-CV-2025-01102",
            "closed",
            [
                "IN THE CALDER DISTRICT COURT",
                "FERRIS v. LINDQVIST MARINE SERVICES",
                "Case No. CD-CV-2025-01102",
                "(CLOSED)",
            ],
        ),
    ],
)
def test_the_examples_format_as_written(
    court_name: str, caption: str, docket_number: str, status: str, lines: list[str]
) -> None:
    assert (
        format_caption(
            court_name=court_name, caption=caption, docket_number=docket_number, status=status
        )
        == lines
    )


def test_a_caption_without_v_is_only_capitalized() -> None:
    lines = format_caption(
        court_name="Westmark District Court",
        caption="In re Marchetti Trust",
        docket_number="WM-CV-2026-01301",
        status="open",
    )

    assert lines[1] == "IN RE MARCHETTI TRUST"
