from typing import Optional

from schemas.base import CamelModel


class CategoryBase(CamelModel):
    name: str


class CategoryCreate(CategoryBase):
    pass


class CategoryResponse(CategoryBase):
    id: int
