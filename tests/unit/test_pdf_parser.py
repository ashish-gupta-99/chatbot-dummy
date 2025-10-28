"""Unit tests for PDF parser."""

from pathlib import Path

import pytest
import pytest_check as check

from backend.models import PDFMetadata
from parsing.pdf_parser import PDFParser, ParseResult

# Test data directory
TEST_DATA_DIR = Path(__file__).parent.parent / "data"


def create_sample_pdf() -> bytes:
    """Create a minimal valid PDF for testing."""
    # Minimal PDF with text content
    pdf_content = b"""%PDF-1.4
1 0 obj
<< /Type /Catalog /Pages 2 0 R >>
endobj
2 0 obj
<< /Type /Pages /Kids [3 0 R] /Count 1 >>
endobj
3 0 obj
<< /Type /Page /Parent 2 0 R /Resources 4 0 R /MediaBox [0 0 612 792] /Contents 5 0 R >>
endobj
4 0 obj
<< /Font << /F1 << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> >> >>
endobj
5 0 obj
<< /Length 44 >>
stream
BT
/F1 12 Tf
100 700 Td
(Test PDF Content) Tj
ET
endstream
endobj
xref
0 6
0000000000 65535 f 
0000000009 00000 n 
0000000058 00000 n 
0000000115 00000 n 
0000000229 00000 n 
0000000328 00000 n 
trailer
<< /Size 6 /Root 1 0 R >>
startxref
420
%%EOF
"""
    return pdf_content


def test_parser_initialization() -> None:
    """Test PDFParser initializes with correct limits."""
    parser = PDFParser(max_size_mb=5)
    
    check.equal(parser.max_size_bytes, 5 * 1024 * 1024)


def test_parse_valid_pdf() -> None:
    """Test parsing a valid PDF returns correct structure."""
    parser = PDFParser(max_size_mb=10)
    content = create_sample_pdf()
    
    result = parser.parse(content, "test.pdf")
    
    check.is_instance(result, ParseResult)
    check.is_instance(result.text, str)
    check.is_instance(result.metadata, PDFMetadata)
    check.equal(result.metadata.filename, "test.pdf")
    check.greater(result.metadata.num_pages, 0)
    check.equal(result.metadata.size_bytes, len(content))


def test_parse_empty_file_fails() -> None:
    """Test that empty file is rejected."""
    parser = PDFParser()
    
    with pytest.raises(ValueError, match="empty"):
        parser.parse(b"", "empty.pdf")


def test_parse_oversized_file_fails() -> None:
    """Test that oversized file is rejected."""
    parser = PDFParser(max_size_mb=1)
    large_content = b"x" * (2 * 1024 * 1024)  # 2MB
    
    with pytest.raises(ValueError, match="too large"):
        parser.parse(large_content, "large.pdf")


def test_parse_corrupt_pdf_fails() -> None:
    """Test that corrupt PDF is rejected."""
    parser = PDFParser()
    corrupt_content = b"This is not a PDF file"
    
    with pytest.raises(ValueError, match="Invalid or corrupt"):
        parser.parse(corrupt_content, "corrupt.pdf")


def test_parse_pdf_no_pages_fails() -> None:
    """Test that PDF with no pages is rejected."""
    parser = PDFParser()
    # PDF header only, no pages
    invalid_pdf = b"%PDF-1.4\n%%EOF"
    
    with pytest.raises(ValueError):
        parser.parse(invalid_pdf, "nopage.pdf")


def test_parse_extracts_metadata() -> None:
    """Test that metadata is correctly extracted."""
    parser = PDFParser()
    content = create_sample_pdf()
    
    result = parser.parse(content, "metadata-test.pdf")
    
    check.equal(result.metadata.filename, "metadata-test.pdf")
    check.equal(result.metadata.num_pages, 1)
    check.equal(result.metadata.size_bytes, len(content))
    check.greater(result.metadata.text_length, 0)
    check.is_true("Test PDF Content" in result.text or len(result.text) > 0)
