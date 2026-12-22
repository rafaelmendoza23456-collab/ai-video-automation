from enum import StrEnum
from pathlib import Path

from pydantic import Field, SecretStr, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Environment(StrEnum):
    DEVELOPMENT = "development"
    TEST = "test"
    PRODUCTION = "production"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="AI_VIDEO_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    environment: Environment = Environment.DEVELOPMENT
    data_dir: Path = Path("./data")
    log_level: str = "INFO"
    service_name: str = "ai-video-automation"

    llm_provider: str = "mock"
    tts_provider: str = "mock"
    video_provider: str = "mock"
    storage_provider: str = "local"
    require_external_credentials: bool = False

    llm_api_key: SecretStr | None = None
    tts_api_key: SecretStr | None = None
    database_url: SecretStr | None = None

    worker_timeout_seconds: int = Field(default=120, gt=0, le=3600)
    max_retries: int = Field(default=2, ge=0, le=10)
    max_cost_per_video: float = Field(default=0, ge=0)

    @field_validator("log_level")
    @classmethod
    def validate_log_level(cls, value: str) -> str:
        normalized = value.upper()
        if normalized not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
            raise ValueError("log_level must be DEBUG, INFO, WARNING, ERROR, or CRITICAL")
        return normalized

    @model_validator(mode="after")
    def check_external_credentials(self) -> "Settings":
        if self.environment is Environment.PRODUCTION and self.database_url is None:
            raise ValueError("AI_VIDEO_DATABASE_URL is required in production")
        if self.require_external_credentials:
            missing = []
            if self.llm_provider != "mock" and self.llm_api_key is None:
                missing.append("AI_VIDEO_LLM_API_KEY")
            if self.tts_provider != "mock" and self.tts_api_key is None:
                missing.append("AI_VIDEO_TTS_API_KEY")
            if missing:
                raise ValueError(
                    f"Missing credentials for configured providers: {', '.join(missing)}"
                )
        return self
