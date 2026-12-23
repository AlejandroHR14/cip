from uuid import UUID

from httpx import AsyncClient


async def test_response_has_generated_request_id(client: AsyncClient) -> None:
    response = await client.get("/api/v1/health")

    UUID(response.headers["X-Request-ID"])


async def test_safe_incoming_request_id_is_preserved(client: AsyncClient) -> None:
    response = await client.get("/api/v1/health", headers={"X-Request-ID": "client-request-123"})

    assert response.headers["X-Request-ID"] == "client-request-123"


async def test_unsafe_incoming_request_id_is_replaced(client: AsyncClient) -> None:
    response = await client.get("/api/v1/health", headers={"X-Request-ID": "unsafe request value"})

    assert response.headers["X-Request-ID"] != "unsafe request value"
    UUID(response.headers["X-Request-ID"])
