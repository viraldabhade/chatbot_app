from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """All configuration comes from environment variables (or a .env file)."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    app_name: str = "DocMind"
    # Comma-separated list of API keys that may call this service.
    api_keys: str = "dev-key"
    # "local" = files on disk (development), "aws" = S3 + DynamoDB.
    storage_backend: str = "local"
    local_data_dir: str = "./data"
    aws_region: str = "us-east-1"
    s3_bucket: str = ""
    dynamodb_table: str = "docmind-documents"
    # Free LLM providers. Model names change often: check the provider docs.
    groq_api_key: str = ""
    groq_model: str = "llama-3.3-70b-versatile"
    gemini_api_key: str = ""
    gemini_model: str = "gemini-flash-latest"
    llm_provider_order: str = "groq,gemini"
    llm_timeout_seconds: float = 40.0
    # Guard rails that keep you inside the free quotas.
    max_upload_mb: int = 10
    max_context_chars: int = 12000
    rate_limit_per_minute: int = 20

    @property
    def api_key_list(self) -> list[str]:
        return [k.strip() for k in self.api_keys.split(",") if k.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()