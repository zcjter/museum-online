from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas.news import NewsCreate, NewsResponse
from services.news_service import create_news, delete_news, get_news_by_museum

router = APIRouter(tags=["资讯"])


@router.get("/api/museums/{museum_id}/news", response_model_by_alias=True, response_model=list[NewsResponse])
async def list_news(museum_id: int, db: AsyncSession = Depends(get_db)):
    return await get_news_by_museum(db, museum_id)


@router.post("/api/museums/{museum_id}/news", response_model_by_alias=True, response_model=NewsResponse)
async def add_news(museum_id: int, data: NewsCreate, db: AsyncSession = Depends(get_db)):
    return await create_news(db, museum_id, data)


@router.delete("/api/news/{news_id}")
async def remove_news(news_id: int, db: AsyncSession = Depends(get_db)):
    ok = await delete_news(db, news_id)
    if not ok:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="资讯不存在")
    return {"message": "删除成功"}
