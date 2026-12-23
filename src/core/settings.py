
from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):

    # Application configuration
    app_name: str = "SupplyChain360-AI"
    app_version: str = "0.1.0"

    app_env: Literal[
        "development", "testing", "production"
    ] = "development"

    debug: bool = False

    # Logging configuration
    log_level: Literal[
        "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"
    ] = "INFO"

    # LLM configuration
    openai_api_key: SecretStr | None = None

    # Database configuration
    database_url: SecretStr | None = None
    qdrant_url: str = "http://localhost:6333"
    redis_url: SecretStr = SecretStr("redis://localhost:6379/0")

    # RAG configuration
    chunk_size: int = Field(default=1000, gt=0)
    chunk_overlap: int = Field(default=200, ge=0)
    top_k: int = Field(default=5, gt=0)

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        env_ignore_empty=True,
        case_sensitive=False,
        extra="ignore"
    )

    @model_validator(mode="after")
    def validate_chunk_configuration(self):

        if self.chunk_overlap >= self.chunk_size:
            raise ValueError(
                "Chunk overlap must be smaller than chunk size"
            )

        return self


@lru_cache(maxsize=1)
def get_settings():
    return Settings()
