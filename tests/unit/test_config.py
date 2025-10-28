"""Unit tests for configuration management."""

import os

import pytest
import pytest_check as check
from pydantic import ValidationError

from backend.config import Settings


def test_settings_loads_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test that settings correctly load from environment variables."""
    monkeypatch.setenv("OPENAI_API_KEY", "test-key-123")
    monkeypatch.setenv("MAX_PDF_SIZE_MB", "15")
    monkeypatch.setenv("LOG_LEVEL", "DEBUG")
    
    settings = Settings()
    
    check.equal(settings.openai_api_key, "test-key-123")
    check.equal(settings.max_pdf_size_mb, 15)
    check.equal(settings.log_level, "DEBUG")


def test_settings_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test that settings use correct defaults when not provided."""
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    
    settings = Settings()
    
    check.equal(settings.max_pdf_size_mb, 10)
    check.equal(settings.log_level, "INFO")


def test_settings_requires_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test that OPENAI_API_KEY is required."""
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    
    with pytest.raises(ValidationError) as exc_info:
        Settings()
    
    check.is_true("openai_api_key" in str(exc_info.value))
