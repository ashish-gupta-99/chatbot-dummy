"""Unit tests for Pydantic models."""

import pytest
import pytest_check as check
from pydantic import ValidationError

from backend.models import (
    ChatMessage,
    ChatRequest,
    PDFMetadata,
    StatusUpdate,
    UploadResponse,
)


def test_chat_message_valid() -> None:
    """Test valid ChatMessage creation."""
    msg = ChatMessage(role="user", content="Hello")
    
    check.equal(msg.role, "user")
    check.equal(msg.content, "Hello")


def test_chat_request_valid() -> None:
    """Test valid ChatRequest with and without session_id."""
    req1 = ChatRequest(prompt="Test prompt")
    check.equal(req1.prompt, "Test prompt")
    check.is_none(req1.session_id)
    
    req2 = ChatRequest(prompt="Test", session_id="session-123")
    check.equal(req2.session_id, "session-123")


def test_chat_request_empty_prompt_fails() -> None:
    """Test that empty prompt is rejected."""
    with pytest.raises(ValidationError) as exc_info:
        ChatRequest(prompt="")
    
    check.is_true("prompt" in str(exc_info.value))


def test_pdf_metadata_valid() -> None:
    """Test valid PDFMetadata creation."""
    metadata = PDFMetadata(
        filename="test.pdf",
        num_pages=5,
        size_bytes=1024,
        text_length=500,
    )
    
    check.equal(metadata.filename, "test.pdf")
    check.equal(metadata.num_pages, 5)
    check.equal(metadata.size_bytes, 1024)
    check.equal(metadata.text_length, 500)


def test_pdf_metadata_validates_constraints() -> None:
    """Test that PDFMetadata validates field constraints."""
    # num_pages must be >= 1
    with pytest.raises(ValidationError):
        PDFMetadata(filename="test.pdf", num_pages=0, size_bytes=100, text_length=10)
    
    # size_bytes must be >= 0
    with pytest.raises(ValidationError):
        PDFMetadata(filename="test.pdf", num_pages=1, size_bytes=-1, text_length=10)


def test_upload_response_valid() -> None:
    """Test valid UploadResponse creation."""
    metadata = PDFMetadata(
        filename="doc.pdf", num_pages=3, size_bytes=2048, text_length=300
    )
    response = UploadResponse(
        success=True,
        message="Upload successful",
        metadata=metadata,
    )
    
    check.is_true(response.success)
    check.equal(response.message, "Upload successful")
    check.is_not_none(response.metadata)


def test_status_update_valid() -> None:
    """Test valid StatusUpdate creation."""
    status = StatusUpdate(status="analyzing", message="Analyzing document...")
    
    check.equal(status.status, "analyzing")
    check.equal(status.message, "Analyzing document...")
