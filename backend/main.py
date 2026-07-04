import os
import warnings

# 静默 bcrypt 密码长度警告（用户密码正常范围内，不影响功能）
warnings.filterwarnings("ignore", message=".*password.*")

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from config import UPLOAD_DIR
from database import init_db

from routers import (
    museums,
    artifacts,
    activities,
    auth,
    appointments,
    categories,
    news,
    ratings,
    reviews,
    upload,
)

app = FastAPI(title="在线博物馆系统", version="1.0.0")

# CORS - 允许前端开发服务器
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8081", "http://127.0.0.1:8081"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 静态文件 - 上传目录
os.makedirs(UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

# 注册路由
app.include_router(museums.router)
app.include_router(artifacts.router)
app.include_router(activities.router)
app.include_router(auth.router)
app.include_router(appointments.router)
app.include_router(categories.router)
app.include_router(news.router)
app.include_router(ratings.router)
app.include_router(reviews.router)
app.include_router(upload.router)


@app.on_event("startup")
async def startup():
    await init_db()


@app.get("/")
async def root():
    return {"message": "在线博物馆系统 API"}
