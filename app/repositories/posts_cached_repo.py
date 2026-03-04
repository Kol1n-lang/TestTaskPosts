from pydantic import UUID4

from app.core.config import Settings

import redis.asyncio as redis

from app.core.models.pydantic_models import GetPost


class PostCachingRepo:

    def __init__(self, settings: Settings):
        self.redis = redis.Redis(
            host=settings.redis.redis_host,
            port=settings.redis.redis_port,
            db=settings.redis.redis_db,
            decode_responses=True,
        )

    async def get(self, post_id: UUID4) -> GetPost | None:
        cached_post = await self.redis.get(str(post_id))

        if cached_post is None:
            return None
        return GetPost.model_validate_json(cached_post)

    async def cache_post(self, post: GetPost) -> None:
        post_data = post.model_dump_json()

        await self.redis.set(str(post.id), post_data)

        await self.redis.expire(str(post.id), 10)

    async def delete(self, post_id: UUID4) -> None:
        await self.redis.delete(str(post_id))
