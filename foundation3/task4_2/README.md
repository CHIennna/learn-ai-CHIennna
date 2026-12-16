# TODO List（FastAPI + Vue3）

一个基于 **FastAPI（后端）+ Vue3（前端）+ SQLite（数据）** 的待办事项管理系统，支持对数据表进行完整的增删改查操作，并实现了**逻辑删除**与**分页查询**。

## 功能特性

- **增**：新增一条待办事项（标题、描述、标签）
- **改**：
  - 将一条 / 所有待办事项设为已完成
  - 将一条 / 所有已完成事项设为待办
  - 为事项打上 / 修改标签（学习、生活、工作、紧急等）
- **查**：
  - 查看所有已完成 / 所有待办 / 所有事项（分页）
  - 按关键字模糊搜索（分页）
  - 通过 id 查询事项
  - 按标签筛选事项（分页）
- **删**：删除一条 / 所有已完成 / 所有待办 / 所有事项
- **逻辑删除**：删除操作只修改 `is_deleted` 字段打标记，不真正 DROP/DELETE 数据；所有查询与更新均自动过滤已删除数据

## 技术栈

| 层 | 技术 |
| --- | --- |
| 后端 | Python 3.12、FastAPI、SQLAlchemy 2.x、Pydantic 2.x |
| 数据库 | SQLite（文件 `todo.db`，自动创建在项目根目录） |
| 前端 | Vue3（全局构建，已本地化，无需 CDN） |
| 服务器 | Uvicorn |

## 目录结构

```
task4_2/
├── app/                    # 后端
│   ├── __init__.py
│   ├── main.py             # FastAPI 入口（含静态资源挂载、异常处理）
│   ├── database.py         # 数据库连接与会话
│   ├── models.py           # Todo ORM 模型
│   ├── schemas.py          # Pydantic 模型与统一响应格式
│   └── routers/
│       └── todos.py        # 增删改查接口
├── frontend/               # 前端（Vue3，静态文件）
│   ├── index.html
│   ├── app.js
│   └── vue.global.prod.js  # 本地化 Vue3，离线可用
├── tests/
│   └── test_api.py         # API 测试脚本
├── requirements.txt        # Python 依赖
└── README.md
```

## 部署与运行

所有依赖都安装在**当前文件夹内的 `.venv`** 虚拟环境中，不影响系统大环境。

### 1. 准备 Python 环境

本项目使用 [uv](https://docs.astral.sh/uv/) 管理依赖（也可用系统自带的 `python -m venv` 代替）。

```bash
# 创建虚拟环境（生成 .venv 目录）
uv venv .venv

# 安装依赖（uv 会自动识别当前目录下的 .venv）
uv pip install -r requirements.txt
```

> 若 uv 未自动识别虚拟环境，可显式指定解释器：
> - Windows：`uv pip install --python .venv\Scripts\python.exe -r requirements.txt`
> - Linux / macOS：`uv pip install --python .venv/bin/python -r requirements.txt`

> 若使用传统方式（Windows 示例）：
> ```bash
> python -m venv .venv
> .venv\Scripts\activate
> pip install -r requirements.txt
> ```
> Linux / macOS 将激活命令改为 `source .venv/bin/activate`。

### 2. 启动后端

在项目根目录（`task4_2`）下执行：

```bash
# Windows
.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000

# Linux / macOS
.venv/bin/python -m uvicorn app.main:app --reload --port 8000
```

启动后访问：

| 地址 | 说明 |
| --- | --- |
| http://127.0.0.1:8000/ | 前端页面（Vue3） |
| http://127.0.0.1:8000/docs | 接口文档（Swagger UI） |
| http://127.0.0.1:8000/redoc | 接口文档（ReDoc） |
| http://127.0.0.1:8000/api/health | 健康检查 |

首次启动会自动创建 `todo.db` 数据表和 `todos` 表。

### 3. 运行测试

保持后端运行，另开一个终端执行：

```bash
# Windows
.venv\Scripts\python.exe tests\test_api.py

# Linux / macOS
.venv/bin/python tests/test_api.py
```

脚本会覆盖全部接口并打印 `[PASS]` / `[FAIL]`，最后输出汇总；任一失败则退出码为 1。

## 接口文档

统一前缀：`/api/todos`。所有接口返回 JSON，结构如下：

```json
{
  "code": 0,          // 0 表示成功；非 0（如 404/422）表示失败
  "message": "success",
  "data": { ... }     // 具体数据；失败时为 null
}
```

分页列表的 `data` 结构：

```json
{
  "items": [ { "id": 1, "title": "...", "description": null, "status": "pending", "tag": "学习", "created_at": "...", "updated_at": "..." } ],
  "total": 20,
  "page": 1,
  "size": 10,
  "pages": 2
}
```

### 增

| 方法 | 路径 | 说明 | 请求体 |
| --- | --- | --- | --- |
| POST | `/api/todos` | 新增一条待办事项 | `{"title": "...", "description": "...?", "tag": "...?"}` |

### 改

| 方法 | 路径 | 说明 | 请求体 |
| --- | --- | --- | --- |
| PUT | `/api/todos/{id}/complete` | 将一条待办设为已完成 | - |
| PUT | `/api/todos/{id}/pending` | 将一条已完成设为待办 | - |
| PUT | `/api/todos/{id}/tag` | 为一条事项打上/修改标签 | `{"tag": "学习"}` |
| PUT | `/api/todos/all/complete` | 将所有待办设为已完成 | - |
| PUT | `/api/todos/all/pending` | 将所有已完成设为待办 | - |

### 查

| 方法 | 路径 | 说明 | 查询参数 |
| --- | --- | --- | --- |
| GET | `/api/todos` | 分页查询事项 | `status`(pending/completed)、`keyword`、`tag`、`page`、`size` |
| GET | `/api/todos/{id}` | 通过 id 查询一条事项 | - |

示例：

```bash
# 所有事项（第 1 页，每页 10 条）
GET /api/todos?page=1&size=10

# 所有已完成 / 所有待办
GET /api/todos?status=completed
GET /api/todos?status=pending

# 关键字搜索
GET /api/todos?keyword=作业&page=1&size=10

# 按标签筛选
GET /api/todos?tag=学习&page=1&size=10
```

### 删（逻辑删除）

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| DELETE | `/api/todos/{id}` | 逻辑删除一条事项 |
| DELETE | `/api/todos/all/completed` | 逻辑删除所有已完成事项 |
| DELETE | `/api/todos/all/pending` | 逻辑删除所有待办事项 |
| DELETE | `/api/todos/all` | 逻辑删除所有事项 |

## 逻辑删除说明

- 数据表 `todos` 中有 `is_deleted` 字段，删除接口仅将其置为 `True`，**不真正删除行**。
- 所有查询（列表、按 id、筛选、搜索）和更新（完成/待办/标签）都会附带 `is_deleted = false` 过滤条件，因此已删除数据对用户不可见、也不会被更新。

## 前端使用说明

打开首页即可：添加事项、切换状态、修改标签、关键字搜索、标签筛选、分页浏览，以及批量完成/删除操作。前端为单页 Vue3 应用，静态文件由 FastAPI 统一托管，无需单独起前端服务。

## 与 AI 对话记录

> 本项目代码由 AI 辅助编写。请在提交作业时，将你与 AI 的对话链接（如 ChatGPT 分享链接）或导出的完整对话 Markdown 文件粘贴/放置到此处。
>
> 对话记录见：[在此填写链接或文件路径]
