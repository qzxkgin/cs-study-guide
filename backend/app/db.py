from __future__ import annotations

from pathlib import Path

from sqlmodel import Session, create_engine

DB_PATH = Path(__file__).resolve().parents[1] / "studygui.db"

engine = create_engine(
    f"sqlite:///{DB_PATH.as_posix()}",
    connect_args={"check_same_thread": False},
)


def get_session():
    with Session(engine) as session:
        yield session
