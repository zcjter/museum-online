from datetime import datetime
from typing import Optional

from schemas.base import CamelModel


class MuseumBase(CamelModel):
    name: str
    location: Optional[str] = None
    image_url: Optional[str] = None
    description: Optional[str] = None
    opening_hours: Optional[str] = None
    contact_phone: Optional[str] = None


class MuseumCreate(MuseumBase):
    pass


class MuseumUpdate(MuseumBase):
    name: Optional[str] = None


class MuseumResponse(MuseumBase):
    id: int
    create_time: Optional[datetime] = None
