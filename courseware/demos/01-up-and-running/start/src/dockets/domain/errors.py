"""Errors the service layer raises. The API maps each to a problem+json response
(see docs/adr/0001-problem-details-for-errors.md)."""


class DocketsError(Exception):
    status: int = 400
    code: str = "bad_request"
    title: str = "Bad request"

    def __init__(self, detail: str) -> None:
        super().__init__(detail)
        self.detail = detail


class MatterNotFound(DocketsError):
    status = 404
    code = "matter_not_found"
    title = "Matter not found"


class MatterConflict(DocketsError):
    """The matter's current state, or an existing record, doesn't allow the change."""

    status = 409

    def __init__(self, code: str, title: str, detail: str) -> None:
        super().__init__(detail)
        self.code = code
        self.title = title


class RuleViolation(DocketsError):
    """The request is well formed but breaks a business rule, such as a date that can't be right."""

    status = 422

    def __init__(self, code: str, title: str, detail: str) -> None:
        super().__init__(detail)
        self.code = code
        self.title = title
