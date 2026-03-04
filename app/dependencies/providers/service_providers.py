from dishka import Provider, provide, Scope

from app.core.schemas.repo_protocols import PostRepoProtocol, PostsRedisRepoProtocol
from app.core.schemas.service_protocols import (
    CreatePostServiceProtocol,
    GetPostServiceProtocol,
)
from app.core.schemas.service_protocols.posts_service_protocols import (
    DeletePostServiceProtocol,
    UpdatePostServiceProtocol,
)
from app.services.posts_service import (
    CreatePostService,
    GetPostService,
    DeletePostService,
    UpdatePostService,
)


class ServiceProvider(Provider):

    @provide(scope=Scope.REQUEST)
    async def post_create_service(
        self, posts_repo: PostRepoProtocol
    ) -> CreatePostServiceProtocol:
        return CreatePostService(posts_repo)

    @provide(scope=Scope.REQUEST)
    async def post_get_service(
        self, posts_repo: PostRepoProtocol, post_cached_repo: PostsRedisRepoProtocol
    ) -> GetPostServiceProtocol:
        return GetPostService(posts_repo, post_cached_repo)

    @provide(scope=Scope.REQUEST)
    async def post_delete_service(
        self, posts_repo: PostRepoProtocol, post_cached_repo: PostsRedisRepoProtocol
    ) -> DeletePostServiceProtocol:
        return DeletePostService(posts_repo, post_cached_repo)

    @provide(scope=Scope.REQUEST)
    async def post_update_service(
        self, posts_repo: PostRepoProtocol, post_cached_repo: PostsRedisRepoProtocol
    ) -> UpdatePostServiceProtocol:
        return UpdatePostService(posts_repo, post_cached_repo)
