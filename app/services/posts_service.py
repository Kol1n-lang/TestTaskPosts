from pydantic import UUID4

from app.core.custom_exceptions import PostDoesNotExistsError
from app.core.models.pydantic_models import CreatePost, GetPost, UpdatePost
from app.core.schemas.repo_protocols import PostRepoProtocol, PostsRedisRepoProtocol


class PostServiceMixin:

    def __init__(
        self, post_repo: PostRepoProtocol, post_caching_repo: PostsRedisRepoProtocol
    ):
        self._post_repo = post_repo
        self._post_caching_repo = post_caching_repo


class CreatePostService:

    def __init__(self, post_repo: PostRepoProtocol):
        self._post_repo = post_repo

    async def __call__(self, new_post: CreatePost) -> GetPost:
        res = await self._post_repo.create_new_post(new_post.title, new_post.content)
        return GetPost.model_validate(res)


class GetPostService(PostServiceMixin):

    async def __call__(self, post_id: UUID4) -> GetPost:
        post = await self._post_caching_repo.get(post_id)
        if post is None:
            res = await self._post_repo.get_post(post_id)

            if res is None:
                raise PostDoesNotExistsError

            post = GetPost.model_validate(res)
            await self._post_caching_repo.cache_post(post)
            return GetPost.model_validate(res)
        return post


class DeletePostService(PostServiceMixin):

    async def __call__(self, post_id: UUID4) -> GetPost:
        res = await self._post_repo.delete_post(post_id)

        if res is None:
            raise PostDoesNotExistsError

        post = GetPost.model_validate(res)
        await self._post_caching_repo.delete(post.id)
        return post


class UpdatePostService(PostServiceMixin):

    async def __call__(self, post_id: UUID4, new_post: UpdatePost) -> GetPost:
        if (await self._post_repo.get_post(post_id)) is None:
            raise PostDoesNotExistsError

        res = await self._post_repo.update_post(
            post_id, new_post.title, new_post.content
        )
        await self._post_caching_repo.delete(post_id)
        return GetPost.model_validate(res)
