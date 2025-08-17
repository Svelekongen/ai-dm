# aidm/storage.py
from sqlmodel import SQLModel, create_engine, Session
from pathlib import Path


def get_engine(db_path="ai_dm.sqlite"):
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    engine = create_engine(f"sqlite:///{db_path}", echo=False)
    SQLModel.metadata.create_all(engine)
    return engine


def get_session(engine):
    return Session(engine)
