from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[3] / ".env",
        env_file_encoding="utf-8",
        env_ignore_empty=True,
        extra="ignore",
        hide_input_in_errors=True,
    )

    backend_host: str = Field(default="127.0.0.1", min_length=1)
    backend_port: int = Field(default=8000, ge=1, le=65535)
    backend_cors_origins: list[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]

    db_host: str = Field(default="127.0.0.1", min_length=1)
    db_port: int = Field(default=3306, ge=1, le=65535)
    mariadb_database: str
    mariadb_user: str
    mariadb_password: SecretStr

    @property
    def sqlalchemy_url(self) -> URL:
        return URL.create(
            "mysql+pymysql",
            username=self.mariadb_user,
            password=self.mariadb_password.get_secret_value(),
            host=self.db_host,
            port=self.db_port,
            database=self.mariadb_database,
        )


settings = Settings()
