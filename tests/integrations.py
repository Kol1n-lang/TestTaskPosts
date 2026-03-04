import logging
import redis
from pydantic import UUID4
from requests import request

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class Post:
    def __init__(self, title: str, content: str):
        self.title = title
        self.content = content


class RedisClient:
    def __init__(self, host="localhost", port=6379):
        self.redis = redis.Redis(
            host=host,
            port=port,
            db=0,
            decode_responses=True,
        )

    def check_cache(self, post_id: UUID4) -> bool:
        cached_post = self.redis.get(str(post_id))
        return cached_post is not None


def test_caching() -> None:
    post = Post(
        title="Title of MyPost",
        content="Content of MyPost",
    )

    test_creating = request(
        method="post",
        url="http://127.0.0.1:8000/api/v1/posts",
        json={
            "title": post.title,
            "content": post.content,
        },
    )

    post_id = test_creating.json()["id"]
    logger.info(f"Created post with ID: {post_id}")

    request(
        method="get",
        url=f"http://127.0.0.1:8000/api/v1/posts/{post_id}",
    )

    redis_client = RedisClient()

    if redis_client.check_cache(post_id):
        logger.info("Post in cache, working right")
    else:
        logger.warning("Your cache is not working")

    request(
        method="delete",
        url=f"http://127.0.0.1:8000/api/v1/posts/{post_id}",
    )

    if not redis_client.check_cache(post_id):
        logger.info("Post delete from cache, working right")
    else:
        logger.warning("Post does not delete, check delete method of repository")


if __name__ == "__main__":
    test_caching()
