"""Problem details (RFC 9457) for every error response (docs/adr/0001).

Status codes: 404 unknown matter, 409 the matter's state or an existing record doesn't allow the
change, 422 a request that fails validation or breaks a business rule (an entry filed before its
matter opened, for example).
"""

from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from dockets.domain.errors import DocketsError

PROBLEM_TYPE_BASE = "https://problems.dockets.example/"
PROBLEM_MEDIA_TYPE = "application/problem+json"


def problem_response(
    *, status: int, code: str, title: str, detail: str, **extensions: Any
) -> JSONResponse:
    body = {
        "type": PROBLEM_TYPE_BASE + code.replace("_", "-"),
        "title": title,
        "status": status,
        "detail": detail,
        "code": code,
        **extensions,
    }
    return JSONResponse(body, status_code=status, media_type=PROBLEM_MEDIA_TYPE)


async def _dockets_error(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, DocketsError)
    return problem_response(status=exc.status, code=exc.code, title=exc.title, detail=exc.detail)


async def _validation_error(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, RequestValidationError)
    errors = [{"location": list(e["loc"]), "message": e["msg"]} for e in exc.errors()]
    return problem_response(
        status=422,
        code="validation_error",
        title="Invalid request",
        detail="The request body or headers failed validation.",
        errors=errors,
    )


async def _http_error(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, StarletteHTTPException)
    code = "not_found" if exc.status_code == 404 else "http_error"
    return problem_response(
        status=exc.status_code, code=code, title=str(exc.detail), detail=str(exc.detail)
    )


def install_error_handlers(app: FastAPI) -> None:
    app.add_exception_handler(DocketsError, _dockets_error)
    app.add_exception_handler(RequestValidationError, _validation_error)
    app.add_exception_handler(StarletteHTTPException, _http_error)
