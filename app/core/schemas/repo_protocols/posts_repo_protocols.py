from typing import Protocol

from pydantic import UUID4

from app.core.models.sqlalchemy_models import Post


class PostRepoProtocol(Protocol):
    async def create_new_post(self, title: str, content: str) -> Post:
        """Creating a new post in DB"""
        pass

    async def get_post(self, post_id: UUID4) -> Post | None:
        """Getting a post"""
        pass

    async def delete_post(self, post_id: UUID4) -> Post | None:
        """Deleting a post"""
        pass

    async def update_post(self, post_id: UUID4, title: str, content: str) -> Post:
        """Updating a post"""
        pass
