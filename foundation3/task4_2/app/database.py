"""数据库连接与会话管理。

使用 SQLite（文件存放于项目根目录），避免对外部数据库服务的依赖，
保证所有数据只落在当前项目文件夹内。
"""

from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# 项目根目录（task4_2），数据库文件就放在这里
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "todo.db"
DATABASE_URL = f"sqlite:///{DB_PATH.as_posix()}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # FastAPI 多线程访问 SQLite 所需
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    """所有 ORM 模型的基类。"""


def get_db():
    """FastAPI 依赖：为每个请求提供独立的数据库会话。"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
