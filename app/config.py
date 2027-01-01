from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """App settings, read from environment variables or a local .env file."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    github_app_id: int
    github_private_key_path: Path
    github_webhook_secret: SecretStr


def get_settings() -> Settings:
    # Values come from the environment, so mypy can't see them being passed in.
    return Settings()  # type: ignore[call-arg]
