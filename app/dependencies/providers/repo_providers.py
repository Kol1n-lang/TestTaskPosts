from dishka import Provider, provide, Scope
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings
from app.core.schemas.repo_protocols import PostRepoProtocol, PostsRedisRepoProtocol
from app.repositories import PostsRepo
from app.repositories.posts_cached_repo import PostCachingRepo


class RepoProvider(Provider):

    @provide(scope=Scope.REQUEST)
    async def get_posts_repo(self, con: AsyncSession) -> PostRepoProtocol:
        return PostsRepo(con)

    @provide(scope=Scope.REQUEST)
    async def get_post_cached_repo(self, settings: Settings) -> PostsRedisRepoProtocol:
        return PostCachingRepo(settings)
