"""PDF parsing with validation and metadata extraction."""

import logging
from dataclasses import dataclass

from pypdf import PdfReader

from backend.models import PDFMetadata

logger = logging.getLogger(__name__)


@dataclass
class ParseResult:
    """Result of PDF parsing operation."""

    text: str
    metadata: PDFMetadata


class PDFParser:
    """Parses PDF files with validation and metadata extraction."""

    def __init__(self, max_size_mb: int = 10) -> None:
        """
        Initialize parser with size limits.
        
        Args:
            max_size_mb: Maximum allowed file size in megabytes
        """
        self.max_size_bytes = max_size_mb * 1024 * 1024
        logger.info(f"PDFParser initialized with max size: {max_size_mb}MB")

    def parse(self, content: bytes, filename: str) -> ParseResult:
        """
        Parse PDF content and extract text with metadata.
        
        Args:
            content: Raw PDF file bytes
            filename: Original filename
            
        Returns:
            ParseResult with extracted text and metadata
            
        Raises:
            ValueError: If validation fails (size, format, empty content)
        """
        # Validate file size
        if len(content) > self.max_size_bytes:
            raise ValueError(
                f"File too large: {len(content) / (1024*1024):.2f}MB "
                f"(max: {self.max_size_bytes / (1024*1024):.0f}MB)"
            )
        
        # Validate non-empty
        if len(content) == 0:
            raise ValueError("File is empty")
        
        try:
            # Parse PDF
            from io import BytesIO
            
            pdf_file = BytesIO(content)
            reader = PdfReader(pdf_file)
            
            # Validate PDF has pages
            if len(reader.pages) == 0:
                raise ValueError("PDF has no pages")
            
            # Extract text from all pages
            text_parts: list[str] = []
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)
            
            full_text = "\n\n".join(text_parts)
            
            # Validate non-empty content
            if not full_text.strip():
                raise ValueError("PDF contains no extractable text")
            
            # Create metadata
            metadata = PDFMetadata(
                filename=filename,
                num_pages=len(reader.pages),
                size_bytes=len(content),
                text_length=len(full_text),
            )
            
            logger.info(
                f"Successfully parsed {filename}: "
                f"{metadata.num_pages} pages, {metadata.text_length} chars"
            )
            
            return ParseResult(text=full_text, metadata=metadata)
        
        except Exception as e:
            if isinstance(e, ValueError):
                raise
            logger.error(f"Failed to parse PDF {filename}: {e}")
            raise ValueError(f"Invalid or corrupt PDF file: {str(e)}")
