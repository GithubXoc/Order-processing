from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_url: str

    model_config = SettingsConfigDict(
        env_file=f".env",
        env_file_encoding="utf-8",
        extra="ignore",  # Ignores extra variables in .env not defined here
    )


@lru_cache()
def get_settings() -> Settings:
    return Settings()
