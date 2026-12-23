import logging
from typing import cast
from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.api.schemas.errors import ErrorBody, ErrorResponse
from app.core.context import get_request_id
from app.core.exceptions import ApplicationError, ErrorCode
from app.core.logging import redact_sensitive

logger = logging.getLogger("cip.errors")

_APPLICATION_STATUS = {
    ErrorCode.VALIDATION_ERROR: 422,
    ErrorCode.NOT_FOUND: 404,
    ErrorCode.CONFLICT: 409,
    ErrorCode.DEPENDENCY_UNAVAILABLE: 503,
    ErrorCode.INTERNAL_ERROR: 500,
}


def _request_id(request: Request) -> str:
    return (
        cast(str | None, getattr(request.state, "request_id", None))
        or get_request_id()
        or str(uuid4())
    )


def _error_response(
    *,
    request: Request,
    status_code: int,
    code: ErrorCode,
    message: str,
    details: dict[str, object] | list[dict[str, object]] | None = None,
) -> JSONResponse:
    request_id = _request_id(request)
    body = ErrorResponse(
        error=ErrorBody(
            code=code.value,
            message=message,
            request_id=request_id,
            details=details,
        )
    )
    return JSONResponse(
        status_code=status_code,
        content=body.model_dump(mode="json"),
        headers={"X-Request-ID": request_id},
    )


async def application_error_handler(request: Request, exc: Exception) -> JSONResponse:
    error = cast(ApplicationError, exc)
    raw_details = redact_sensitive(error.details)
    details = cast(dict[str, object] | list[dict[str, object]] | None, raw_details)
    return _error_response(
        request=request,
        status_code=_APPLICATION_STATUS[error.code],
        code=error.code,
        message=error.message,
        details=details,
    )


async def validation_error_handler(request: Request, exc: Exception) -> JSONResponse:
    validation_error = cast(RequestValidationError, exc)
    details: list[dict[str, object]] = [
        {
            "location": [str(part) for part in error["loc"]],
            "type": str(error["type"]),
            "message": "Invalid value",
        }
        for error in validation_error.errors()
    ]
    return _error_response(
        request=request,
        status_code=422,
        code=ErrorCode.VALIDATION_ERROR,
        message="Request validation failed",
        details=details,
    )


async def http_error_handler(request: Request, exc: Exception) -> JSONResponse:
    http_error = cast(StarletteHTTPException, exc)
    if http_error.status_code == 404:
        code = ErrorCode.NOT_FOUND
        message = "Resource not found"
    else:
        code = ErrorCode.HTTP_ERROR
        message = str(http_error.detail) if http_error.status_code < 500 else "Request failed"
    return _error_response(
        request=request,
        status_code=http_error.status_code,
        code=code,
        message=message,
    )


async def unexpected_error_handler(request: Request, exc: Exception) -> JSONResponse:
    request_id = _request_id(request)
    logger.exception(
        "request.unhandled_exception",
        exc_info=exc,
        extra={"request_id": request_id, "error_type": type(exc).__name__},
    )
    return _error_response(
        request=request,
        status_code=500,
        code=ErrorCode.INTERNAL_ERROR,
        message="An internal error occurred",
    )


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(ApplicationError, application_error_handler)
    app.add_exception_handler(RequestValidationError, validation_error_handler)
    app.add_exception_handler(StarletteHTTPException, http_error_handler)
    app.add_exception_handler(Exception, unexpected_error_handler)
