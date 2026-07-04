from datetime import datetime
from typing import Optional

from schemas.base import CamelModel


class MuseumRatingBase(CamelModel):
    rating: int = 5
    comment: Optional[str] = None
    username: Optional[str] = None
    user_id: Optional[int] = None


class MuseumRatingCreate(MuseumRatingBase):
    pass


class MuseumRatingResponse(MuseumRatingBase):
    id: int
    museum_id: int
    create_time: Optional[datetime] = None
