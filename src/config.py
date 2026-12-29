from typing import Literal

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # Application settings
    APP_NAME: str = "High Performance Enterprise Automation"
    APP_VERSION: str = "1.0.0"

    ENVIRONMENT: Literal["development", "testing", "production"] = "development"

    # Safe default for production
    DEBUG: bool = False

    # Database configuration
    DATABASE_URL: str = "sqlite+aiosqlite:///./automation.db"

    # Redis configuration
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = Field(default=6379, ge=1, le=65535)

    # Performance configuration
    MAX_WORKERS: int = Field(default=4, ge=1)

    # Environment configuration
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    @model_validator(mode="after")
    def validate_production_settings(self):

        if self.ENVIRONMENT == "production" and self.DEBUG:
            raise ValueError("DEBUG must be False in production")

        return self


settings = Settings()