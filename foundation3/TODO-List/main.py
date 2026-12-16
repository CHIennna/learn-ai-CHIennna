import sqlite3
from contextlib import asynccontextmanager, contextmanager
from pathlib import Path
from typing import Annotated, Literal

from fastapi import FastAPI, HTTPException, Path as PathParam, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field, StrictBool

ROOT = Path(__file__).resolve().parent
DB = ROOT / "todos.data"
Scope = Literal["all", "done", "pending"]
TodoID = Annotated[int, PathParam(ge=1, le=2**63 - 1)]


@contextmanager
def database():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    try:
        with db:
            yield db
    finally:
        db.close()


@asynccontextmanager
async def lifespan(app: FastAPI):
    with database() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS todos(
            id INTEGER PRIMARY KEY, title TEXT NOT NULL, tag TEXT NOT NULL,
            done INTEGER NOT NULL DEFAULT 0, deleted INTEGER NOT NULL DEFAULT 0)""")
    yield


app = FastAPI(title="一页待办", lifespan=lifespan)
app.mount("/static", StaticFiles(directory=ROOT / "static"))


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class Create(Input):
    title: str = Field(min_length=1, max_length=160)
    tag: str = Field(default="", max_length=24)


class Changes(Input):
    done: StrictBool | None = None
    tag: str | None = Field(default=None, max_length=24)


class Status(Input):
    done: StrictBool


class Todo(BaseModel):
    id: int
    title: str
    tag: str
    done: bool


class Page(BaseModel):
    items: list[Todo]
    total: int
    page: int
    size: int


class Result(BaseModel):
    affected: int


def item(row):
    if row is None:
        raise HTTPException(404, "事项不存在或已删除")
    return Todo(id=row["id"], title=row["title"], tag=row["tag"], done=bool(row["done"]))


def find(db, todo_id):
    return item(db.execute("SELECT * FROM todos WHERE deleted=0 AND id=?", (todo_id,)).fetchone())


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(ROOT / "static/index.html")


@app.post("/api/todos", status_code=201, summary="新增待办事项")
def create(data: Create) -> Todo:
    with database() as db:
        cur = db.execute("INSERT INTO todos(title,tag) VALUES(?,?)", (data.title, data.tag))
        return find(db, cur.lastrowid)


def condition(status):
    return {"all": "deleted=0", "done": "deleted=0 AND done=1",
            "pending": "deleted=0 AND done=0"}[status]


@app.get("/api/todos", summary="按状态、标题关键词和标签分页查询")
def listing(status: Scope = "all", q: str = "", tag: str | None = None,
            page: int = Query(1, ge=1, le=10**9), size: int = Query(10, ge=1, le=100)) -> Page:
    """按编号倒序返回。q 匹配标题子串，tag 精确匹配，多个条件同时生效。"""
    where = condition(status) + " AND instr(lower(title),lower(?))>0"
    args = [q.strip()]
    if tag is not None:
        where += " AND tag=?"
        args.append(tag.strip())
    with database() as db:
        db.execute("BEGIN")
        total = db.execute("SELECT count(*) FROM todos WHERE " + where, args).fetchone()[0]
        rows = db.execute("SELECT * FROM todos WHERE " + where + " ORDER BY id DESC LIMIT ? OFFSET ?",
                          [*args, size, (page - 1) * size])
        return Page(items=[item(row) for row in rows], total=total, page=page, size=size)


@app.patch("/api/todos", summary="全部完成或全部恢复为待办")
def change_all(data: Status) -> Result:
    """作用于所有未删除事项，忽略分页与筛选。done 为 false 时恢复为待办。"""
    with database() as db:
        cur = db.execute("UPDATE todos SET done=? WHERE deleted=0 AND done<>?", (data.done, data.done))
        return Result(affected=cur.rowcount)


@app.delete("/api/todos", summary="按状态批量逻辑删除")
def remove_group(status: Scope) -> Result:
    """done 删除已完成项，pending 删除待办项，all 删除全部。关键词、标签和分页不限制删除范围。"""
    with database() as db:
        cur = db.execute("UPDATE todos SET deleted=1 WHERE " + condition(status))
        return Result(affected=cur.rowcount)


@app.get("/api/todos/{todo_id}", summary="按 ID 查询事项")
def detail(todo_id: TodoID) -> Todo:
    with database() as db:
        return find(db, todo_id)


@app.patch("/api/todos/{todo_id}", summary="按 ID 修改完成状态或标签")
def change(todo_id: TodoID, data: Changes) -> Todo:
    """至少提供 done 或 tag 之一，不能传 null。传入空字符串可清除标签。"""
    fields = data.model_dump(exclude_unset=True)
    if not fields or None in fields.values():
        raise HTTPException(422, "至少提供一个字段，且不可为 null")
    # 字段名仅来自 Changes，值通过占位符传递。
    assignments = ", ".join(f"{key}=?" for key in fields)
    with database() as db:
        db.execute(f"UPDATE todos SET {assignments} WHERE deleted=0 AND id=?", (*fields.values(), todo_id))
        return find(db, todo_id)


@app.delete("/api/todos/{todo_id}", summary="按 ID 逻辑删除事项")
def remove(todo_id: TodoID) -> Result:
    with database() as db:
        cur = db.execute("UPDATE todos SET deleted=1 WHERE deleted=0 AND id=?", (todo_id,))
        if not cur.rowcount:
            raise HTTPException(404, "事项不存在或已删除")
        return Result(affected=1)
