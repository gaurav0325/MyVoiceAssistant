from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application configuration settings"""

    # API Configuration
    api_key: str = "default-api-key-change-me"
    secret_key: str = "default-secret-key-change-me"

    # Storage Configuration
    storage_type: str = "local"  # Options: local, s3, deta
    storage_path: str = "./storage"

    # AWS S3 Configuration
    aws_access_key_id: Optional[str] = None
    aws_secret_access_key: Optional[str] = None
    aws_region: str = "us-east-1"
    s3_bucket_name: Optional[str] = None

    # Deta Configuration
    deta_project_key: Optional[str] = None

    # YouTube API Configuration
    youtube_api_key: Optional[str] = None

    # Application Settings
    app_name: str = "AI Assistant Bridge"
    app_version: str = "1.0.0"
    debug: bool = False
    host: str = "0.0.0.0"
    port: int = 8000

    # CORS Settings
    allowed_origins: str = "*"

    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()

# Ensure storage directory exists
if settings.storage_type == "local":
    os.makedirs(settings.storage_path, exist_ok=True)
    os.makedirs(os.path.join(settings.storage_path, "documents"), exist_ok=True)
    os.makedirs(os.path.join(settings.storage_path, "temp"), exist_ok=True)
