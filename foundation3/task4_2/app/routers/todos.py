"""待办事项的增删改查接口。

统一约定：
- 逻辑删除：删除接口只把 ``is_deleted`` 置为 True，数据仍保留在表中。
- 所有查询 / 更新接口都会过滤掉 ``is_deleted == True`` 的数据，
  因此已逻辑删除的事项对用户完全不可见。

路由顺序说明：静态路由（``/all/...``）必须注册在动态路由（``/{todo_id}``）
之前，否则 ``/all`` 会被当作 ``todo_id`` 匹配而报 422。
"""

import math
from datetime import datetime
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, or_, select, update
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Todo
from ..schemas import TodoCreate, TodoOut, TodoTagUpdate, ok

router = APIRouter(prefix="/api/todos", tags=["待办事项"])


def _get_todo_or_404(todo_id: int, db: Session) -> Todo:
    """按 id 取一条未删除的事项，不存在则抛 404。"""
    todo = db.get(Todo, todo_id)
    if todo is None or todo.is_deleted:
        raise HTTPException(status_code=404, detail=f"事项 {todo_id} 不存在")
    return todo


def _to_out(todo: Todo) -> dict:
    return TodoOut.model_validate(todo).model_dump()


# --------------------------------------------------------------------------
# 增
# --------------------------------------------------------------------------
@router.post("", status_code=201, summary="新增一条待办事项")
def create_todo(payload: TodoCreate, db: Session = Depends(get_db)):
    title = payload.title.strip()
    if not title:
        raise HTTPException(status_code=422, detail="标题不能为空")
    todo = Todo(
        title=title,
        description=payload.description,
        tag=(payload.tag.strip() or None) if payload.tag else None,
        status="pending",
    )
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return ok(_to_out(todo), "创建成功")


# --------------------------------------------------------------------------
# 查（列表统一走 GET /api/todos，通过 query 参数筛选 + 分页）
# --------------------------------------------------------------------------
@router.get("", summary="分页查询事项（支持状态/关键字/标签筛选）")
def list_todos(
    status: Literal["pending", "completed"] | None = Query(
        None, description="按状态筛选：pending=待办，completed=已完成"
    ),
    keyword: str | None = Query(None, description="按关键字模糊匹配标题或描述"),
    tag: str | None = Query(None, description="按标签精确筛选，如：学习"),
    page: int = Query(1, ge=1, description="页码，从 1 开始"),
    size: int = Query(10, ge=1, le=100, description="每页条数"),
    db: Session = Depends(get_db),
):
    stmt = select(Todo).where(Todo.is_deleted.is_(False))
    if status is not None:
        stmt = stmt.where(Todo.status == status)
    if keyword:
        like = f"%{keyword.strip()}%"
        stmt = stmt.where(or_(Todo.title.like(like), Todo.description.like(like)))
    if tag:
        stmt = stmt.where(Todo.tag == tag.strip())

    total = db.scalar(select(func.count()).select_from(stmt.subquery())) or 0

    rows = (
        db.execute(
            stmt.order_by(Todo.created_at.desc(), Todo.id.desc())
            .offset((page - 1) * size)
            .limit(size)
        )
        .scalars()
        .all()
    )
    data = {
        "items": [_to_out(t) for t in rows],
        "total": total,
        "page": page,
        "size": size,
        "pages": math.ceil(total / size) if total else 0,
    }
    return ok(data)


# --------------------------------------------------------------------------
# 改 / 删（全部操作，静态路由，须注册在 /{todo_id} 之前）
# --------------------------------------------------------------------------
@router.put("/all/complete", summary="将所有待办事项设为已完成")
def complete_all(db: Session = Depends(get_db)):
    result = db.execute(
        update(Todo)
        .where(Todo.is_deleted.is_(False), Todo.status == "pending")
        .values(status="completed", updated_at=datetime.now())
    )
    db.commit()
    return ok({"updated": result.rowcount}, f"已将 {result.rowcount} 条待办设为已完成")


@router.put("/all/pending", summary="将所有已完成事项设为待办")
def pending_all(db: Session = Depends(get_db)):
    result = db.execute(
        update(Todo)
        .where(Todo.is_deleted.is_(False), Todo.status == "completed")
        .values(status="pending", updated_at=datetime.now())
    )
    db.commit()
    return ok({"updated": result.rowcount}, f"已将 {result.rowcount} 条已完成设为待办")


@router.delete("/all", summary="逻辑删除所有事项")
def delete_all(db: Session = Depends(get_db)):
    result = db.execute(
        update(Todo)
        .where(Todo.is_deleted.is_(False))
        .values(is_deleted=True, updated_at=datetime.now())
    )
    db.commit()
    return ok({"deleted": result.rowcount}, f"已逻辑删除 {result.rowcount} 条事项")


@router.delete("/all/completed", summary="逻辑删除所有已完成事项")
def delete_all_completed(db: Session = Depends(get_db)):
    result = db.execute(
        update(Todo)
        .where(Todo.is_deleted.is_(False), Todo.status == "completed")
        .values(is_deleted=True, updated_at=datetime.now())
    )
    db.commit()
    return ok({"deleted": result.rowcount}, f"已逻辑删除 {result.rowcount} 条已完成事项")


@router.delete("/all/pending", summary="逻辑删除所有待办事项")
def delete_all_pending(db: Session = Depends(get_db)):
    result = db.execute(
        update(Todo)
        .where(Todo.is_deleted.is_(False), Todo.status == "pending")
        .values(is_deleted=True, updated_at=datetime.now())
    )
    db.commit()
    return ok({"deleted": result.rowcount}, f"已逻辑删除 {result.rowcount} 条待办事项")


# --------------------------------------------------------------------------
# 查 / 改 / 删（单条，通过 id，动态路由）
# --------------------------------------------------------------------------
@router.get("/{todo_id}", summary="通过 id 查询一条事项")
def get_todo(todo_id: int, db: Session = Depends(get_db)):
    return ok(_to_out(_get_todo_or_404(todo_id, db)))


@router.put("/{todo_id}/complete", summary="将一条待办事项设为已完成")
def complete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = _get_todo_or_404(todo_id, db)
    todo.status = "completed"
    db.commit()
    db.refresh(todo)
    return ok(_to_out(todo), "已设为已完成")


@router.put("/{todo_id}/pending", summary="将一条已完成事项设为待办")
def pending_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = _get_todo_or_404(todo_id, db)
    todo.status = "pending"
    db.commit()
    db.refresh(todo)
    return ok(_to_out(todo), "已设为待办")


@router.put("/{todo_id}/tag", summary="为事项打上或修改标签")
def set_tag(todo_id: int, payload: TodoTagUpdate, db: Session = Depends(get_db)):
    todo = _get_todo_or_404(todo_id, db)
    todo.tag = (payload.tag.strip() or None) if payload.tag else None
    db.commit()
    db.refresh(todo)
    return ok(_to_out(todo), "标签已更新")


@router.delete("/{todo_id}", summary="通过 id 逻辑删除一条事项")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = _get_todo_or_404(todo_id, db)
    todo.is_deleted = True
    db.commit()
    return ok({"deleted": 1, "id": todo_id}, "删除成功")
