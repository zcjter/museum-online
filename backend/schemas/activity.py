from datetime import date, datetime
from typing import Optional

from schemas.base import CamelModel


class ActivityBase(CamelModel):
    title: str
    image_url: Optional[str] = None
    content: Optional[str] = None
    start_time: Optional[date] = None
    end_time: Optional[date] = None


class ActivityCreate(ActivityBase):
    pass


class ActivityUpdate(ActivityBase):
    title: Optional[str] = None


class ActivityResponse(ActivityBase):
    id: int
    museum_id: int
    create_time: Optional[datetime] = None
