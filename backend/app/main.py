from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.exception_handlers import register_exception_handlers
from app.api.routes.health import router as health_router
from app.core.config import Settings, get_settings
from app.core.lifespan import application_lifespan
from app.core.logging import configure_logging
from app.core.middleware.request_context import RequestContextMiddleware


def create_app(
    settings: Settings | None = None,
    *,
    initialize_resources: bool = True,
) -> FastAPI:
    resolved_settings = settings or get_settings()
    configure_logging(
        level=resolved_settings.log_level,
        environment=resolved_settings.environment,
    )

    application = FastAPI(
        title=resolved_settings.app_name,
        version=resolved_settings.app_version,
        description=(
            "Market analysis platform. Automated trading is intentionally disabled in this version."
        ),
        lifespan=application_lifespan if initialize_resources else None,
    )
    application.state.settings = resolved_settings

    application.add_middleware(
        CORSMiddleware,
        allow_origins=resolved_settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=["GET", "POST", "OPTIONS"],
        allow_headers=["Content-Type", "Authorization", "X-Request-ID"],
        expose_headers=["X-Request-ID"],
    )
    application.add_middleware(RequestContextMiddleware)

    register_exception_handlers(application)
    application.include_router(health_router, prefix=resolved_settings.api_v1_prefix)

    @application.get("/", include_in_schema=False)
    async def root() -> dict[str, str]:
        return {
            "name": resolved_settings.app_name,
            "docs": "/docs",
            "health": f"{resolved_settings.api_v1_prefix}/health",
            "readiness": f"{resolved_settings.api_v1_prefix}/ready",
        }

    return application


app = create_app()
