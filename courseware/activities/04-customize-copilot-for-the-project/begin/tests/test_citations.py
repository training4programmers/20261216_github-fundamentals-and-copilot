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
