"""Smoke test — verifies the project is installed and config loads correctly."""

import os

import pytest


def test_package_imports():
    """Verify the package is importable after `pip install -e .`"""
    import agentic_rag

    assert hasattr(agentic_rag, "__version__")
    assert agentic_rag.__version__ == "0.1.0"


def test_config_loads_with_env_vars(monkeypatch):
    """Verify Settings can be instantiated when env vars are set.

    Uses monkeypatch to inject a fake API key — no real secrets needed.
    """
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key-not-real")

    # Import fresh to pick up the monkeypatched env
    from agentic_rag.config import Settings

    config = Settings()
    assert config.google_api_key == "test-key-not-real"
    assert config.generation_model == "gemini-2.0-flash"
    assert config.embedding_model == "gemini-embedding-001"


def test_config_fails_without_api_key(monkeypatch):
    """Verify Settings raises an error if required vars are missing.

    This is the 'fail fast' behavior we want — catch config errors
    at startup, not at runtime.
    """
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)

    from agentic_rag.config import Settings

    # Override env_file so pydantic-settings can't read the key from .env
    with pytest.raises(Exception):
        Settings(_env_file=None)
