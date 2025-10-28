"""FastAPI backend with streaming endpoints."""
from typing import AsyncIterator

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

from agent.chat_agent import ChatAgent
from backend.config import settings
from backend.models import ChatRequest, UploadResponse
from parsing.pdf_parser import PDFParser



app = FastAPI(title="RAG Chatbot API", version="0.1.0", debug=True)

# Enable CORS for NiceGUI frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global instances
chat_agent = ChatAgent()
pdf_parser = PDFParser(max_size_mb=settings.max_pdf_size_mb)


@app.get("/health")
def health_check() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/stream")
async def stream_chat(request: ChatRequest):
    """
    Stream agent response token by token.
    
    Args:
        request: ChatRequest with prompt and optional session_id
        
    Returns:
        StreamingResponse with text/plain media type
    """
    
    async def token_generator() -> AsyncIterator[str]:
        """Generate tokens from agent response."""
        try:
            response_gen = chat_agent.stream_response(request.prompt, request.session_id)
            async for token in response_gen:
                yield token
        except Exception as e:
            yield f"\n\n[Error: {str(e)}]"
    
    return StreamingResponse(token_generator(), media_type="text/plain")


@app.post("/upload", response_model=UploadResponse)
async def upload_pdf(file: UploadFile = File(...)) -> UploadResponse:
    """
    Upload and parse a PDF document.
    
    Args:
        file: Uploaded PDF file
        
    Returns:
        UploadResponse with metadata and status
        
    Raises:
        HTTPException: If validation or parsing fails
    """
    
    # Validate file type
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
    
    try:
        # Read file content
        content = await file.read()
        
        # Parse PDF
        result = pdf_parser.parse(content, file.filename)
        
        # Add to agent's knowledge base
        chat_agent.add_document(result.metadata.filename, result.text)
                
        return UploadResponse(
            success=True,
            message=f"Successfully uploaded and parsed {file.filename}",
            metadata=result.metadata,
        )
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process PDF: {str(e)}")


@app.delete("/knowledge")
def clear_knowledge() -> dict[str, str]:
    """Clear all documents from knowledge base."""
    chat_agent.clear_knowledge()
    return {"status": "cleared", "message": "All documents removed from knowledge base"}


@app.get("/knowledge/status")
def knowledge_status() -> dict[str, any]: # type: ignore
    """Get current knowledge base status."""
    return {
        "document_count": len(chat_agent.knowledge_base),
        "documents": list(chat_agent.knowledge_base.keys()),
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )
