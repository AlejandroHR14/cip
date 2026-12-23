import os

import pytest
from app.core.config import Settings
from app.core.resources import create_application_resources
from sqlalchemy import text

pytestmark = [
    pytest.mark.integration,
    pytest.mark.skipif(
        os.getenv("CIP_RUN_INTEGRATION_TESTS") != "1",
        reason="Set CIP_RUN_INTEGRATION_TESTS=1 to run infrastructure tests",
    ),
]


def _integration_settings() -> Settings:
    return Settings(
        database_url=os.environ["DATABASE_URL"],
        redis_url=os.environ["REDIS_URL"],
        database_connect_timeout_seconds=3,
        redis_connect_timeout_seconds=3,
        redis_socket_timeout_seconds=3,
        readiness_timeout_seconds=2,
    )


@pytest.mark.asyncio
async def test_real_postgres_and_redis_connections() -> None:
    resources = create_application_resources(_integration_settings())
    try:
        checks = await resources.readiness()
        assert checks.ready is True
        assert checks.database == "ok"
        assert checks.cache == "ok"

        async for session in resources.database.session():
            result = await session.execute(text("SELECT 1"))
            assert result.scalar_one() == 1

        assert await resources.cache.client.ping() is True
    finally:
        await resources.close()
