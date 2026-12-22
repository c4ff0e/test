from collections.abc import Iterator
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import URL, create_engine
from sqlalchemy.orm import Session


@pytest.fixture
def client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[TestClient]:
    # Settings also validates MariaDB credentials on machines without a .env file.
    for key in ("MARIADB_DATABASE", "MARIADB_USER", "MARIADB_PASSWORD"):
        monkeypatch.setenv(key, "test")

    from backend.env import Settings

    url = URL.create("sqlite", database=str(tmp_path / "expenses.db"))
    config = Config(str(Path(__file__).resolve().parents[1] / "alembic.ini"))
    with monkeypatch.context() as migrations:
        migrations.setattr(Settings, "sqlalchemy_url", url)
        command.upgrade(config, "head")

    from backend.api.dependencies.database import get_db
    from backend.db.seed import seed
    from backend.main import app

    engine = create_engine(url)

    def get_test_db() -> Iterator[Session]:
        with Session(engine) as db:
            yield db

    try:
        with Session(engine) as db, db.begin():
            seed(db)
        monkeypatch.setitem(app.dependency_overrides, get_db, get_test_db)
        with TestClient(app) as test_client:
            yield test_client
    finally:
        engine.dispose()
