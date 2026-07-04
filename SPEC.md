# 在线博物馆系统规格说明书

## 1. 项目概述

- **项目名称**: 在线博物馆系统 (Museum Online)
- **项目类型**: Web全栈应用
- **核心功能**: 博物馆信息管理平台，支持博物馆CRUD、馆藏文物管理、活动介绍等功能
- **目标用户**: 博物馆管理员、游客

## 2. 技术架构

### 后端
- **框架**: SpringBoot 2.7.x
- **数据库**: MySQL + JPA/Hibernate
- **API**: RESTful API
- **工具**: Lombok, Validation

### 前端
- **框架**: Vue 3.x + Element Plus
- **状态管理**: Pinia
- **构建工具**: Vite
- **HTTP**: Axios

## 3. 数据库设计

### museum (博物馆表)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Long | 主键 |
| name | String | 博物馆名称 |
| location | String | 所在地 |
| imageUrl | String | 封面图片 |
| description | String | 介绍(MD格式) |
| openingHours | String | 开放时间 |
| contactPhone | String | 联系电话 |
| createTime | Date | 创建时间 |

### artifact (馆藏文物表)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Long | 主键 |
| museumId | Long | 所属博物馆ID |
| name | String | 文物名称 |
| imageUrl | String | 文物图片 |
| description | String | 文物介绍(MD) |
| era | String | 所属年代 |
| createTime | Date | 创建时间 |

### activity (活动介绍表)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Long | 主键 |
| museumId | Long | 所属博物馆ID |
| title | String | 活动标题 |
| imageUrl | String | 活动图片 |
| content | String | 活动内容(MD) |
| startTime | Date | 开始时间 |
| endTime | Date | 结束时间 |
| createTime | Date | 创建时间 |

## 4. 页面设计

### 4.1 博物馆列表页
- 顶部导航栏（系统标题）
- 搜索栏（按名称搜索）
- 博物馆卡片网格展示（3列）
- 每个卡片显示：封面图、名称、位置、简介摘要
- 卡片操作按钮：查看详情、编辑、删除
- 底部添加按钮（弹出表单对话框）

### 4.2 博物馆详情页
- 大封面图片Banner
- 博物馆名称、位置、联系方式
- 标签页切换：
  - 简介（Markdown渲染）
  - 馆藏文物（卡片网格）
  - 活动安排（时间线列表）
- 文物/活动添加按钮

### 4.3 表单对话框
- 博物馆表单：名称、位置、开放时间、电话、封面图、介绍(MD)
- 文物表单：名称、年代、图片、介绍(MD)
- 活动表单：标题、时间、图片、内容(MD)

## 5. UI设计规范

### 配色方案
- 主色: #2c3e50 (深蓝灰)
- 辅色: #34495e (灰蓝)
- 强调色: #c0392b (故宫红)
- 背景色: #f5f5f5 (浅灰)
- 卡片背景: #ffffff (白色)

### 字体
- 标题: "Noto Serif SC", serif (衬线体，典雅)
- 正文: "Noto Sans SC", sans-serif

### 组件样式
- 卡片: 圆角8px，阴影hover增强
- 按钮: 圆角6px，主色/强调色
- 标签页: 简洁线条式

## 6. API接口

### 博物馆
- GET /api/museums - 列表
- GET /api/museums/{id} - 详情
- POST /api/museums - 新增
- PUT /api/museums/{id} - 更新
- DELETE /api/museums/{id} - 删除

### 文物
- GET /api/museums/{museumId}/artifacts - 列表
- POST /api/museums/{museumId}/artifacts - 新增
- PUT /api/artifacts/{id} - 更新
- DELETE /api/artifacts/{id} - 删除

### 活动
- GET /api/museums/{museumId}/activities - 列表
- POST /api/museums/{museumId}/activities - 新增
- PUT /api/activities/{id} - 更新
- DELETE /api/activities/{id} - 删除