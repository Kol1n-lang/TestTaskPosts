from pydantic import UUID4
from sqlalchemy import insert, select, delete, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.models.sqlalchemy_models import Post


class PostsRepo:

    def __init__(self, con: AsyncSession):
        self._con = con

    async def create_new_post(self, title: str, content: str) -> Post | None:
        query = (insert(Post).values(title=title, content=content)).returning(Post)

        query_res = (await self._con.execute(query)).scalar_one()
        return query_res

    async def get_post(self, post_id: UUID4) -> Post:
        query = select(Post).where(Post.id == post_id)
        query_res = (await self._con.execute(query)).scalar_one_or_none()
        return query_res

    async def delete_post(self, post_id: UUID4) -> Post | None:
        query = (delete(Post).where(Post.id == post_id)).returning(Post)

        query_res = (await self._con.execute(query)).scalar_one_or_none()
        return query_res

    async def update_post(self, post_id: UUID4, title: str, content: str) -> Post:
        query = (
            update(Post).where(Post.id == post_id).values(title=title, content=content)
        ).returning(Post)

        query_res = (await self._con.execute(query)).scalar_one()

        return query_res
