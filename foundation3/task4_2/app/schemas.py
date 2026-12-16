"""Pydantic 请求/响应模型与统一响应格式。"""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


def ok(data: Any = None, message: str = "success") -> dict:
    """统一成功响应：``{"code": 0, "message": ..., "data": ...}``。"""
    return {"code": 0, "message": message, "data": data}


def err(code: int, message: str) -> dict:
    """统一错误响应：``{"code": ..., "message": ..., "data": null}``。"""
    return {"code": code, "message": message, "data": None}


class TodoCreate(BaseModel):
    """新增待办事项的请求体。"""

    title: str = Field(..., min_length=1, max_length=200, description="事项标题")
    description: str | None = Field(None, max_length=2000, description="事项描述")
    tag: str | None = Field(None, max_length=50, description="标签，如：学习/生活/紧急")


class TodoTagUpdate(BaseModel):
    """修改标签的请求体。"""

    tag: str | None = Field(
        None, max_length=50, description="新标签；传空字符串或 null 表示清除标签"
    )


class TodoOut(BaseModel):
    """待办事项的返回模型。"""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str | None
    status: str
    tag: str | None
    created_at: datetime
    updated_at: datetime


class Page(BaseModel):
    """分页列表返回模型。"""

    items: list[TodoOut]
    total: int
    page: int
    size: int
    pages: int
