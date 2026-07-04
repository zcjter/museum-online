from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.artifact import Artifact
from schemas.artifact import ArtifactCreate, ArtifactUpdate


async def get_artifacts_by_museum(db: AsyncSession, museum_id: int) -> List[Artifact]:
    result = await db.execute(
        select(Artifact).where(Artifact.museum_id == museum_id).order_by(Artifact.id.desc())
    )
    return list(result.scalars().all())


async def get_artifact(db: AsyncSession, artifact_id: int) -> Optional[Artifact]:
    result = await db.execute(select(Artifact).where(Artifact.id == artifact_id))
    return result.scalar_one_or_none()


async def create_artifact(db: AsyncSession, museum_id: int, data: ArtifactCreate) -> Artifact:
    artifact = Artifact(museum_id=museum_id, **data.model_dump())
    db.add(artifact)
    await db.flush()
    await db.refresh(artifact)
    return artifact


async def update_artifact(db: AsyncSession, artifact_id: int, data: ArtifactUpdate) -> Optional[Artifact]:
    artifact = await get_artifact(db, artifact_id)
    if not artifact:
        return None
    for key, val in data.model_dump(exclude_unset=True).items():
        setattr(artifact, key, val)
    await db.flush()
    await db.refresh(artifact)
    return artifact


async def delete_artifact(db: AsyncSession, artifact_id: int) -> bool:
    artifact = await get_artifact(db, artifact_id)
    if not artifact:
        return False
    await db.delete(artifact)
    await db.flush()
    return True
