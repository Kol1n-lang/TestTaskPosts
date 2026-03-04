from os import environ as env
from pathlib import Path

from pydantic import BaseModel, Field


def load_dotenv(path: str | Path) -> None:
    path = Path(path)
    if not path.exists():
        return
    with path.open(mode="r", encoding="utf-8") as file:
        for line in file:
            if line.startswith("#") or line.strip() == "":
                continue
            try:
                key, value = line.strip().split("=", maxsplit=1)
                value = value.strip().strip("'\"")
                env.setdefault(key, value)
            except ValueError:
                print(f"Invalid line in .env file: {line.strip()}")


load_dotenv(".env")


class DatabaseSettings(BaseModel):
    host: str = Field(default="localhost", alias="DB_HOST")
    port: int = Field(default=5432, alias="DB_PORT")
    user: str = Field(default="user", alias="DB_USER")
    password: str = Field(default="my_password", alias="DB_PASSWORD")
    db_name: str = Field(default="my_database", alias="DB_NAME")
    pool_size: int = Field(default=10, alias="POOL_SIZE")
    max_overflow: int = Field(default=10, alias="MAX_OVERFLOW")

    @property
    def db_uri(self) -> str:
        return f"postgresql+asyncpg://{self.user}:{self.password}@{self.host}:{self.port}/{self.db_name}"


class RedisSettings(BaseModel):
    redis_host: str = Field(default="localhost", alias="REDIS_HOST")
    redis_port: int = Field(default=6379, alias="REDIS_PORT")
    redis_db: int = Field(default=0, alias="REDIS_DB")


class Settings(BaseModel):
    database: DatabaseSettings = Field(default_factory=lambda: DatabaseSettings(**env))
    redis: RedisSettings = Field(default_factory=lambda: RedisSettings(**env))
