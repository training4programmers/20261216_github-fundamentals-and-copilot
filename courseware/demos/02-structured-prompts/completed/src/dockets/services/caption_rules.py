"""The rules that turn a matter's fields into the lines of a court caption.

Pure functions: no database and no clock (docs/adr/0002-deadline-rules-in-configuration.md). The
lines are, in order: the court's name, the parties, the docket number, and a closed marker.
"""

APPEAL_MARKER = "Appeal"
CLOSED_MARKER = "(CLOSED)"


def court_line(court_name: str) -> str:
    """Step 1: `IN THE` followed by the court's name in capitals."""
    return f"IN THE {court_name.upper()}"


def parties_line(caption: str) -> str:
    """Step 2: the parties in capitals, with the `v.` between them left in lower case."""
    return caption.upper().replace(" V. ", " v. ")


def number_line(court_name: str, docket_number: str) -> str:
    """Step 3: `No.` for a court of appeal, `Case No.` for any other court."""
    label = "No." if APPEAL_MARKER in court_name else "Case No."
    return f"{label} {docket_number}"


def format_caption(*, court_name: str, caption: str, docket_number: str, status: str) -> list[str]:
    """The caption lines for a matter; a closed matter adds a final `(CLOSED)` line."""
    lines = [
        court_line(court_name),
        parties_line(caption),
        number_line(court_name, docket_number),
    ]
    if status == "closed":
        lines.append(CLOSED_MARKER)
    return lines
