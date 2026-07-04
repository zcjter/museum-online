from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.news import News
from schemas.news import NewsCreate


async def get_news_by_museum(db: AsyncSession, museum_id: int) -> List[News]:
    result = await db.execute(
        select(News).where(News.museum_id == museum_id).order_by(News.id.desc())
    )
    return list(result.scalars().all())


async def create_news(db: AsyncSession, museum_id: int, data: NewsCreate) -> News:
    news = News(museum_id=museum_id, **data.model_dump())
    db.add(news)
    await db.flush()
    await db.refresh(news)
    return news


async def delete_news(db: AsyncSession, news_id: int) -> bool:
    result = await db.execute(select(News).where(News.id == news_id))
    news = result.scalar_one_or_none()
    if not news:
        return False
    await db.delete(news)
    await db.flush()
    return True
