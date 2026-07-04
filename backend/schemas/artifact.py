from datetime import datetime
from typing import Optional

from schemas.base import CamelModel


class ArtifactBase(CamelModel):
    name: str
    image_url: Optional[str] = None
    description: Optional[str] = None
    era: Optional[str] = None


class ArtifactCreate(ArtifactBase):
    pass


class ArtifactUpdate(ArtifactBase):
    name: Optional[str] = None


class ArtifactResponse(ArtifactBase):
    id: int
    museum_id: int
    create_time: Optional[datetime] = None
