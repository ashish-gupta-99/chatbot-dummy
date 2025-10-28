"""Pydantic models for structured data throughout the application."""

from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    """Represents a single chat message."""

    role: str = Field(..., description="Role: 'user' or 'assistant'")
    content: str = Field(..., description="Message content")


class ChatRequest(BaseModel):
    """Request model for chat endpoint."""

    prompt: str = Field(..., min_length=1, description="User's input prompt")
    session_id: str | None = Field(default=None, description="Optional session ID for history")


class PDFMetadata(BaseModel):
    """Metadata extracted from a PDF document."""

    filename: str = Field(..., description="Original filename")
    num_pages: int = Field(..., ge=1, description="Number of pages")
    size_bytes: int = Field(..., ge=0, description="File size in bytes")
    text_length: int = Field(..., ge=0, description="Extracted text character count")


class UploadResponse(BaseModel):
    """Response after successful PDF upload."""

    success: bool = Field(..., description="Whether upload succeeded")
    message: str = Field(..., description="Status message")
    metadata: PDFMetadata | None = Field(default=None, description="Document metadata")


class StatusUpdate(BaseModel):
    """Agent status update for UI."""

    status: str = Field(..., description="Current status: analyzing, searching, generating, done")
    message: str = Field(..., description="Human-readable status message")
