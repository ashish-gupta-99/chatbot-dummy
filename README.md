# RAG Chatbot# RAG Chatbot with FastAPI, Agno, and NiceGUI



A Retrieval-Augmented Generation (RAG) chatbot built with FastAPI, Agno, and NiceGUI that allows users to upload PDF documents and ask questions about their content.A production-ready document Q&A chatbot with streaming responses, PDF upload support, and async status tracking.



## Features## Features



- 📄 **PDF Upload**: Upload PDF documents for analysis- **Token-by-token streaming** responses via FastAPI

- 💬 **Interactive Chat**: Ask questions about uploaded documents- **PDF document upload** with parsing and knowledge integration

- 🔄 **Streaming Responses**: Real-time response streaming- **Async status signals** (Analyzing → Searching → Generating)

- 🎨 **Modern UI**: Clean, dark-mode interface built with NiceGUI- **Session management** using Agno's built-in capabilities

- 🤖 **OpenAI Integration**: Powered by GPT-4o-mini via Agno framework- **Comprehensive testing** with pytest, pytest-check, and real integration tests

- **Type-safe** using Python 3.13+ modern typing and Pydantic models

## Prerequisites- **Production-ready** with Docker, logging, error handling, and validation



- **Python 3.13** or higher## Architecture

- **OpenAI API Key** (get one from [OpenAI Platform](https://platform.openai.com/api-keys))

### Design Philosophy

## Installation

This project follows a **minimal abstraction** principle:

### 1. Clone or Download the Project- **Leverage library features**: Agno handles agent orchestration and session management; FastAPI manages async streaming; Pydantic validates all data structures

- **Clear separation**: Backend (FastAPI), Agent (Agno), Parsing (pypdf), UI (NiceGUI) are cleanly separated

```bash- **No reinvention**: We use built-in capabilities wherever possible

cd /path/to/chatbot-py

```### Component Overview



### 2. Create a Virtual Environment```

┌─────────────┐     HTTP/WebSocket     ┌──────────────┐

**Windows:**│  NiceGUI UI │ ◄──────────────────── │ FastAPI      │

```bash│  (Port 8080)│                        │ Backend      │

python -m venv venv└─────────────┘                        │ (Port 8000)  │

venv\Scripts\activate                                       └──────┬───────┘

```                                              │

                                       ┌──────▼───────┐

**Linux/macOS:**                                       │ Agno Agent   │

```bash                                       │ + Knowledge  │

python3 -m venv venv                                       └──────┬───────┘

source venv/bin/activate                                              │

```                                       ┌──────▼───────┐

                                       │ OpenAI API   │

### 3. Install Dependencies                                       └──────────────┘

```

```bash

pip install -r requirements.txt### Key Abstractions

```

1. **ChatAgent** (`agent/chat_agent.py`): Thin wrapper around Agno's Agent

This will install:   - **Why**: Centralize knowledge base management and context building

- FastAPI (backend framework)   - **What it doesn't do**: Session management (Agno handles this), response generation (Agno handles this)

- Uvicorn (ASGI server)

- Agno (AI agent framework)2. **PDFParser** (`parsing/pdf_parser.py`): Validates and extracts text from PDFs

- OpenAI (GPT integration)   - **Why**: Encapsulate validation logic (size, format, content) in one place

- NiceGUI (UI framework)   - **Trade-off**: Uses pypdf instead of more advanced parsers for simplicity

- Requests (HTTP client)

- PyPDF (PDF parsing)3. **Pydantic Models** (`backend/models.py`): All data structures are strongly typed

- Pydantic (data validation)   - **Why**: Runtime validation, IDE support, no raw dicts

- python-dotenv (environment variables)   - **Benefit**: Catches errors early, self-documenting API



### 4. Configure Environment Variables## Setup



Create a `.env` file in the project root:### Prerequisites



```bash- Python 3.13+

cp .env.example .env- OpenAI API key

```

### Installation

Edit `.env` and add your OpenAI API key:

1. **Clone the repository**

```env   ```bash

# OpenAI Configuration   git clone <repository-url>

OPENAI_API_KEY=sk-your-api-key-here   cd chatbot-py

   ```

# Backend Configuration

BACKEND_URL=http://localhost:80002. **Create virtual environment**

   ```bash

# PDF Processing   python -m venv venv

MAX_PDF_SIZE_MB=10   source venv/bin/activate  # On Windows: venv\Scripts\activate

```   ```



## Running the Application3. **Install dependencies**

   ```bash

### Option 1: Run Both Services Separately (Recommended for Development)   pip install -e .

   pip install -e ".[dev]"  # For development and testing

**Terminal 1 - Start Backend:**   ```

```bash

# Activate virtual environment first4. **Configure environment**

python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000   ```bash

```   cp .env.example .env

   # Edit .env and add your OPENAI_API_KEY

**Terminal 2 - Start UI:**   ```

```bash

# Activate virtual environment first### Running the Application

python ui/app.py

```**Option 1: Run backend and UI separately (recommended for development)**



The application will be available at:Terminal 1 - Backend:

- **UI**: http://localhost:8080```bash

- **Backend API**: http://localhost:8000python -m uvicorn backend.main:app --reload --port 8000

- **API Docs**: http://localhost:8000/docs```



### Option 2: Quick Start ScriptTerminal 2 - UI:

```bash

You can also create a simple start script:python ui/app.py

```

**Windows (`start.bat`):**

```batchAccess the UI at: `http://localhost:8080`

@echo off

start cmd /k "venv\Scripts\activate && python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000"**Option 2: Docker**

timeout /t 3

start cmd /k "venv\Scripts\activate && python ui/app.py"```bash

```docker build -t rag-chatbot .

docker run -p 8000:8000 --env-file .env rag-chatbot

**Linux/macOS (`start.sh`):**```

```bash

#!/bin/bashThen run the UI separately or access the API directly.

source venv/bin/activate

python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000 &## Testing

sleep 3

python ui/app.py### Run All Tests

``````bash

pytest

## Usage```



1. **Start the Application** using one of the methods above### Run Unit Tests Only

2. **Open Your Browser** to http://localhost:8080```bash

3. **Upload a PDF**: Click "Upload PDF" and select your documentpytest tests/unit/

4. **Wait for Processing**: The system will extract text from your PDF```

5. **Ask Questions**: Type your question in the input field and press Enter or click Send

6. **View Responses**: The AI will answer based on the document content### Run Integration Tests Only

```bash

## Project Structurepytest tests/integration/

```

```

chatbot-py/### Run with Coverage

├── agent/               # AI agent logic```bash

│   └── chat_agent.py   # Agno agent with streamingpytest --cov=backend --cov=agent --cov=parsing

├── backend/            # FastAPI backend```

│   ├── main.py        # API endpoints

│   ├── config.py      # Configuration### Test Structure

│   └── models.py      # Pydantic models

├── parsing/           # PDF processing- **Unit tests** (`tests/unit/`): Test individual components in isolation

│   └── pdf_parser.py  # PDF text extraction  - `test_config.py`: Configuration validation

├── ui/                # NiceGUI frontend  - `test_models.py`: Pydantic model validation

│   └── app.py         # Web interface  - `test_pdf_parser.py`: PDF parsing with real sample files

├── tests/             # Unit tests  - `test_agent.py`: Agent initialization and knowledge management

├── .env               # Environment variables (create this)

├── .env.example       # Example environment file- **Integration tests** (`tests/integration/`): Test complete flows without mocks

├── requirements.txt   # Python dependencies  - `test_backend_integration.py`: Upload → Parse → Query end-to-end

├── pyproject.toml     # Project metadata

└── README.md          # This fileAll tests use:

```- `pytest_check` for soft assertions that report all failures

- `pytest.raises` for expected exceptions

## API Endpoints- Real sample PDFs in `tests/data/`

- No hidden try/except blocks

### Health Check

```bash## Cursor Configuration

GET /health

```This project was developed with **Cursor IDE** using the following configuration:



### Upload PDF### MCP Servers

```bash

POST /uploadAdded Model Context Protocol servers for library documentation:

Content-Type: multipart/form-data

```json

Response:{

{  "mcpServers": {

  "success": true,    "agno-docs": {

  "message": "Successfully uploaded and parsed example.pdf",      "command": "mcp-server-fetch",

  "metadata": {      "args": ["https://docs.agno.com"]

    "filename": "example.pdf",    },

    "num_pages": 10,    "fastapi-docs": {

    "size_bytes": 102400,      "command": "mcp-server-fetch",

    "text_length": 5000      "args": ["https://fastapi.tiangolo.com"]

  }    },

}    "nicegui-docs": {

```      "command": "mcp-server-fetch",

      "args": ["https://nicegui.io/documentation"]

### Stream Chat    }

```bash  }

POST /stream}

Content-Type: application/json```



Body:### Linters and Formatters

{

  "prompt": "What is this document about?",Configured in `pyproject.toml`:

  "session_id": "optional-session-id"- **Ruff**: Fast linting with modern Python rules (E, F, I, N, W, UP)

}- **Black**: Code formatting (100 char line length)

- **mypy**: Strict type checking

Response: text/plain (streaming)

```Enable in Cursor:

1. Settings → Extensions → Install Python extension

### Check Knowledge Base2. Settings → Python → Linting → Enable Ruff

```bash3. Settings → Python → Formatting → Provider: Black

GET /knowledge/status4. Settings → Python → Type Checking → Mode: strict



Response:Errors surface inline in the editor with red squiggles and the Problems panel.

{

  "document_count": 1,### .cursorrules

  "documents": ["example.pdf"]

}Created `.cursorrules` file (project root) with:

```

```

### Clear Knowledge Base# RAG Chatbot Project Rules

```bash

DELETE /knowledge## Code Style

- Use Python 3.13+ modern typing: list[str], dict[str, int], str | None

Response:- No old-style typing: List, Dict, Optional, Union

{- All data structures must use Pydantic models

  "status": "cleared",- Prefer async/await for I/O operations

  "message": "All documents removed from knowledge base"

}## Architecture

```- Leverage Agno features: don't reimplement session/history

- Keep abstractions minimal: only wrap when necessary

## Testing the Backend- Use FastAPI streaming with StreamingResponse

- Validate all inputs with Pydantic

You can test the backend directly with curl:

## Testing

```bash- Use pytest with pytest_check for assertions

# Check health- Use pytest.raises for expected errors

curl http://localhost:8000/health- No mocks in integration tests

- Real sample files in tests/data/

# Check knowledge base status- Tests should fail loudly, never hide errors

curl http://localhost:8000/knowledge/status

## What Helped Most

# Test streaming (after uploading a PDF via UI)

curl -X POST http://localhost:8000/stream \1. **Documentation MCP servers**: Instant access to Agno/FastAPI/NiceGUI docs without leaving the editor

  -H "Content-Type: application/json" \2. **Ruff integration**: Immediate feedback on code quality and modern Python patterns

  -d '{"prompt": "Summarize the document", "session_id": "test-123"}' \3. **Type checking**: mypy caught type mismatches before runtime

  --no-buffer4. **Cursor's agent mode**: Explained async patterns and streaming implementation

``````



## Troubleshooting### What Actually Helped



### Backend Not Starting1. **MCP servers**: Having library docs in context eliminated constant browser switching

- Check if port 8000 is already in use2. **Inline linting**: Ruff catching deprecated typing patterns instantly

- Verify your OpenAI API key is set in `.env`3. **Type hints**: mypy + Cursor autocomplete made refactoring safe

- Make sure virtual environment is activated4. **Agent suggestions**: Cursor suggested proper async/await patterns for streaming

- Check Python version: `python --version` (should be 3.13+)

## API Documentation

### UI Not Connecting to Backend

- Ensure backend is running on port 8000### Endpoints

- Check `BACKEND_URL` in `.env` file

- Verify firewall isn't blocking localhost connections#### `GET /health`

Health check endpoint.

### PDF Upload Fails

- Check PDF file size (default limit: 10MB)**Response:**

- Ensure PDF contains extractable text (not just images)```json

- Check backend terminal for error messages{"status": "healthy"}

```

### Empty or Error Responses

- Verify OpenAI API key is valid and has credits#### `POST /stream`

- Check backend logs for errorsStream agent response token by token.

- Make sure you've uploaded a PDF before asking questions

**Request:**

### Module Not Found Errors```json

```bash{

# Reinstall dependencies  "prompt": "What is in the document?",

pip install -r requirements.txt --force-reinstall  "session_id": "optional-session-id"

```}

```

## Environment Variables Reference

**Response:** `text/plain` stream of tokens

| Variable | Description | Default |

|----------|-------------|---------|#### `POST /upload`

| `OPENAI_API_KEY` | Your OpenAI API key | Required |Upload and parse a PDF document.

| `BACKEND_URL` | Backend API URL | `http://localhost:8000` |

| `MAX_PDF_SIZE_MB` | Maximum PDF size in MB | `10` |**Request:** Multipart form with `file` field containing PDF



## Development**Response:**

```json

### Running Tests{

```bash  "success": true,

pytest tests/  "message": "Successfully uploaded and parsed document.pdf",

```  "metadata": {

    "filename": "document.pdf",

### Code Formatting    "num_pages": 10,

```bash    "size_bytes": 51200,

black .    "text_length": 5000

ruff check .  }

