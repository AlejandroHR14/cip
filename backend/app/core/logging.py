import json
import logging
import re
from collections.abc import Mapping, Sequence
from datetime import UTC, datetime
from typing import Any

from app.core.context import get_request_id

_REDACTED = "[REDACTED]"
_SENSITIVE_KEYS = {
    "api_key",
    "authorization",
    "cookie",
    "database_url",
    "password",
    "redis_url",
    "secret",
    "set_cookie",
    "token",
}
_STANDARD_LOG_RECORD_FIELDS = frozenset(logging.makeLogRecord({}).__dict__)
_CREDENTIAL_URL = re.compile(
    r"(?P<scheme>(?:postgresql(?:\+\w+)?|redis)://)(?P<credentials>[^@\s]+)@",
    re.IGNORECASE,
)
_BEARER_TOKEN = re.compile(r"(?i)\b(Bearer)\s+[A-Za-z0-9._~+/=-]+")
_KEY_VALUE_SECRET = re.compile(
    r"(?i)\b(password|token|secret|api[_-]?key|authorization)\b"
    r"(\s*[:=]\s*)([^\s,;]+)"
)


def _normalize_key(key: object) -> str:
    return str(key).strip().lower().replace("-", "_")


def _redact_string(value: str) -> str:
    value = _CREDENTIAL_URL.sub(r"\g<scheme>[REDACTED]@", value)
    value = _BEARER_TOKEN.sub(r"\1 [REDACTED]", value)
    return _KEY_VALUE_SECRET.sub(r"\1\2[REDACTED]", value)


def redact_sensitive(value: Any, *, key: object | None = None) -> Any:
    if key is not None and _normalize_key(key) in _SENSITIVE_KEYS:
        return _REDACTED
    if isinstance(value, str):
        return _redact_string(value)
    if isinstance(value, Mapping):
        return {
            str(item_key): redact_sensitive(item_value, key=item_key)
            for item_key, item_value in value.items()
        }
    if isinstance(value, Sequence) and not isinstance(value, (str, bytes, bytearray)):
        return [redact_sensitive(item) for item in value]
    if value is None or isinstance(value, (bool, int, float)):
        return value
    return _redact_string(str(value))


class JsonFormatter(logging.Formatter):
    def __init__(self, *, environment: str, service: str = "cip-backend") -> None:
        super().__init__()
        self.environment = environment
        self.service = service

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "timestamp": datetime.now(UTC).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": redact_sensitive(record.getMessage()),
            "service": self.service,
            "environment": self.environment,
        }

        request_id = getattr(record, "request_id", None) or get_request_id()
        if request_id:
            payload["request_id"] = request_id

        for key, value in record.__dict__.items():
            if key not in _STANDARD_LOG_RECORD_FIELDS and key != "request_id":
                payload[key] = redact_sensitive(value, key=key)

        if record.exc_info:
            payload["exception"] = redact_sensitive(self.formatException(record.exc_info))

        return json.dumps(payload, ensure_ascii=False, separators=(",", ":"), default=str)


def configure_logging(*, level: str, environment: str) -> None:
    normalized_level = level.upper()
    if normalized_level not in logging.getLevelNamesMapping():
        raise ValueError(f"Unsupported log level: {level}")

    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter(environment=environment))

    root_logger = logging.getLogger()
    root_logger.handlers.clear()
    root_logger.addHandler(handler)
    root_logger.setLevel(normalized_level)

    for logger_name in ("uvicorn", "uvicorn.error"):
        logger = logging.getLogger(logger_name)
        logger.handlers.clear()
        logger.propagate = True

    logging.getLogger("uvicorn.access").disabled = True
