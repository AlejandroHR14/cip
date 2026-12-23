import asyncio
from dataclasses import dataclass

from redis.asyncio import Redis


@dataclass(slots=True)
class RedisResource:
    client: Redis

    @classmethod
    def create(
        cls,
        url: str,
        *,
        connect_timeout_seconds: float,
        socket_timeout_seconds: float,
    ) -> "RedisResource":
        return cls(
            client=Redis.from_url(
                url,
                socket_connect_timeout=connect_timeout_seconds,
                socket_timeout=socket_timeout_seconds,
                decode_responses=True,
            )
        )

    async def check(self, *, timeout_seconds: float) -> None:
        await asyncio.wait_for(self.client.ping(), timeout=timeout_seconds)

    async def close(self) -> None:
        await self.client.aclose()
