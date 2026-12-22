import os
from pathlib import Path

from alembic import context
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine

from backend.db.models import Base

load_dotenv(Path(context.config.config_file_name).resolve().parents[1] / ".env")


def database_url() -> str | URL:
    if url := os.getenv("DATABASE_URL"):
        return url
    return URL.create(
        "mysql+pymysql",
        username=os.environ["MARIADB_USER"],
        password=os.environ["MARIADB_PASSWORD"],
        host=os.getenv("DB_HOST", "127.0.0.1"),
        port=int(os.getenv("DB_PORT", "3306")),
        database=os.environ["MARIADB_DATABASE"],
        query={"charset": "utf8mb4"},
    )


if context.is_offline_mode():
    context.configure(url=database_url(), target_metadata=Base.metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()
else:
    with create_engine(database_url()).connect() as connection:
        context.configure(connection=connection, target_metadata=Base.metadata)
        with context.begin_transaction():
            context.run_migrations()
