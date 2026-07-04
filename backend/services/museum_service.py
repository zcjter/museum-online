from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.museum import Museum
from schemas.museum import MuseumCreate, MuseumUpdate


async def get_museums(db: AsyncSession, keyword: Optional[str] = None) -> List[Museum]:
    stmt = select(Museum).order_by(Museum.id.desc())
    if keyword:
        stmt = stmt.where(Museum.name.contains(keyword))
    result = await db.execute(stmt)
    return list(result.scalars().all())


async def get_museum(db: AsyncSession, museum_id: int) -> Optional[Museum]:
    result = await db.execute(select(Museum).where(Museum.id == museum_id))
    return result.scalar_one_or_none()


async def create_museum(db: AsyncSession, data: MuseumCreate) -> Museum:
    museum = Museum(**data.model_dump())
    db.add(museum)
    await db.flush()
    await db.refresh(museum)
    return museum


async def update_museum(db: AsyncSession, museum_id: int, data: MuseumUpdate) -> Optional[Museum]:
    museum = await get_museum(db, museum_id)
    if not museum:
        return None
    for key, val in data.model_dump(exclude_unset=True).items():
        setattr(museum, key, val)
    await db.flush()
    await db.refresh(museum)
    return museum


async def delete_museum(db: AsyncSession, museum_id: int) -> bool:
    museum = await get_museum(db, museum_id)
    if not museum:
        return False
    await db.delete(museum)
    await db.flush()
    return True
