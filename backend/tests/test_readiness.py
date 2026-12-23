from dataclasses import dataclass

from app.core.resources import ReadinessChecks
from fastapi import FastAPI
from httpx import AsyncClient


@dataclass
class FakeResources:
    checks: ReadinessChecks

    async def readiness(self) -> ReadinessChecks:
        return self.checks


async def test_readiness_returns_ok_when_dependencies_are_available(
    application: FastAPI, client: AsyncClient
) -> None:
    application.state.resources = FakeResources(ReadinessChecks(database="ok", cache="ok"))

    response = await client.get("/api/v1/ready")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ready",
        "checks": {"database": "ok", "cache": "ok"},
    }


async def test_readiness_returns_503_without_resources(client: AsyncClient) -> None:
    response = await client.get("/api/v1/ready")

    assert response.status_code == 503
    assert response.json() == {
        "status": "not_ready",
        "checks": {"database": "unavailable", "cache": "unavailable"},
    }


async def test_readiness_returns_503_when_a_dependency_is_unavailable(
    application: FastAPI, client: AsyncClient
) -> None:
    application.state.resources = FakeResources(ReadinessChecks(database="ok", cache="unavailable"))

    response = await client.get("/api/v1/ready")

    assert response.status_code == 503
    assert response.json()["status"] == "not_ready"
    assert response.json()["checks"]["cache"] == "unavailable"
    assert (await client.get("/api/v1/health")).status_code == 200
