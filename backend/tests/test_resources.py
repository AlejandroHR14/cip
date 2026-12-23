from dataclasses import dataclass
from typing import cast

import pytest
from app.core.config import Settings
from app.core.database import DatabaseResource
from app.core.redis import RedisResource
from app.core.resources import (
    ApplicationResources,
    InfrastructureConfigurationError,
    create_application_resources,
)


@dataclass
class FakeDependency:
    available: bool = True
    closed: bool = False

    async def check(self, *, timeout_seconds: float) -> None:
        assert timeout_seconds > 0
        if not self.available:
            raise ConnectionError("dependency unavailable")

    async def close(self) -> None:
        self.closed = True


def _resources(
    database: FakeDependency,
    cache: FakeDependency,
) -> ApplicationResources:
    return ApplicationResources(
        database=cast(DatabaseResource, database),
        cache=cast(RedisResource, cache),
        readiness_timeout_seconds=0.1,
    )


def test_resource_configuration_requires_database_url() -> None:
    settings = Settings(database_url=None, redis_url="redis://localhost:6379/0")

    with pytest.raises(InfrastructureConfigurationError, match="DATABASE_URL"):
        create_application_resources(settings)


def test_resource_configuration_requires_redis_url() -> None:
    settings = Settings(
        database_url="postgresql+asyncpg://user:pass@localhost/db",
        redis_url=None,
    )

    with pytest.raises(InfrastructureConfigurationError, match="REDIS_URL"):
        create_application_resources(settings)


@pytest.mark.asyncio
async def test_readiness_reports_each_dependency() -> None:
    resources = _resources(
        database=FakeDependency(available=True),
        cache=FakeDependency(available=False),
    )

    checks = await resources.readiness()

    assert checks.database == "ok"
    assert checks.cache == "unavailable"
    assert checks.ready is False


@pytest.mark.asyncio
async def test_resources_close_both_clients() -> None:
    database = FakeDependency()
    cache = FakeDependency()
    resources = _resources(database=database, cache=cache)

    await resources.close()

    assert database.closed is True
    assert cache.closed is True


@pytest.mark.asyncio
async def test_readiness_handles_unavailable_real_clients() -> None:
    settings = Settings(
        database_url="postgresql+asyncpg://user:pass@127.0.0.1:1/db",
        redis_url="redis://127.0.0.1:1/0",
        database_connect_timeout_seconds=0.1,
        redis_connect_timeout_seconds=0.1,
        redis_socket_timeout_seconds=0.1,
        readiness_timeout_seconds=0.2,
    )
    resources = create_application_resources(settings)
    try:
        checks = await resources.readiness()
    finally:
        await resources.close()

    assert checks.database == "unavailable"
    assert checks.cache == "unavailable"
