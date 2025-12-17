from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    """Application configuration settings."""

    # API Keys
    firecrawl_api_key: str = ""
    zhipu_api_key: str = ""  # GLM4 API Key

    # LLM Configuration
    llm_model: str = "glm-4.6"  # GLM4 model name
    llm_api_base: str = "https://open.bigmodel.cn/api/paas/v4/"

    # Database
    database_url: str = "sqlite+aiosqlite:///./learning_agent.db"

    # Cache
    cache_dir: Path = Path("./cache")

    # Server
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = False

    # CORS
    cors_origins: list[str] = ["http://localhost:5173", "http://localhost:3000"]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()

# Ensure cache directory exists
settings.cache_dir.mkdir(parents=True, exist_ok=True)
