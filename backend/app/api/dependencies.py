from collections.abc import AsyncIterator
from typing import cast

from fastapi import Request
from redis.asyncio import Redis
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.resources import ApplicationResources


def get_resources(request: Request) -> ApplicationResources:
    return cast(ApplicationResources, request.app.state.resources)


async def get_database_session(request: Request) -> AsyncIterator[AsyncSession]:
    resources = get_resources(request)
    async for session in resources.database.session():
        yield session


def get_redis_client(request: Request) -> Redis:
    return get_resources(request).cache.client
