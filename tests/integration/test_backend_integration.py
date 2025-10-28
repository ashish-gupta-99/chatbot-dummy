"""Integration tests for FastAPI backend."""

import pytest
import pytest_check as check
from fastapi.testclient import TestClient

from backend.main import app


@pytest.fixture
def client() -> TestClient:
    """Create a test client for the FastAPI app."""
    return TestClient(app)


def test_health_check(client: TestClient) -> None:
    """Test health check endpoint."""
    response = client.get("/health")
    
    check.equal(response.status_code, 200)
    check.equal(response.json(), {"status": "healthy"})


def test_stream_endpoint_requires_prompt(client: TestClient) -> None:
    """Test that stream endpoint requires a prompt."""
    response = client.post("/stream", json={})
    
    check.equal(response.status_code, 422)  # Validation error


def test_stream_endpoint_returns_chunks(client: TestClient) -> None:
    """Test that streaming endpoint returns multiple chunks."""
    response = client.post(
        "/stream",
        json={"prompt": "Say hello in 3 words"},
    )
    
    check.equal(response.status_code, 200)
    check.equal(response.headers["content-type"], "text/plain; charset=utf-8")
    
    # Collect all chunks
    content = b""
    for chunk in response.iter_bytes():
        content += chunk
    
    # Should receive some content
    check.greater(len(content), 0)
    
    # Content should be text
    text = content.decode("utf-8")
    check.is_instance(text, str)


def test_upload_endpoint_rejects_non_pdf(client: TestClient) -> None:
    """Test that upload endpoint rejects non-PDF files."""
    response = client.post(
        "/upload",
        files={"file": ("test.txt", b"Not a PDF", "text/plain")},
    )
    
    check.equal(response.status_code, 400)
    check.is_true("PDF" in response.json()["detail"])


def test_upload_endpoint_rejects_empty_file(client: TestClient) -> None:
    """Test that upload endpoint rejects empty files."""
    response = client.post(
        "/upload",
        files={"file": ("empty.pdf", b"", "application/pdf")},
    )
    
    check.equal(response.status_code, 400)


def test_upload_parse_query_integration(client: TestClient) -> None:
    """Test complete flow: upload PDF, parse, query about content."""
    # Create a simple PDF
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
<< /Length 50 >>
stream
BT
/F1 12 Tf
100 700 Td
(Important data: 42) Tj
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
426
%%EOF
"""
    
    # Upload PDF
    upload_response = client.post(
        "/upload",
        files={"file": ("data.pdf", pdf_content, "application/pdf")},
    )
    
    check.equal(upload_response.status_code, 200)
    
    result = upload_response.json()
    check.is_true(result["success"])
    check.is_not_none(result["metadata"])
    check.equal(result["metadata"]["filename"], "data.pdf")
    check.equal(result["metadata"]["num_pages"], 1)
    
    # Query about the document
    query_response = client.post(
        "/stream",
        json={"prompt": "What is the important data?"},
    )
    
    check.equal(query_response.status_code, 200)
    
    # Should get a response (actual content depends on LLM)
    content = b"".join(query_response.iter_bytes()).decode("utf-8")
    check.greater(len(content), 0)


def test_clear_knowledge(client: TestClient) -> None:
    """Test clearing knowledge base."""
    response = client.delete("/knowledge")
    
    check.equal(response.status_code, 200)
    check.equal(response.json()["status"], "cleared")
