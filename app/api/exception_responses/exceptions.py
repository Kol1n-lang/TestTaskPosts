from fastapi import Request, status
from starlette.responses import JSONResponse

from app.core.custom_exceptions import PostDoesNotExistsError


async def post_does_not_exist(
    request: Request, exc: PostDoesNotExistsError
) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"detail": "Post does not exist"},
    )
