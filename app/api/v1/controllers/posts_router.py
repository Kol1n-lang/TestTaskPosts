from fastapi import APIRouter

from dishka.integrations.fastapi import FromDishka, inject
from pydantic import UUID4

from app.core.models.pydantic_models import GetPost, CreatePost, UpdatePost
from app.core.schemas.service_protocols import (
    CreatePostServiceProtocol,
    GetPostServiceProtocol,
)
from app.core.schemas.service_protocols.posts_service_protocols import (
    DeletePostServiceProtocol,
    UpdatePostServiceProtocol,
)

posts_router = APIRouter(prefix="/posts", tags=["posts"])


@posts_router.post(
    path="",
    response_model=GetPost,
    description="Create a new post",
)
@inject
async def create_post(
    new_post: CreatePost, create_post_service: FromDishka[CreatePostServiceProtocol]
) -> GetPost:
    return await create_post_service(new_post)


@posts_router.get(
    path="/{post_id}",
    response_model=GetPost,
    description="Get a post",
)
@inject
async def get_post(
    post_id: UUID4,
    get_post_service: FromDishka[GetPostServiceProtocol],
) -> GetPost:
    return await get_post_service(post_id)


@posts_router.delete(
    path="/{post_id}",
    response_model=GetPost,
    description="Delete a post",
)
@inject
async def delete_post(
    post_id: UUID4,
    delete_post_service: FromDishka[DeletePostServiceProtocol],
) -> GetPost:
    return await delete_post_service(post_id)


@posts_router.put(
    path="/{post_id}",
    response_model=GetPost,
)
@inject
async def update_post(
    post_id: UUID4,
    post: UpdatePost,
    update_post_service: FromDishka[UpdatePostServiceProtocol],
) -> GetPost:
    return await update_post_service(post_id, post)
