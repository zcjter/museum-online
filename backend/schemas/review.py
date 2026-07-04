from datetime import datetime
from typing import Optional

from schemas.base import CamelModel


class ReviewBase(CamelModel):
    content: str
    rating: int = 5
    username: Optional[str] = None
    user_id: Optional[int] = None


class ReviewCreate(ReviewBase):
    pass


class ReviewResponse(ReviewBase):
    id: int
    artifact_id: int
    create_time: Optional[datetime] = None
