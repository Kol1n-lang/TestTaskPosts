from typing import Protocol

from pydantic.v1 import UUID4

from app.core.models.pydantic_models import GetPost


class PostsRedisRepoProtocol(Protocol):

    async def cache_post(self, post: GetPost) -> None:
        """Caching post"""
        pass

    async def get(self, post_id: UUID4) -> GetPost | None:
        """Getting post"""
        pass

    async def delete(self, post_id: UUID4) -> None:
        """Deleting post"""
        pass
