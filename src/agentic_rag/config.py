"""Centralized configuration — all settings live here.

Uses pydantic-settings to:
- Load values from .env file automatically
- Validate types at startup (fail fast if something is wrong)
- Provide a single source of truth for every configurable knob

Usage:
    from agentic_rag.config import settings
    print(settings.generation_model)
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",  # Don't crash on unrelated env vars
    )

    # --- LLM ---
    google_api_key: str

    # --- Models ---
    generation_model: str = "gemini-2.0-flash"
    embedding_model: str = "gemini-embedding-001"


# Singleton instance — import this, not the class
settings = Settings()
