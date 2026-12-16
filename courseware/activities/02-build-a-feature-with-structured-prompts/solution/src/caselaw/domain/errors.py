"""Errors the service layer raises. The API layer maps each one to a problem+json response
(see docs/adr/0002-problem-details-for-errors.md)."""


class CaselawError(Exception):
    """Base class for errors the API turns into problem details."""

    status: int = 400
    code: str = "bad_request"
    title: str = "Bad request"

    def __init__(self, detail: str) -> None:
        super().__init__(detail)
        self.detail = detail


class CourtNotFound(CaselawError):
    status = 404
    code = "court_not_found"
    title = "Court not found"


class CaseNotFound(CaselawError):
    status = 404
    code = "case_not_found"
    title = "Case not found"


class InvalidCitation(CaselawError):
    """Text that isn't a citation to a known reporter."""

    status = 422
    code = "invalid_citation"
    title = "Invalid citation"


class PinpointRequired(CaselawError):
    """A short-form citation asked for without the page it points to."""

    status = 422
    code = "pinpoint_required"
    title = "Pinpoint required"


class PinpointBeforeFirstPage(CaselawError):
    """A pinpoint page that comes before the first page of the case."""

    status = 422
    code = "pinpoint_before_first_page"
    title = "Pinpoint before the first page"


class InvalidSearch(CaselawError):
    """A search whose paging or date range can't be honored."""

    status = 422
    code = "invalid_search"
    title = "Invalid search"


class RuleRejected(CaselawError):
    """A well-formed request that broke a business rule. The rule supplies the status and code."""

    def __init__(self, *, status: int, code: str, title: str, detail: str) -> None:
        super().__init__(detail)
        self.status = status
        self.code = code
        self.title = title
