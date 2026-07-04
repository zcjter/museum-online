from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas.museum import MuseumCreate, MuseumResponse, MuseumUpdate
from services.museum_service import (
    create_museum,
    delete_museum,
    get_museum,
    get_museums,
    update_museum,
)

router = APIRouter(prefix="/api/museums", tags=["博物馆"])


@router.get("", response_model_by_alias=True, response_model=list[MuseumResponse])
async def list_museums(keyword: Optional[str] = Query(None), db: AsyncSession = Depends(get_db)):
    return await get_museums(db, keyword)


@router.get("/{museum_id}", response_model_by_alias=True, response_model=MuseumResponse)
async def detail_museum(museum_id: int, db: AsyncSession = Depends(get_db)):
    museum = await get_museum(db, museum_id)
    if not museum:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="博物馆不存在")
    return museum


@router.post("", response_model_by_alias=True, response_model=MuseumResponse)
async def add_museum(data: MuseumCreate, db: AsyncSession = Depends(get_db)):
    return await create_museum(db, data)


@router.put("/{museum_id}", response_model_by_alias=True, response_model=MuseumResponse)
async def edit_museum(museum_id: int, data: MuseumUpdate, db: AsyncSession = Depends(get_db)):
    museum = await update_museum(db, museum_id, data)
    if not museum:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="博物馆不存在")
    return museum


@router.delete("/{museum_id}")
async def remove_museum(museum_id: int, db: AsyncSession = Depends(get_db)):
    ok = await delete_museum(db, museum_id)
    if not ok:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="博物馆不存在")
    return {"message": "删除成功"}
