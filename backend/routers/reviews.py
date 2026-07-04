from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas.review import ReviewCreate, ReviewResponse
from services.review_service import create_review, delete_review, get_reviews_by_artifact

router = APIRouter(tags=["评价"])


@router.get("/api/artifacts/{artifact_id}/reviews", response_model_by_alias=True, response_model=list[ReviewResponse])
async def list_reviews(artifact_id: int, db: AsyncSession = Depends(get_db)):
    return await get_reviews_by_artifact(db, artifact_id)


@router.post("/api/artifacts/{artifact_id}/reviews", response_model_by_alias=True, response_model=ReviewResponse)
async def add_review(artifact_id: int, data: ReviewCreate, db: AsyncSession = Depends(get_db)):
    return await create_review(db, artifact_id, data)


@router.delete("/api/reviews/{review_id}")
async def remove_review(review_id: int, db: AsyncSession = Depends(get_db)):
    ok = await delete_review(db, review_id)
    if not ok:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="评价不存在")
    return {"message": "删除成功"}
