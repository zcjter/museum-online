from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.activity import Activity
from schemas.activity import ActivityCreate, ActivityUpdate


async def get_activities_by_museum(db: AsyncSession, museum_id: int) -> List[Activity]:
    result = await db.execute(
        select(Activity).where(Activity.museum_id == museum_id).order_by(Activity.start_time.desc().nullslast())
    )
    return list(result.scalars().all())


async def get_activity(db: AsyncSession, activity_id: int) -> Optional[Activity]:
    result = await db.execute(select(Activity).where(Activity.id == activity_id))
    return result.scalar_one_or_none()


async def create_activity(db: AsyncSession, museum_id: int, data: ActivityCreate) -> Activity:
    activity = Activity(museum_id=museum_id, **data.model_dump())
    db.add(activity)
    await db.flush()
    await db.refresh(activity)
    return activity


async def update_activity(db: AsyncSession, activity_id: int, data: ActivityUpdate) -> Optional[Activity]:
    activity = await get_activity(db, activity_id)
    if not activity:
        return None
    for key, val in data.model_dump(exclude_unset=True).items():
        setattr(activity, key, val)
    await db.flush()
    await db.refresh(activity)
    return activity


async def delete_activity(db: AsyncSession, activity_id: int) -> bool:
    activity = await get_activity(db, activity_id)
    if not activity:
        return False
    await db.delete(activity)
    await db.flush()
    return True
