from typing import cast

from fastapi import APIRouter, Request, Response, status

from app.api.schemas.health import (
    LivenessResponse,
    ReadinessCheckResponse,
    ReadinessResponse,
)
from app.core.resources import ApplicationResources

router = APIRouter(tags=["health"])


@router.get("/health", response_model=LivenessResponse, summary="Application liveness")
async def health() -> LivenessResponse:
    return LivenessResponse()


@router.get(
    "/ready",
    response_model=ReadinessResponse,
    summary="Application readiness",
    responses={status.HTTP_503_SERVICE_UNAVAILABLE: {"model": ReadinessResponse}},
)
async def readiness(request: Request, response: Response) -> ReadinessResponse:
    resources = cast(
        ApplicationResources | None,
        getattr(request.app.state, "resources", None),
    )
    if resources is None:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return ReadinessResponse(
            status="not_ready",
            checks=ReadinessCheckResponse(database="unavailable", cache="unavailable"),
        )

    checks = await resources.readiness()
    if not checks.ready:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return ReadinessResponse(
        status="ready" if checks.ready else "not_ready",
        checks=ReadinessCheckResponse(database=checks.database, cache=checks.cache),
    )
