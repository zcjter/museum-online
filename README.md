# 在线博物馆系统 (Museum Online)

博物馆信息管理平台，支持博物馆 CRUD、馆藏文物管理、活动介绍、用户预约评分等功能。

## 技术栈

### 后端

- **框架**: FastAPI (Python 3.11+)
- **ORM**: SQLAlchemy 2.0 (异步)
- **数据库**: SQLite (开发) / 可切换 MySQL
- **认证**: JWT (python-jose)
- **密码**: bcrypt

### 前端

- **框架**: Vue 3 + Composition API
- **UI**: Element Plus
- **路由**: Vue Router 4
- **HTTP**: Axios
- **构建**: Vite 5

## 快速开始

### 1. 启动后端

```powershell
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8000
```

API 文档自动生成：`http://localhost:8000/docs`

### 2. 启动前端

```powershell
cd frontend
npm install
npm run dev
```

浏览器打开 `http://localhost:8081`

## 功能

| 功能 | 说明 |
|---|---|
| 博物馆管理 | 添加/编辑/删除博物馆，支持 Markdown 介绍 |
| 馆藏文物 | 按博物馆管理文物，支持图片上传 |
| 活动安排 | 活动时间线，支持开始/结束日期 |
| 用户认证 | 注册/登录，JWT 令牌 |
| 角色管理 | USER（普通用户）/ ADMIN（管理员） |
| 预约参观 | 用户预约，管理员审核 |
| 评分评价 | 博物馆评分、文物评价 |
| 资讯动态 | 博物馆资讯发布管理 |
| 图片上传 | 支持 JPEG/PNG，自动重命名存储 |

## 管理员设置

注册用户后，修改数据库角色：

```powershell
cd backend
python -c "import sqlite3; conn = sqlite3.connect('museum.db'); name = input('用户名: '); conn.execute(\"UPDATE user SET role='ADMIN' WHERE username=?\", (name,)); conn.commit(); print('完成'); conn.close()"
```

或使用 `set_admin.py` 脚本。

## API 接口

所有接口路径以 `/api` 开头，完整文档见 `/docs` 端点。

### 博物馆
- `GET /api/museums` - 列表（支持关键字搜索）
- `GET /api/museums/{id}` - 详情
- `POST /api/museums` - 新增
- `PUT /api/museums/{id}` - 更新
- `DELETE /api/museums/{id}` - 删除

### 文物
- `GET /api/museums/{id}/artifacts` - 列表
- `POST /api/museums/{id}/artifacts` - 新增
- `PUT /api/artifacts/{id}` - 更新
- `DELETE /api/artifacts/{id}` - 删除

### 活动
- `GET /api/museums/{id}/activities` - 列表
- `POST /api/museums/{id}/activities` - 新增
- `PUT /api/activities/{id}` - 更新
- `DELETE /api/activities/{id}` - 删除

### 认证
- `POST /api/register` - 注册
- `POST /api/login` - 登录

更多接口见 `/docs`。

## 配色

| 用途 | 色值 |
|---|---|
| 主色 | `#2c3e50` 深蓝灰 |
| 辅色 | `#34495e` 灰蓝 |
| 强调色 | `#c0392b` 故宫红 |
| 背景色 | `#f5f5f5` 浅灰 |
