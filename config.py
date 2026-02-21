from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # Project settings
    PROJECT_NAME: str = "LLMs Gateway"
    PROJECT_DESCRIPTION: str = "A gateway API for managing multiple LLM services"
    VERSION: str = "0.1.0"
    
    # Server settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = True
    
    # CORS settings
    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8000"]
    
    # API settings
    API_PREFIX: str = "/api/v1"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()