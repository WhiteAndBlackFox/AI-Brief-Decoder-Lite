from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

from app.enums import FakeProviderMode, ProviderName


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/briefdecoder"
    provider: ProviderName = ProviderName.fake
    fake_provider_mode: FakeProviderMode = FakeProviderMode.valid
    anthropic_api_key: str | None = None
    openai_api_key: str | None = None
    anthropic_model: str = "claude-sonnet-5"
    openai_model: str = "gpt-4o-mini"


@lru_cache
def get_settings() -> Settings:
    return Settings()
