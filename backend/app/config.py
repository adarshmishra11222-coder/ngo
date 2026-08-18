"""
Application configuration using Pydantic settings.
Loads from environment variables and .env file.
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    """
    # Database
    DATABASE_URL: str = "postgresql://nswf_user:nswf_password@localhost:5432/nswf_wikipedia_db"
    
    # Server
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    API_V1_PREFIX: str = "/api/v1"
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # CORS
    CORS_ORIGINS: List[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1:5173",
    ]
    
    # File Storage
    UPLOAD_DIRECTORY: str = "./uploads"
    MAX_FILE_SIZE: int = 52428800  # 50MB
    
    # AI Configuration (Optional)
    OPENAI_API_KEY: str = ""
    LLM_MODEL: str = "gpt-4"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