```}

```

### Type Checking

```bash**Error Codes:**

mypy .- `400`: Invalid file (not PDF, empty, oversized, corrupt)

```- `500`: Processing error



## Technologies Used#### `DELETE /knowledge`

Clear all documents from knowledge base.

- **FastAPI**: Modern, fast web framework for building APIs

- **Uvicorn**: ASGI server for running FastAPI**Response:**

- **Agno**: Framework for building AI agents```json

- **OpenAI GPT-4o-mini**: Language model for generating responses{

- **NiceGUI**: Python-based web UI framework  "status": "cleared",

- **PyPDF**: PDF text extraction library  "message": "All documents removed from knowledge base"

- **Pydantic**: Data validation using Python type annotations}

- **Requests**: HTTP library for making API calls```



## License### Interactive API Docs



This project is licensed under the MIT License - see the LICENSE file for details.When running locally, access:

- Swagger UI: `http://localhost:8000/docs`

## Support- ReDoc: `http://localhost:8000/redoc`



For issues or questions:## AWS Deployment

1. Check the Troubleshooting section above

2. Review backend logs in the terminal### Architecture

3. Verify all environment variables are set correctly

```

## Notes┌─────────────┐

│ CloudFront  │  (Optional: CDN for static assets)

- The chatbot maintains conversation history per session└──────┬──────┘

- Multiple PDFs can be uploaded and will all be searchable       │

- The knowledge base persists until the backend is restarted┌──────▼──────┐

- Responses are generated based on document content + GPT-4o-mini capabilities│   ALB       │  (Application Load Balancer)

└──────┬──────┘
       │
┌──────▼──────┐
│   ECS       │  (Fargate tasks running Docker container)
│  (Fargate)  │
└──────┬──────┘
       │
┌──────▼──────┐
│ Secrets     │  (OPENAI_API_KEY stored securely)
│ Manager     │
└─────────────┘
```

