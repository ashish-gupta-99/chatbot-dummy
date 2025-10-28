"""Configuration management for the RAG chatbot application."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    openai_api_key: str = Field(default="", description="OpenAI API key for agent LLM")
    max_pdf_size_mb: int = Field(default=10, description="Maximum PDF file size in MB")
    log_level: str = Field(default="INFO", description="Logging level")


settings = Settings()
