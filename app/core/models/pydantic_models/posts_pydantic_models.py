from typing import Optional

from pydantic import BaseModel, Field, UUID4, ConfigDict


class CreatePost(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    title: str = Field(..., description="title of post", min_length=4, max_length=50)
    content: str = Field(
        ..., description="content of post", min_length=4, max_length=1000
    )


class GetPost(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID4 = Field(..., description="id of post")
    title: str = Field(..., description="title of post", min_length=4, max_length=50)
    content: str = Field(
        ..., description="content of post", min_length=4, max_length=1000
    )


class UpdatePost(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    title: Optional[str] = Field(
        None, description="title of post", min_length=4, max_length=50
    )
    content: Optional[str] = Field(
        None, description="content of post", min_length=4, max_length=1000
    )