### Deployment Steps

1. **Push Docker image to ECR**
   ```bash
   aws ecr create-repository --repository-name rag-chatbot
   docker build -t rag-chatbot .
   docker tag rag-chatbot:latest <account>.dkr.ecr.<region>.amazonaws.com/rag-chatbot:latest
   aws ecr get-login-password | docker login --username AWS --password-stdin <account>.dkr.ecr.<region>.amazonaws.com
   docker push <account>.dkr.ecr.<region>.amazonaws.com/rag-chatbot:latest
   ```

2. **Store secrets in Secrets Manager**
   ```bash
   aws secretsmanager create-secret \
     --name rag-chatbot-openai-key \
     --secret-string '{"OPENAI_API_KEY":"sk-..."}'
   ```

3. **Create ECS task definition** (see `aws/task-definition.json`)

4. **Create ECS service with ALB**

5. **Configure health checks** pointing to `/health`

### Best Practices Applied

- **Secrets**: API keys in Secrets Manager, not hardcoded
- **Logging**: CloudWatch logs from containers
- **Health checks**: `/health` endpoint for ALB target health
- **Scaling**: Auto-scaling based on CPU/memory
- **Security**: Task IAM role with minimal permissions
- **Networking**: Private subnets for tasks, public for ALB

### Cost Optimization

