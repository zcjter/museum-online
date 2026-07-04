from datetime import datetime
from typing import Optional

from schemas.base import CamelModel


class NewsBase(CamelModel):
    title: str
    content: Optional[str] = None
    category: str = "NEWS"


class NewsCreate(NewsBase):
    pass


class NewsResponse(NewsBase):
    id: int
    museum_id: int
    create_time: Optional[datetime] = None
