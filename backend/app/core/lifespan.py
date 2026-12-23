import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import Settings
from app.core.resources import create_application_resources

logger = logging.getLogger("cip.lifecycle")


@asynccontextmanager
async def application_lifespan(app: FastAPI) -> AsyncIterator[None]:
    settings: Settings = app.state.settings
    resources = create_application_resources(settings)
    app.state.resources = resources
    logger.info("infrastructure.initialized")
    try:
        yield
    finally:
        await resources.close()
        logger.info("infrastructure.closed")
