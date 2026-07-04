from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas.activity import ActivityCreate, ActivityResponse, ActivityUpdate
from services.activity_service import (
    create_activity,
    delete_activity,
    get_activities_by_museum,
    update_activity,
)

router = APIRouter(tags=["活动"])


@router.get("/api/museums/{museum_id}/activities", response_model_by_alias=True, response_model=list[ActivityResponse])
async def list_activities(museum_id: int, db: AsyncSession = Depends(get_db)):
    return await get_activities_by_museum(db, museum_id)


@router.post("/api/museums/{museum_id}/activities", response_model_by_alias=True, response_model=ActivityResponse)
async def add_activity(museum_id: int, data: ActivityCreate, db: AsyncSession = Depends(get_db)):
    return await create_activity(db, museum_id, data)


@router.put("/api/activities/{activity_id}", response_model_by_alias=True, response_model=ActivityResponse)
async def edit_activity(activity_id: int, data: ActivityUpdate, db: AsyncSession = Depends(get_db)):
    activity = await update_activity(db, activity_id, data)
    if not activity:
        raise HTTPException(status_code=404, detail="活动不存在")
    return activity


@router.delete("/api/activities/{activity_id}")
async def remove_activity(activity_id: int, db: AsyncSession = Depends(get_db)):
    ok = await delete_activity(db, activity_id)
    if not ok:
        raise HTTPException(status_code=404, detail="活动不存在")
    return {"message": "删除成功"}
