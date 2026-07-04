from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.museum_rating import MuseumRating
from schemas.museum_rating import MuseumRatingCreate


async def get_ratings_by_museum(db: AsyncSession, museum_id: int) -> List[MuseumRating]:
    result = await db.execute(
        select(MuseumRating).where(MuseumRating.museum_id == museum_id).order_by(MuseumRating.id.desc())
    )
    return list(result.scalars().all())


async def create_rating(db: AsyncSession, museum_id: int, data: MuseumRatingCreate) -> MuseumRating:
    rating = MuseumRating(museum_id=museum_id, **data.model_dump())
    db.add(rating)
    await db.flush()
    await db.refresh(rating)
    return rating


async def delete_rating(db: AsyncSession, rating_id: int) -> bool:
    result = await db.execute(select(MuseumRating).where(MuseumRating.id == rating_id))
    rating = result.scalar_one_or_none()
    if not rating:
        return False
    await db.delete(rating)
    await db.flush()
    return True
