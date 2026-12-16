"""Citations: the only place the service parses or formats them.

A citation names a case by where it is reported: volume, reporter, first page, for example
`41 Wm. App. 3d 212`. Cases are stored with the canonical string (see
docs/adr/0001-canonical-citations.md), so everything else compares and displays that form and calls
`parse_citation` only when it needs the parts.
"""

import re
from dataclasses import dataclass

from caselaw.domain.errors import InvalidCitation, PinpointBeforeFirstPage, PinpointRequired

# Canonical reporter abbreviations, each mapped to the id of the court whose decisions it reports.
REPORTERS: dict[str, str] = {
    "Wm.": "WM-SUP",
    "Wm. App.": "WM-APP",
    "Wm. App. 2d": "WM-APP",
    "Wm. App. 3d": "WM-APP",
    "Wm. Dist.": "WM-DIST",
    "Cald.": "CD-SUP",
    "Cald. App.": "CD-APP",
    "Cald. App. 2d": "CD-APP",
}

_SPACE_BEFORE_PERIOD = re.compile(r"\s+\.")
_PERIOD_WITHOUT_SPACE = re.compile(r"\.(?=\S)")
_WHITESPACE = re.compile(r"\s+")
_PARTS = re.compile(r"(?P<volume>-?\d+) (?P<reporter>.+) (?P<page>-?\d+)")


@dataclass(frozen=True)
class Citation:
    volume: int
    reporter: str
    page: int

    def __str__(self) -> str:
        return f"{self.volume} {self.reporter} {self.page}"


def _normalize_spacing(text: str) -> str:
    """Give every period exactly one space after it and none before, and collapse other runs of
    whitespace, so `41 Wm.App.3d 212` and `41  Wm . App.  3d 212` read the same as the canonical
    form."""
    text = _SPACE_BEFORE_PERIOD.sub(".", text)
    text = _PERIOD_WITHOUT_SPACE.sub(". ", text)
    return _WHITESPACE.sub(" ", text).strip()


def parse_citation(text: str) -> Citation:
    """Parse a citation, tolerating spacing differences around the periods.

    The reporter must be one of `REPORTERS`, spelled with the canonical capitalization. Because the
    reporter is matched whole, `Wm. App. 3d` is never mistaken for `Wm. App.` followed by `3d`.
    """
    parts = _PARTS.fullmatch(_normalize_spacing(text))
    if parts is None:
        raise InvalidCitation(
            f"{text!r} is not a citation of the form '<volume> <reporter> <page>'."
        )
    reporter = parts["reporter"]
    if reporter not in REPORTERS:
        raise InvalidCitation(f"{reporter!r} is not a known reporter.")
    volume, page = int(parts["volume"]), int(parts["page"])
    if volume < 1 or page < 1:
        raise InvalidCitation("The volume and page of a citation must be positive.")
    return Citation(volume=volume, reporter=reporter, page=page)


def format_citation(citation: Citation) -> str:
    """The canonical string for a citation."""
    return str(citation)


def _check_pin(citation: Citation, pin: int | None) -> None:
    if pin is not None and pin < citation.page:
        raise PinpointBeforeFirstPage(
            f"{citation} starts on page {citation.page}; page {pin} is before it."
        )


def format_full_citation(
    title: str,
    citation: Citation,
    court_abbreviation: str,
    year: int,
    pin: int | None = None,
) -> str:
    """The full form: `<title>, <citation>[, <pin>] (<court abbreviation> <year>)`.

    When the reporter already names the court (a supreme court's `Wm.` or `Cald.`), the court
    abbreviation would repeat it, so the parenthetical holds only the year.
    """
    _check_pin(citation, pin)
    parts = [title, str(citation)]
    if pin is not None:
        parts.append(str(pin))
    court = "" if citation.reporter == court_abbreviation else f"{court_abbreviation} "
    return f"{', '.join(parts)} ({court}{year})"


def format_short_citation(title: str, citation: Citation, pin: int | None) -> str:
    """The short form: `<first party>, <volume> <reporter> at <pin>`. The pin is required."""
    if pin is None:
        raise PinpointRequired("A short-form citation needs the pinpoint page (the pin parameter).")
    _check_pin(citation, pin)
    first_party = title.split(" v. ", 1)[0]
    return f"{first_party}, {citation.volume} {citation.reporter} at {pin}"
