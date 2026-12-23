from enum import StrEnum
from typing import Any


class ErrorCode(StrEnum):
    VALIDATION_ERROR = "VALIDATION_ERROR"
    NOT_FOUND = "NOT_FOUND"
    CONFLICT = "CONFLICT"
    DEPENDENCY_UNAVAILABLE = "DEPENDENCY_UNAVAILABLE"
    HTTP_ERROR = "HTTP_ERROR"
    INTERNAL_ERROR = "INTERNAL_ERROR"


class ApplicationError(Exception):
    code = ErrorCode.INTERNAL_ERROR
    default_message = "An application error occurred"

    def __init__(
        self,
        message: str | None = None,
        *,
        details: dict[str, Any] | list[dict[str, Any]] | None = None,
    ) -> None:
        self.message = message or self.default_message
        self.details = details
        super().__init__(self.message)


class ResourceNotFoundError(ApplicationError):
    code = ErrorCode.NOT_FOUND
    default_message = "Resource not found"


class ConflictError(ApplicationError):
    code = ErrorCode.CONFLICT
    default_message = "The request conflicts with the current resource state"


class ApplicationValidationError(ApplicationError):
    code = ErrorCode.VALIDATION_ERROR
    default_message = "The request is invalid"


class DependencyUnavailableError(ApplicationError):
    code = ErrorCode.DEPENDENCY_UNAVAILABLE
    default_message = "A required dependency is unavailable"
