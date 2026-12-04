
import pytest

from fastapi.testclient import TestClient
from sqlmodel import Session, create_engine

from main import app
from src.database import model
from src.database.conn import get_session


@pytest.fixture
def client(tmp_path, monkeypatch):

    banco_teste = tmp_path / "teste.db"

    engine_teste = create_engine(
        f"sqlite:///{banco_teste}",
        connect_args={"check_same_thread": False}
    )

    monkeypatch.setattr(
        model,
        "engine",
        engine_teste
    )

    def get_session_override():

        with Session(engine_teste) as session:
            yield session

    app.dependency_overrides[get_session] = (
        get_session_override
    )

    try:
        with TestClient(app) as client:
            yield client

    finally:
        app.dependency_overrides.clear()
        engine_teste.dispose()
