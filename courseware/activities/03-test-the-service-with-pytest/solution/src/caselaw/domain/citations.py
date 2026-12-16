"""Citations: the only place the service parses or formats them.

A citation names a case by where it is reported: volume, reporter, first page, for example
`41 Wm. App. 3d 212`. Cases are stored with the canonical string (see
docs/adr/0001-canonical-citations.md), so everything else compares and displays that form and calls
`parse_citation` only when it needs the parts.
"""

import re
from dataclasses import dataclass

from caselaw.domain.errors import InvalidCitation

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
    """The three parts of a citation: the volume, the reporter, and the first page.

    `reporter` is always the canonical abbreviation from `REPORTERS`, so two citations to the same
    page compare equal however their source text was spaced.
    """

    volume: int
    reporter: str
    page: int

    def __str__(self) -> str:
        """The canonical text: volume, reporter, and page separated by single spaces."""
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

    Args:
        text: A citation such as `41 Wm. App. 3d 212`, or the same with irregular spacing such as
            `41 Wm.App.3d 212`.

    Returns:
        The volume, canonical reporter, and first page.

    Raises:
        InvalidCitation: The text isn't `<volume> <reporter> <page>`, the reporter isn't in
            `REPORTERS`, or the volume or page isn't a positive number.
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
    """The canonical string for a citation, for example `41 Wm. App. 3d 212`.

    `parse_citation(format_citation(citation))` returns an equal citation.
    """
    return str(citation)
