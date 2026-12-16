import pytest

from caselaw.domain.citations import Citation, format_citation, parse_citation
from caselaw.domain.errors import InvalidCitation


def test_parse_a_canonical_citation() -> None:
    citation = parse_citation("41 Wm. App. 3d 212")

    assert citation == Citation(volume=41, reporter="Wm. App. 3d", page=212)
    assert format_citation(citation) == "41 Wm. App. 3d 212"


def test_parse_a_citation_with_missing_spaces() -> None:
    assert parse_citation("41 Wm.App.3d 212") == Citation(41, "Wm. App. 3d", 212)


def test_an_unknown_reporter_is_rejected() -> None:
    with pytest.raises(InvalidCitation):
        parse_citation("41 Zz. Rep. 212")


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("191 Wm. 77", Citation(191, "Wm.", 77)),
        ("17 Wm. App. 230", Citation(17, "Wm. App.", 230)),
        ("41 Wm. App. 3d 212", Citation(41, "Wm. App. 3d", 212)),
        ("8 Wm. App. 2d 9", Citation(8, "Wm. App. 2d", 9)),
        ("5 Wm. Dist. 140", Citation(5, "Wm. Dist.", 140)),
        ("33 Cald. 600", Citation(33, "Cald.", 600)),
        ("12 Cald. App. 45", Citation(12, "Cald. App.", 45)),
        ("12 Cald. App. 2d 45", Citation(12, "Cald. App. 2d", 45)),
        # Spacing variants around the periods and between words.
        ("41 Wm.App.3d 212", Citation(41, "Wm. App. 3d", 212)),
        ("41 Wm . App . 3d 212", Citation(41, "Wm. App. 3d", 212)),
        ("41  Wm.  App.  3d  212", Citation(41, "Wm. App. 3d", 212)),
        ("  191 Wm. 77  ", Citation(191, "Wm.", 77)),
        ("12 Cald.App.2d 45", Citation(12, "Cald. App. 2d", 45)),
    ],
)
def test_parse_valid_citations(text: str, expected: Citation) -> None:
    assert parse_citation(text) == expected


@pytest.mark.parametrize(
    "text",
    [
        "41 Zz. Rep. 212",
        "41 wm. app. 3d 212",
        "41 Wm. App. 4d 212",
        "0 Wm. 77",
        "-3 Wm. 77",
        "191 Wm. 0",
        "191 Wm. -4",
        "Wm. 77",
        "191 Wm.",
        "191 77",
        "191 Wm. 77 extra",
        "not a citation",
        "",
    ],
)
def test_parse_rejects_invalid_citations(text: str) -> None:
    with pytest.raises(InvalidCitation):
        parse_citation(text)


def test_the_error_for_a_nonpositive_number_names_the_rule() -> None:
    with pytest.raises(InvalidCitation, match="must be positive"):
        parse_citation("0 Wm. 77")


@pytest.mark.parametrize("text", ["191 Wm. 77", "41 Wm. App. 3d 212", "12 Cald. App. 2d 45"])
def test_formatting_a_parsed_citation_returns_the_canonical_text(text: str) -> None:
    assert format_citation(parse_citation(text)) == text


def test_a_citation_without_canonical_spacing_formats_canonically() -> None:
    assert format_citation(parse_citation("41 Wm.App.3d 212")) == "41 Wm. App. 3d 212"
