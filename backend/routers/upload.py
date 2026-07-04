import os
import uuid

from fastapi import APIRouter, UploadFile, File

from config import UPLOAD_DIR

router = APIRouter(prefix="/api", tags=["上传"])


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    ext = os.path.splitext(file.filename or ".jpg")[1] or ".jpg"
    filename = f"{uuid.uuid4().hex}{ext}"
    filepath = os.path.join(UPLOAD_DIR, filename)
    content = await file.read()
    with open(filepath, "wb") as f:
        f.write(content)
    url = f"/uploads/{filename}"
    return {"url": url}
