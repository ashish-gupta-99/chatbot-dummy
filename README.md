# RAG Chatbot with FastAPI, Agno, and NiceGUI# RAG Chatbot with FastAPI, Agno, and NiceGUI



A production-ready document Q&A chatbot with streaming responses, PDF upload support, and async status tracking.A production-ready document Q&A chatbot with streaming responses, PDF upload support, and async status tracking.



## Features## Features



- **Token-by-token streaming** responses via FastAPI- **Token-by-token streaming** responses via FastAPI

- **PDF document upload** with parsing and knowledge integration- **PDF document upload** with parsing and knowledge integration

- **Async status signals** (Analyzing → Searching → Generating)- **Async status signals** (Analyzing → Searching → Generating)

- **Session management** using Agno's built-in capabilities- **Session management** using Agno's built-in capabilities

- **Comprehensive testing** with pytest, pytest-check, and real integration tests- **Comprehensive testing** with pytest, pytest-check, and real integration tests

- **Type-safe** using Python 3.13+ modern typing and Pydantic models- **Type-safe** using Python 3.13+ modern typing and Pydantic models

- **Production-ready** with Docker, logging, error handling, and validation- **Production-ready** with Docker, logging, error handling, and validation



## Prerequisites## Prerequisites



- **Python 3.13** or higher

