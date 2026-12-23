import json
import logging

from app.core.context import reset_request_id, set_request_id
from app.core.logging import JsonFormatter


def _record(message: str) -> logging.LogRecord:
    record = logging.LogRecord(
        name="cip.test",
        level=logging.INFO,
        pathname=__file__,
        lineno=1,
        msg=message,
        args=(),
        exc_info=None,
    )
    record.password = "plain-password"
    record.database_url = "postgresql+asyncpg://cip:plain-password@postgres:5432/cip"
    return record


def test_json_log_contains_request_context() -> None:
    formatter = JsonFormatter(environment="test")
    token = set_request_id("request-123")
    try:
        payload = json.loads(formatter.format(_record("request handled")))
    finally:
        reset_request_id(token)

    assert payload["request_id"] == "request-123"
    assert payload["message"] == "request handled"
    assert payload["environment"] == "test"
    assert payload["service"] == "cip-backend"


def test_json_log_redacts_sensitive_values() -> None:
    formatter = JsonFormatter(environment="test")

    rendered = formatter.format(
        _record("Authorization=Bearer very-secret-token password=plain-password")
    )

    assert "very-secret-token" not in rendered
    assert "plain-password" not in rendered
    assert rendered.count("[REDACTED]") >= 3
