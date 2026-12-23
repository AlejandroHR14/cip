from typing import Annotated

from app.core.exceptions import ConflictError
from fastapi import FastAPI, Query
from httpx import AsyncClient, Response


def _assert_error_contract(response: Response, *, status_code: int, code: str) -> None:
    assert response.status_code == status_code
    body = response.json()
    assert body["error"]["code"] == code
    assert body["error"]["request_id"] == response.headers["X-Request-ID"]
    assert "traceback" not in str(body).lower()


async def test_unknown_route_returns_safe_not_found(client: AsyncClient) -> None:
    response = await client.get("/api/v1/does-not-exist")

    _assert_error_contract(response, status_code=404, code="NOT_FOUND")


async def test_application_conflict_uses_uniform_contract(
    application: FastAPI, client: AsyncClient
) -> None:
    @application.get("/__test__/conflict")
    async def conflict() -> None:
        raise ConflictError()

    response = await client.get("/__test__/conflict")

    _assert_error_contract(response, status_code=409, code="CONFLICT")


async def test_request_validation_omits_input_value(
    application: FastAPI, client: AsyncClient
) -> None:
    @application.get("/__test__/validation")
    async def validation(limit: Annotated[int, Query(gt=0)]) -> dict[str, int]:
        return {"limit": limit}

    response = await client.get("/__test__/validation", params={"limit": "super-secret-invalid"})

    _assert_error_contract(response, status_code=422, code="VALIDATION_ERROR")
    assert "super-secret-invalid" not in response.text


async def test_unexpected_error_is_hidden(application: FastAPI, client: AsyncClient) -> None:
    @application.get("/__test__/unexpected")
    async def unexpected() -> None:
        raise RuntimeError("database password=do-not-expose")

    response = await client.get("/__test__/unexpected")

    _assert_error_contract(response, status_code=500, code="INTERNAL_ERROR")
    assert "do-not-expose" not in response.text
    assert response.json()["error"]["message"] == "An internal error occurred"
