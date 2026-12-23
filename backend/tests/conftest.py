from collections.abc import AsyncIterator

import pytest
from app.core.config import Settings
from app.main import create_app
from fastapi import FastAPI
from httpx import ASGITransport, AsyncClient


@pytest.fixture
def test_settings() -> Settings:
    return Settings(environment="test", log_level="DEBUG")


@pytest.fixture
def application(test_settings: Settings) -> FastAPI:
    return create_app(test_settings, initialize_resources=False)


@pytest.fixture
async def client(application: FastAPI) -> AsyncIterator[AsyncClient]:
    transport = ASGITransport(app=application, raise_app_exceptions=False)
    async with AsyncClient(transport=transport, base_url="http://test") as async_client:
        yield async_client
