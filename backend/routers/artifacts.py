from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas.artifact import ArtifactCreate, ArtifactResponse, ArtifactUpdate
from services.artifact_service import (
    create_artifact,
    delete_artifact,
    get_artifact,
    get_artifacts_by_museum,
    update_artifact,
)

router = APIRouter(tags=["文物"])


@router.get("/api/museums/{museum_id}/artifacts", response_model_by_alias=True, response_model=list[ArtifactResponse])
async def list_artifacts(museum_id: int, db: AsyncSession = Depends(get_db)):
    return await get_artifacts_by_museum(db, museum_id)


@router.get("/api/artifact/{artifact_id}", response_model_by_alias=True, response_model=ArtifactResponse)
async def detail_artifact(artifact_id: int, db: AsyncSession = Depends(get_db)):
    artifact = await get_artifact(db, artifact_id)
    if not artifact:
        raise HTTPException(status_code=404, detail="文物不存在")
    return artifact


@router.post("/api/museums/{museum_id}/artifacts", response_model_by_alias=True, response_model=ArtifactResponse)
async def add_artifact(museum_id: int, data: ArtifactCreate, db: AsyncSession = Depends(get_db)):
    return await create_artifact(db, museum_id, data)


@router.put("/api/artifacts/{artifact_id}", response_model_by_alias=True, response_model=ArtifactResponse)
async def edit_artifact(artifact_id: int, data: ArtifactUpdate, db: AsyncSession = Depends(get_db)):
    artifact = await update_artifact(db, artifact_id, data)
    if not artifact:
        raise HTTPException(status_code=404, detail="文物不存在")
    return artifact


@router.delete("/api/artifacts/{artifact_id}")
async def remove_artifact(artifact_id: int, db: AsyncSession = Depends(get_db)):
    ok = await delete_artifact(db, artifact_id)
    if not ok:
        raise HTTPException(status_code=404, detail="文物不存在")
    return {"message": "删除成功"}
