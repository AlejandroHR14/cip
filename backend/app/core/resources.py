import asyncio
import logging
from dataclasses import dataclass
from typing import Literal, Protocol

from app.core.config import Settings
from app.core.database import DatabaseResource
from app.core.redis import RedisResource

logger = logging.getLogger("cip.resources")

DependencyStatus = Literal["ok", "unavailable"]


class DependencyCheck(Protocol):
    async def __call__(self, *, timeout_seconds: float) -> None: ...


class InfrastructureConfigurationError(RuntimeError):
    """Raised when required infrastructure settings are missing."""


@dataclass(frozen=True, slots=True)
class ReadinessChecks:
    database: DependencyStatus
    cache: DependencyStatus

    @property
    def ready(self) -> bool:
        return self.database == "ok" and self.cache == "ok"


@dataclass(slots=True)
class ApplicationResources:
    database: DatabaseResource
    cache: RedisResource
    readiness_timeout_seconds: float

    async def readiness(self) -> ReadinessChecks:
        database_status, cache_status = await asyncio.gather(
            self._check_dependency("database", self.database.check),
            self._check_dependency("cache", self.cache.check),
        )
        return ReadinessChecks(database=database_status, cache=cache_status)

    async def _check_dependency(
        self,
        dependency: str,
        check: DependencyCheck,
    ) -> DependencyStatus:
        try:
            await check(timeout_seconds=self.readiness_timeout_seconds)
        except Exception as exc:
            logger.warning(
                "dependency.unavailable",
                extra={"dependency": dependency, "error_type": type(exc).__name__},
            )
            return "unavailable"
        return "ok"

    async def close(self) -> None:
        await self.cache.close()
        await self.database.close()


def create_application_resources(settings: Settings) -> ApplicationResources:
    if not settings.database_url:
        raise InfrastructureConfigurationError("DATABASE_URL is required")
    if not settings.redis_url:
        raise InfrastructureConfigurationError("REDIS_URL is required")

    return ApplicationResources(
        database=DatabaseResource.create(
            settings.database_url,
            connect_timeout_seconds=settings.database_connect_timeout_seconds,
        ),
        cache=RedisResource.create(
            settings.redis_url,
            connect_timeout_seconds=settings.redis_connect_timeout_seconds,
            socket_timeout_seconds=settings.redis_socket_timeout_seconds,
        ),
        readiness_timeout_seconds=settings.readiness_timeout_seconds,
    )