- Use Fargate Spot for non-critical workloads
- Set appropriate task CPU/memory limits (0.25 vCPU, 512 MB for this app)
- Enable ALB access logs only in production

## Trade-offs and Limitations

### Current Implementation

1. **In-memory knowledge base**
   - **Trade-off**: Simple and fast, but doesn't persist across restarts
   - **Next step**: Add vector database (Pinecone, Weaviate) for persistent, semantic search

2. **Context window limits**
   - **Trade-off**: Truncate documents to 5000 chars to avoid token limits
   - **Next step**: Implement chunking with embeddings for large documents

3. **Single PDF format**
   - **Trade-off**: Simplified scope, but only supports PDF
   - **Next step**: Add DOCX, TXT, Markdown parsers

4. **No authentication**
   - **Trade-off**: Simplified for demo
   - **Next step**: Add JWT auth with user sessions

5. **Synchronous PDF upload**
   - **Trade-off**: Simple implementation, but blocks during parsing
   - **Next step**: Background task queue (Celery) for large files

### Testing Limitations

- Integration tests require OpenAI API key (skipped in CI without it)
- No E2E browser tests for NiceGUI (manual testing required)
- Performance tests not included (would add locust for load testing)

## What to Add Next

**High Priority:**
1. Vector database integration for semantic search
2. Document chunking for large PDFs
3. User authentication and session persistence
4. Background job queue for uploads

**Medium Priority:**
5. Support for DOCX, TXT, Markdown
6. Rate limiting on API endpoints
7. Monitoring and observability (Prometheus metrics)
8. Caching layer (Redis) for frequent queries

**Low Priority:**
9. Multi-user chat rooms
10. Export chat history
11. Advanced UI features (file preview, syntax highlighting)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes with tests
4. Run `ruff check .` and `black .`
5. Run `mypy .`
6. Run `pytest`
7. Submit a pull request

## License

MIT License - See LICENSE file for details
