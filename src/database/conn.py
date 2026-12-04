from sqlmodel import create_engine, Session
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]

DATABASE_URL = f"sqlite:///{BASE_DIR / 'database.db'}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=True
)


def get_session():
    with Session(engine) as session:
        yield session