from typing import Protocol

from pydantic import UUID4

from app.core.models.pydantic_models import GetPost, CreatePost, UpdatePost


class CreatePostServiceProtocol(Protocol):

    async def __call__(self, new_post: CreatePost) -> GetPost:
        """Creating a new post"""
        pass


class GetPostServiceProtocol(Protocol):

    async def __call__(self, post_id: UUID4) -> GetPost:
        """Getting a post"""
        pass


class DeletePostServiceProtocol(Protocol):

    async def __call__(self, post_id: UUID4) -> GetPost:
        """Deleting a post"""
        pass


class UpdatePostServiceProtocol(Protocol):

    async def __call__(self, post_id: UUID4, post: UpdatePost) -> GetPost:
        """Updating a post"""
        pass
