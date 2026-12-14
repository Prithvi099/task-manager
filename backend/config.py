from pathlib import Path
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / '.env',
        env_file_encoding='utf-8',
        extra='ignore',
        case_sensitive=True,
    )
    APP_NAME: str = 'Task Manager'
    APP_VERSION: str = '1.0.0'
    DEBUG: bool = False
    HOST: str = '127.0.0.1'
    PORT: int = 8000
    DATABASE_URL: str = 'sqlite:///tasks.db'
    API_PREFIX: str = '/api/v1'
    MAX_PAGE_SIZE: int = Field(default=100, ge=1, le=100)


settings = Settings()
