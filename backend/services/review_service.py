from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.review import Review
from schemas.review import ReviewCreate


async def get_reviews_by_artifact(db: AsyncSession, artifact_id: int) -> List[Review]:
    result = await db.execute(
        select(Review).where(Review.artifact_id == artifact_id).order_by(Review.id.desc())
    )
    return list(result.scalars().all())


async def create_review(db: AsyncSession, artifact_id: int, data: ReviewCreate) -> Review:
    review = Review(artifact_id=artifact_id, **data.model_dump())
    db.add(review)
    await db.flush()
    await db.refresh(review)
    return review


async def delete_review(db: AsyncSession, review_id: int) -> bool:
    result = await db.execute(select(Review).where(Review.id == review_id))
    review = result.scalar_one_or_none()
    if not review:
        return False
    await db.delete(review)
    await db.flush()
    return True
