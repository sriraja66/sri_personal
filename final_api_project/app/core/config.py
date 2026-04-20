# app/core/config.py
from typing import Optional

from pydantic import BaseSettings
from sqlalchemy.engine import make_url


class Settings(BaseSettings):
    PROJECT_NAME: str = "FastAPI Backend"
    PROJECT_VERSION: str = "1.0.0"
    DATABASE_URL: str = "postgresql+asyncpg://user:password@localhost:5432/database_name"  # Replace with your actual database URL
    SECRET_KEY: str = "YOUR_SECRET_KEY"  # Replace with a strong secret key
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"


settings = Settings()
