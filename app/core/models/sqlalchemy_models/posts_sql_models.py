from sqlalchemy.orm import Mapped
from sqlalchemy.testing.schema import mapped_column

from .base_model import Base


class Post(Base):
    title: Mapped[str] = mapped_column(nullable=False)
    content: Mapped[str] = mapped_column(nullable=False)