- **OpenAI API Key** (get one from [OpenAI Platform](https://platform.openai.com/api-keys))

- **Python 3.13** or higher## Architecture

## Architecture

- **OpenAI API Key** (get one from [OpenAI Platform](https://platform.openai.com/api-keys))

### Design Philosophy

### Design Philosophy

This project follows a **minimal abstraction** principle:

## Installation

- **Leverage library features**: Agno handles agent orchestration and session management; FastAPI manages async streaming; Pydantic validates all data structures

- **Clear separation**: Backend (FastAPI), Agent (Agno), Parsing (pypdf), UI (NiceGUI) are cleanly separatedThis project follows a **minimal abstraction** principle:

- **No reinvention**: We use built-in capabilities wherever possible

### 1. Clone or Download the Project- **Leverage library features**: Agno handles agent orchestration and session management; FastAPI manages async streaming; Pydantic validates all data structures

### Component Overview

- **Clear separation**: Backend (FastAPI), Agent (Agno), Parsing (pypdf), UI (NiceGUI) are cleanly separated

```

┌─────────────┐     HTTP/WebSocket     ┌──────────────┐**No reinvention**: We use built-in capabilities wherever possible

│  NiceGUI UI │ ◄──────────────────── │ FastAPI      │

│  (Port 8080)│                        │ Backend      │cd /path/to/chatbot-py

└─────────────┘                        │ (Port 8000)  │

                                       └──────┬───────┘```### Component Overview

                                              │

                                       ┌──────▼───────┐

                                       │ Agno Agent   │

                                       │ + Knowledge  │### 2. Create a Virtual Environment```

                                       └──────┬───────┘

                                              │┌─────────────┐     HTTP/WebSocket     ┌──────────────┐

                                       ┌──────▼───────┐

                                       │ OpenAI API   │**Windows:**│  NiceGUI UI │ ◄──────────────────── │ FastAPI      │

                                       └──────────────┘

``````bash│  (Port 8080)│                        │ Backend      │



### Key Abstractionspython -m venv venv└─────────────┘                        │ (Port 8000)  │



1. **ChatAgent** (`agent/chat_agent.py`): Thin wrapper around Agno's Agentvenv\Scripts\activate                                       └──────┬───────┘

   - **Why**: Centralize knowledge base management and context building

   - **What it doesn't do**: Session management (Agno handles this), response generation (Agno handles this)```                                              │



2. **PDFParser** (`parsing/pdf_parser.py`): Validates and extracts text from PDFs                                       ┌──────▼───────┐

   - **Why**: Encapsulate validation logic (size, format, content) in one place

   - **Trade-off**: Uses pypdf instead of more advanced parsers for simplicity**Linux/macOS:**                                       │ Agno Agent   │



3. **Pydantic Models** (`backend/models.py`): All data structures are strongly typed```bash                                       │ + Knowledge  │

   - **Why**: Runtime validation, IDE support, no raw dicts

   - **Benefit**: Catches errors early, self-documenting APIpython3 -m venv venv                                       └──────┬───────┘



## Installationsource venv/bin/activate                                              │



### 1. Clone or Download the Project```                                       ┌──────▼───────┐



```bash                                       │ OpenAI API   │

git clone <repository-url>

cd chatbot-py### 3. Install Dependencies                                       └──────────────┘

```

```

### 2. Create a Virtual Environment

```bash

**Windows:**

```bashpip install -r requirements.txt### Key Abstractions

python -m venv venv

venv\Scripts\activate```

```

1. **ChatAgent** (`agent/chat_agent.py`): Thin wrapper around Agno's Agent

**Linux/macOS:**

```bashThis will install:   - **Why**: Centralize knowledge base management and context building

python3 -m venv venv

source venv/bin/activate- FastAPI (backend framework)   - **What it doesn't do**: Session management (Agno handles this), response generation (Agno handles this)

```

- Uvicorn (ASGI server)

### 3. Install Dependencies

- Agno (AI agent framework)2. **PDFParser** (`parsing/pdf_parser.py`): Validates and extracts text from PDFs

```bash

pip install -r requirements.txt- OpenAI (GPT integration)   - **Why**: Encapsulate validation logic (size, format, content) in one place

```

- NiceGUI (UI framework)   - **Trade-off**: Uses pypdf instead of more advanced parsers for simplicity

This will install:

- FastAPI (backend framework)- Requests (HTTP client)

- Uvicorn (ASGI server)

- Agno (AI agent framework)- PyPDF (PDF parsing)3. **Pydantic Models** (`backend/models.py`): All data structures are strongly typed

- OpenAI (GPT integration)

- NiceGUI (UI framework)- Pydantic (data validation)   - **Why**: Runtime validation, IDE support, no raw dicts

- Requests (HTTP client)

- PyPDF (PDF parsing)- python-dotenv (environment variables)   - **Benefit**: Catches errors early, self-documenting API

- Pydantic (data validation)

- python-dotenv (environment variables)



### 4. Configure Environment Variables### 4. Configure Environment Variables## Setup



Create a `.env` file in the project root:



```bashCreate a `.env` file in the project root:### Prerequisites

cp .env.example .env

```



Edit `.env` and add your OpenAI API key:```bash- Python 3.13+



```envcp .env.example .env- OpenAI API key

# OpenAI Configuration

OPENAI_API_KEY=sk-your-api-key-here```



# Backend Configuration### Installation

BACKEND_URL=http://localhost:8000

Edit `.env` and add your OpenAI API key:

# PDF Processing

MAX_PDF_SIZE_MB=101. **Clone the repository**

```

```env   ```bash

## Running the Application

# OpenAI Configuration   git clone <repository-url>

### Option 1: Run Both Services Separately (Recommended for Development)

OPENAI_API_KEY=sk-your-api-key-here   cd chatbot-py

**Terminal 1 - Start Backend:**

```bash   ```

# Activate virtual environment first

python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000# Backend Configuration

```

BACKEND_URL=http://localhost:80002. **Create virtual environment**

**Terminal 2 - Start UI:**

```bash   ```bash

# Activate virtual environment first

python ui/app.py# PDF Processing   python -m venv venv

```

MAX_PDF_SIZE_MB=10   source venv/bin/activate  # On Windows: venv\Scripts\activate

The application will be available at:

- **UI**: http://localhost:8080```   ```

- **Backend API**: http://localhost:8000

- **API Docs**: http://localhost:8000/docs



### Option 2: Docker## Running the Application3. **Install dependencies**



```bash   ```bash

docker build -t rag-chatbot .

docker run -p 8000:8000 --env-file .env rag-chatbot### Option 1: Run Both Services Separately (Recommended for Development)   pip install -e .

```

   pip install -e ".[dev]"  # For development and testing

Then run the UI separately or access the API directly.

**Terminal 1 - Start Backend:**   ```

## Usage

```bash

1. **Start the Application** using one of the methods above

2. **Open Your Browser** to http://localhost:8080# Activate virtual environment first4. **Configure environment**

3. **Upload a PDF**: Click "Upload PDF" and select your document

4. **Wait for Processing**: The system will extract text from your PDFpython -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000   ```bash

5. **Ask Questions**: Type your question in the input field and press Enter or click Send

6. **View Responses**: The AI will answer based on the document content```   cp .env.example .env



## Project Structure   # Edit .env and add your OPENAI_API_KEY



```**Terminal 2 - Start UI:**   ```

chatbot-py/

├── agent/               # AI agent logic```bash

│   └── chat_agent.py   # Agno agent with streaming

├── backend/            # FastAPI backend# Activate virtual environment first### Running the Application

│   ├── main.py        # API endpoints

│   ├── config.py      # Configurationpython ui/app.py

│   └── models.py      # Pydantic models

├── parsing/           # PDF processing```**Option 1: Run backend and UI separately (recommended for development)**

│   └── pdf_parser.py  # PDF text extraction

├── ui/                # NiceGUI frontend

│   └── app.py         # Web interface

├── tests/             # Unit and integration testsThe application will be available at:Terminal 1 - Backend:

│   ├── unit/          # Unit tests

│   ├── integration/   # Integration tests- **UI**: http://localhost:8080```bash

│   └── data/          # Test data files

├── .env               # Environment variables (create this)- **Backend API**: http://localhost:8000python -m uvicorn backend.main:app --reload --port 8000

├── .env.example       # Example environment file

├── requirements.txt   # Python dependencies- **API Docs**: http://localhost:8000/docs```

├── pyproject.toml     # Project metadata

└── README.md          # This file

```

### Option 2: Quick Start ScriptTerminal 2 - UI:

## Testing

```bash

### Run All Tests

You can also create a simple start script:python ui/app.py

```bash

pytest```

```

**Windows (`start.bat`):**

### Run Unit Tests Only

```batchAccess the UI at: `http://localhost:8080`

```bash

pytest tests/unit/@echo off

```

start cmd /k "venv\Scripts\activate && python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000"**Option 2: Docker**

### Run Integration Tests Only

timeout /t 3

```bash

pytest tests/integration/start cmd /k "venv\Scripts\activate && python ui/app.py"```bash

```

```docker build -t rag-chatbot .

### Run with Coverage

docker run -p 8000:8000 --env-file .env rag-chatbot

```bash

pytest --cov=backend --cov=agent --cov=parsing**Linux/macOS (`start.sh`):**```

```

```bash

### Test Structure

#!/bin/bashThen run the UI separately or access the API directly.

- **Unit tests** (`tests/unit/`): Test individual components in isolation

  - `test_config.py`: Configuration validationsource venv/bin/activate

  - `test_models.py`: Pydantic model validation

  - `test_pdf_parser.py`: PDF parsing with real sample filespython -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000 &## Testing

  - `test_agent.py`: Agent initialization and knowledge management

sleep 3

- **Integration tests** (`tests/integration/`): Test complete flows without mocks

  - `test_backend_integration.py`: Upload → Parse → Query end-to-endpython ui/app.py### Run All Tests



All tests use:``````bash

- `pytest_check` for soft assertions that report all failures

- `pytest.raises` for expected exceptionspytest

- Real sample PDFs in `tests/data/`

- No hidden try/except blocks## Usage```



## API Documentation



### Endpoints1. **Start the Application** using one of the methods above### Run Unit Tests Only



#### `GET /health`2. **Open Your Browser** to http://localhost:8080```bash



Health check endpoint.3. **Upload a PDF**: Click "Upload PDF" and select your documentpytest tests/unit/



**Response:**4. **Wait for Processing**: The system will extract text from your PDF```

```json

{"status": "healthy"}5. **Ask Questions**: Type your question in the input field and press Enter or click Send

```

6. **View Responses**: The AI will answer based on the document content### Run Integration Tests Only

#### `POST /stream`

```bash

Stream agent response token by token.

## Project Structurepytest tests/integration/

**Request:**

```json```

{

  "prompt": "What is in the document?",```

  "session_id": "optional-session-id"

}chatbot-py/### Run with Coverage

```

├── agent/               # AI agent logic```bash

**Response:** `text/plain` stream of tokens

│   └── chat_agent.py   # Agno agent with streamingpytest --cov=backend --cov=agent --cov=parsing

#### `POST /upload`

├── backend/            # FastAPI backend```

Upload and parse a PDF document.

│   ├── main.py        # API endpoints

**Request:** Multipart form with `file` field containing PDF

│   ├── config.py      # Configuration### Test Structure

**Response:**

```json│   └── models.py      # Pydantic models

{

  "success": true,├── parsing/           # PDF processing- **Unit tests** (`tests/unit/`): Test individual components in isolation

  "message": "Successfully uploaded and parsed document.pdf",

  "metadata": {│   └── pdf_parser.py  # PDF text extraction  - `test_config.py`: Configuration validation

    "filename": "document.pdf",

    "num_pages": 10,├── ui/                # NiceGUI frontend  - `test_models.py`: Pydantic model validation

    "size_bytes": 51200,

    "text_length": 5000│   └── app.py         # Web interface  - `test_pdf_parser.py`: PDF parsing with real sample files

  }

}├── tests/             # Unit tests  - `test_agent.py`: Agent initialization and knowledge management

```

├── .env               # Environment variables (create this)

**Error Codes:**

- `400`: Invalid file (not PDF, empty, oversized, corrupt)├── .env.example       # Example environment file- **Integration tests** (`tests/integration/`): Test complete flows without mocks

- `500`: Processing error

├── requirements.txt   # Python dependencies  - `test_backend_integration.py`: Upload → Parse → Query end-to-end

#### `DELETE /knowledge`

├── pyproject.toml     # Project metadata

Clear all documents from knowledge base.

└── README.md          # This fileAll tests use:

**Response:**

```json```- `pytest_check` for soft assertions that report all failures

{

  "status": "cleared",- `pytest.raises` for expected exceptions

  "message": "All documents removed from knowledge base"

}## API Endpoints- Real sample PDFs in `tests/data/`

```

- No hidden try/except blocks

#### `GET /knowledge/status`

### Health Check

Check knowledge base status.

```bash## Cursor Configuration

**Response:**

```jsonGET /health

{

  "document_count": 1,```This project was developed with **Cursor IDE** using the following configuration:

  "documents": ["example.pdf"]

}

```

### Upload PDF### MCP Servers

### Interactive API Docs

```bash

When running locally, access:

- Swagger UI: `http://localhost:8000/docs`POST /uploadAdded Model Context Protocol servers for library documentation:

- ReDoc: `http://localhost:8000/redoc`

Content-Type: multipart/form-data

## Testing the Backend

```json

You can test the backend directly with curl:

Response:{

```bash

# Check health{  "mcpServers": {

curl http://localhost:8000/health

  "success": true,    "agno-docs": {

# Check knowledge base status

curl http://localhost:8000/knowledge/status  "message": "Successfully uploaded and parsed example.pdf",      "command": "mcp-server-fetch",



# Test streaming (after uploading a PDF via UI)  "metadata": {      "args": ["https://docs.agno.com"]

curl -X POST http://localhost:8000/stream \

  -H "Content-Type: application/json" \    "filename": "example.pdf",    },

  -d '{"prompt": "Summarize the document", "session_id": "test-123"}' \

  --no-buffer    "num_pages": 10,    "fastapi-docs": {

```

    "size_bytes": 102400,      "command": "mcp-server-fetch",

## Troubleshooting

    "text_length": 5000      "args": ["https://fastapi.tiangolo.com"]

### Backend Not Starting

  }    },

- Check if port 8000 is already in use

- Verify your OpenAI API key is set in `.env`}    "nicegui-docs": {

- Make sure virtual environment is activated

- Check Python version: `python --version` (should be 3.13+)```      "command": "mcp-server-fetch",



### UI Not Connecting to Backend      "args": ["https://nicegui.io/documentation"]



- Ensure backend is running on port 8000### Stream Chat    }

- Check `BACKEND_URL` in `.env` file

- Verify firewall isn't blocking localhost connections```bash  }



### PDF Upload FailsPOST /stream}



- Check PDF file size (default limit: 10MB)Content-Type: application/json```

- Ensure PDF contains extractable text (not just images)

- Check backend terminal for error messages



### Empty or Error ResponsesBody:### Linters and Formatters



- Verify OpenAI API key is valid and has credits{

- Check backend logs for errors

- Make sure you've uploaded a PDF before asking questions  "prompt": "What is this document about?",Configured in `pyproject.toml`:



### Module Not Found Errors  "session_id": "optional-session-id"- **Ruff**: Fast linting with modern Python rules (E, F, I, N, W, UP)



```bash}- **Black**: Code formatting (100 char line length)

# Reinstall dependencies

pip install -r requirements.txt --force-reinstall- **mypy**: Strict type checking

```

Response: text/plain (streaming)

## Environment Variables Reference

```Enable in Cursor:

| Variable | Description | Default |

|----------|-------------|---------|1. Settings → Extensions → Install Python extension

| `OPENAI_API_KEY` | Your OpenAI API key | Required |

| `BACKEND_URL` | Backend API URL | `http://localhost:8000` |### Check Knowledge Base2. Settings → Python → Linting → Enable Ruff

| `MAX_PDF_SIZE_MB` | Maximum PDF size in MB | `10` |

```bash3. Settings → Python → Formatting → Provider: Black

## Development

GET /knowledge/status4. Settings → Python → Type Checking → Mode: strict

### Running Tests



```bash

pytest tests/Response:Errors surface inline in the editor with red squiggles and the Problems panel.

```

{

### Code Formatting

  "document_count": 1,### .cursorrules

```bash

black .  "documents": ["example.pdf"]

ruff check .

```}Created `.cursorrules` file (project root) with:



### Type Checking```



```bash```

mypy .

```### Clear Knowledge Base# RAG Chatbot Project Rules



## Technologies Used```bash



- **FastAPI**: Modern, fast web framework for building APIsDELETE /knowledge## Code Style

- **Uvicorn**: ASGI server for running FastAPI

- **Agno**: Framework for building AI agents- Use Python 3.13+ modern typing: list[str], dict[str, int], str | None

- **OpenAI GPT-4o-mini**: Language model for generating responses

- **NiceGUI**: Python-based web UI frameworkResponse:- No old-style typing: List, Dict, Optional, Union

- **PyPDF**: PDF text extraction library

- **Pydantic**: Data validation using Python type annotations{- All data structures must use Pydantic models

- **Requests**: HTTP library for making API calls

  "status": "cleared",- Prefer async/await for I/O operations

## Trade-offs and Limitations

  "message": "All documents removed from knowledge base"

### Current Implementation

}## Architecture

1. **In-memory knowledge base**

   - **Trade-off**: Simple and fast, but doesn't persist across restarts```- Leverage Agno features: don't reimplement session/history

   - **Next step**: Add vector database (Pinecone, Weaviate) for persistent, semantic search

- Keep abstractions minimal: only wrap when necessary

2. **Context window limits**

   - **Trade-off**: Truncate documents to 5000 chars to avoid token limits## Testing the Backend- Use FastAPI streaming with StreamingResponse

   - **Next step**: Implement chunking with embeddings for large documents

- Validate all inputs with Pydantic

3. **Single PDF format**

   - **Trade-off**: Simplified scope, but only supports PDFYou can test the backend directly with curl:

   - **Next step**: Add DOCX, TXT, Markdown parsers

## Testing

4. **No authentication**

   - **Trade-off**: Simplified for demo```bash- Use pytest with pytest_check for assertions

   - **Next step**: Add JWT auth with user sessions

# Check health- Use pytest.raises for expected errors

5. **Synchronous PDF upload**

   - **Trade-off**: Simple implementation, but blocks during parsingcurl http://localhost:8000/health- No mocks in integration tests

   - **Next step**: Background task queue (Celery) for large files

- Real sample files in tests/data/

### Testing Limitations

# Check knowledge base status- Tests should fail loudly, never hide errors

- Integration tests require OpenAI API key (skipped in CI without it)

- No E2E browser tests for NiceGUI (manual testing required)curl http://localhost:8000/knowledge/status

- Performance tests not included (would add locust for load testing)

## What Helped Most

## What to Add Next

# Test streaming (after uploading a PDF via UI)

**High Priority:**

1. Vector database integration for semantic searchcurl -X POST http://localhost:8000/stream \1. **Documentation MCP servers**: Instant access to Agno/FastAPI/NiceGUI docs without leaving the editor

2. Document chunking for large PDFs

3. User authentication and session persistence  -H "Content-Type: application/json" \2. **Ruff integration**: Immediate feedback on code quality and modern Python patterns

4. Background job queue for uploads

  -d '{"prompt": "Summarize the document", "session_id": "test-123"}' \3. **Type checking**: mypy caught type mismatches before runtime

**Medium Priority:**

5. Support for DOCX, TXT, Markdown  --no-buffer4. **Cursor's agent mode**: Explained async patterns and streaming implementation

6. Rate limiting on API endpoints

7. Monitoring and observability (Prometheus metrics)``````

8. Caching layer (Redis) for frequent queries



**Low Priority:**

9. Multi-user chat rooms## Troubleshooting### What Actually Helped

10. Export chat history

11. Advanced UI features (file preview, syntax highlighting)



## Contributing### Backend Not Starting1. **MCP servers**: Having library docs in context eliminated constant browser switching



1. Fork the repository- Check if port 8000 is already in use2. **Inline linting**: Ruff catching deprecated typing patterns instantly

2. Create a feature branch

3. Make changes with tests- Verify your OpenAI API key is set in `.env`3. **Type hints**: mypy + Cursor autocomplete made refactoring safe

4. Run `ruff check .` and `black .`

5. Run `mypy .`- Make sure virtual environment is activated4. **Agent suggestions**: Cursor suggested proper async/await patterns for streaming

6. Run `pytest`

7. Submit a pull request- Check Python version: `python --version` (should be 3.13+)



## License## API Documentation



MIT License - See LICENSE file for details### UI Not Connecting to Backend



## Notes- Ensure backend is running on port 8000### Endpoints



- The chatbot maintains conversation history per session- Check `BACKEND_URL` in `.env` file

- Multiple PDFs can be uploaded and will all be searchable

- The knowledge base persists until the backend is restarted- Verify firewall isn't blocking localhost connections#### `GET /health`

- Responses are generated based on document content + GPT-4o-mini capabilities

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
