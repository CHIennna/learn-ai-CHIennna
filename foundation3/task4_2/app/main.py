"""FastAPI 应用入口。

启动后：
- 后端 API：http://127.0.0.1:8000/api/...
- 前端页面：http://127.0.0.1:8000/
- 接口文档（Swagger）：http://127.0.0.1:8000/docs
"""

from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from . import models  # noqa: F401  确保模型注册到 Base.metadata
from .database import BASE_DIR, Base, engine
from .routers import todos

FRONTEND_DIR = BASE_DIR / "frontend"


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时自动建表（若表不存在）
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="TODO List API",
    description="待办事项增删改查接口（逻辑删除 + 分页）",
    version="1.0.0",
    lifespan=lifespan,
)

# 允许跨域（便于前端单独用 dev server 调试时也能访问）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """把 HTTPException 统一成 ``{code, message, data}`` 结构。"""
    return JSONResponse(
        status_code=exc.status_code,
        content={"code": exc.status_code, "message": str(exc.detail), "data": None},
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """参数校验失败时也返回统一结构。"""
    return JSONResponse(
        status_code=422,
        content={"code": 422, "message": "参数校验失败", "data": exc.errors()},
    )


app.include_router(todos.router)


@app.get("/api/health", tags=["系统"])
def health():
    return {"code": 0, "message": "ok", "data": {"status": "up"}}


# 前端静态资源挂载在根路径（需在 API 路由之后注册，避免拦截 /api）
app.mount("/", StaticFiles(directory=str(FRONTEND_DIR), html=True), name="frontend")
