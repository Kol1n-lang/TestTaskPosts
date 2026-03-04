from fastapi import FastAPI

from app.api.exception_responses.exceptions import post_does_not_exist
from app.api.v1.controllers import posts_router
from dishka.integrations.fastapi import setup_dishka

from app.core.custom_exceptions import PostDoesNotExistsError
from app.dependencies.container import container


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(PostDoesNotExistsError, post_does_not_exist)  # type: ignore


def init_routers(app: FastAPI, prefix: str) -> None:
    app.include_router(posts_router, prefix=prefix)


def init_app() -> FastAPI:
    app = FastAPI(
        title="Posts API",
        description="Posts API Test",
        version="1.0.0",
    )

    init_routers(app, prefix="/api/v1")
    setup_dishka(app=app, container=container)
    register_exception_handlers(app)
    return app
