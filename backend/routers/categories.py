from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas.category import CategoryCreate, CategoryResponse
from services.category_service import create_category, delete_category, get_categories

router = APIRouter(prefix="/api/categories", tags=["分类"])


@router.get("", response_model_by_alias=True, response_model=list[CategoryResponse])
async def list_categories(db: AsyncSession = Depends(get_db)):
    return await get_categories(db)


@router.post("", response_model_by_alias=True, response_model=CategoryResponse)
async def add_category(data: CategoryCreate, db: AsyncSession = Depends(get_db)):
    return await create_category(db, data)


@router.delete("/{category_id}")
async def remove_category(category_id: int, db: AsyncSession = Depends(get_db)):
    ok = await delete_category(db, category_id)
    if not ok:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="分类不存在")
    return {"message": "删除成功"}
