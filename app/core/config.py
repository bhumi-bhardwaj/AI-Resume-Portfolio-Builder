"""
Application Configuration
"""
import os
from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()

class Settings(BaseSettings):
    APP_NAME: str = "AI Resume & Portfolio Builder"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    SECRET_KEY: str = "dev-secret-key-change-in-production"

    # AI Keys
    GOOGLE_API_KEY: str = ""
    OPENAI_API_KEY: str = ""

    # DB
    MONGODB_URL: str = "mongodb://localhost:27017"
    DATABASE_NAME: str = "ai_resume_builder"

    class Config:
        env_file = ".env"
        extra = "allow"

settings = Settings()
