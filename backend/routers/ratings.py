from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas.museum_rating import MuseumRatingCreate, MuseumRatingResponse
from services.rating_service import create_rating, delete_rating, get_ratings_by_museum

router = APIRouter(tags=["评分"])


@router.get("/api/museums/{museum_id}/ratings", response_model_by_alias=True, response_model=list[MuseumRatingResponse])
async def list_ratings(museum_id: int, db: AsyncSession = Depends(get_db)):
    return await get_ratings_by_museum(db, museum_id)


@router.post("/api/museums/{museum_id}/ratings", response_model_by_alias=True, response_model=MuseumRatingResponse)
async def add_rating(museum_id: int, data: MuseumRatingCreate, db: AsyncSession = Depends(get_db)):
    return await create_rating(db, museum_id, data)


@router.delete("/api/ratings/{rating_id}")
async def remove_rating(rating_id: int, db: AsyncSession = Depends(get_db)):
    ok = await delete_rating(db, rating_id)
    if not ok:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="评分不存在")
    return {"message": "删除成功"}
