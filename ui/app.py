"""NiceGUI frontend for RAG chatbot."""

import asyncio
import logging
import os
from uuid import uuid4

import requests
from dotenv import load_dotenv
from nicegui import ui

# Load environment variables from .env file
load_dotenv()

logger = logging.getLogger(__name__)

# Support both local development and Docker deployment
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

async def check_backend_health() -> tuple[bool, str]:
    """
    Check if backend is reachable and healthy.
    
    Returns:
        Tuple of (is_healthy, message)
    """
    def _check():
        try:
            response = requests.get(f"{BACKEND_URL}/health", timeout=5.0)
            if response.status_code == 200:
                return True, f"Backend connected: {BACKEND_URL}"
            else:
                return False, f"Backend responded with status {response.status_code}"
        except requests.ConnectionError:
            return False, f"Cannot connect to backend: {BACKEND_URL}"
        except Exception as e:
            return False, f"Backend error: {str(e)}"
    
    return await asyncio.to_thread(_check)


class ChatUI:
    """Manages the chat interface and backend communication."""

    def __init__(self) -> None:
        """Initialize chat UI with empty history and session."""
        self.session_id = str(uuid4())
        self.messages: list[dict[str, str]] = []
        self.status_label: ui.label | None = None
        self.chat_container: ui.column | None = None

    async def upload_pdf(self, event: any) -> None: # type: ignore
        """
        Handle PDF upload with validation and feedback.
        
        Args:
            event: NiceGUI upload event (UploadEventArguments)
        """
        try:
            file_content = None
            filename = "unknown.pdf"
            
            # Try to access the uploaded file
            for attr_name in ['content', 'file', 'data', 'sender']:
                if hasattr(event, attr_name):
                    attr = getattr(event, attr_name)
                    
                    if hasattr(attr, 'read'):
                        read_method = attr.read()
                        if asyncio.iscoroutine(read_method):
                            file_content = await read_method
                        else:
                            file_content = read_method
                        
                        if isinstance(file_content, str):
                            file_content = file_content.encode()
                        break
                    elif isinstance(attr, bytes):
                        file_content = attr
                        break
            
            # Get filename
            for name_attr in ['name', 'filename']:
                if hasattr(event, name_attr):
                    filename = getattr(event, name_attr)
                    break
            
            if not file_content:
                ui.notify("Could not read file content", color="negative")
                return
                
        except Exception as e:
            ui.notify(f"Error reading file: {str(e)}", color="negative")
            logger.error(f"Upload event error: {e}", exc_info=True)
            return

        if self.status_label:
            self.status_label.text = "Uploading..."
            self.status_label.visible = True

        def _upload():
            try:
                files = {"file": (filename, file_content, "application/pdf")}
                response = requests.post(f"{BACKEND_URL}/upload", files=files, timeout=30.0)
                response.raise_for_status()
                return True, response.json(), None
            except requests.HTTPError as e:
                return False, None, e
            except Exception as e:
                return False, None, e

        try:
            success, result, error = await asyncio.to_thread(_upload)
            
            if success and result:
                metadata = result.get("metadata", {})
                msg = (
                    f"Uploaded {metadata.get('filename', filename)}: "
                    f"{metadata.get('num_pages', 0)} pages"
                )
                ui.notify(msg, color="positive")
                
                if self.status_label:
                    self.status_label.visible = False
            else:
                raise error # type: ignore

        except requests.HTTPError as e:
            error_msg = "Failed to upload PDF"
            try:
                detail = e.response.json().get("detail", str(e))
                error_msg = f"Upload error: {detail}"
            except Exception:
                error_msg = f"Upload error: {str(e)}"
            
            logger.error(error_msg)
            ui.notify(error_msg, color="negative")
            
            if self.status_label:
                self.status_label.text = "Upload failed"
                await asyncio.sleep(2)
                self.status_label.visible = False

        except Exception as e:
            logger.error(f"Send message exception: {e}", exc_info=True)
            ui.notify(f"Error: {str(e)}", color="negative")
            
            if self.status_label:
                self.status_label.visible = False

    async def send_message(self, user_input: str) -> None:
        """
        Send message to backend and stream response.
        
        Args:
            user_input: User's message text
        """
        if not user_input.strip():
            return

        self.messages.append({"role": "user", "content": user_input})
        self._render_messages()

        if self.status_label:
            self.status_label.visible = True
            self.status_label.text = "Analyzing..."

        assistant_msg = ""
        
        try:
            if self.chat_container:
                with self.chat_container:
                    response_card = ui.card().classes("w-full mb-2 bg-gray-100")
                    with response_card:
                        response_label = ui.markdown("").classes("text-black")

            if self.status_label:
                self.status_label.text = "Searching documents..."
            
            await asyncio.sleep(0.3)
            
            if self.status_label:
                self.status_label.text = "Generating response..."
            
            def _stream():
                try:
                    response = requests.post(
                        f"{BACKEND_URL}/stream",
                        json={"prompt": user_input, "session_id": self.session_id},
                        timeout=60.0,
                        stream=True
                    )
                    response.raise_for_status()
                    
                    chunks = []
                    for chunk in response.iter_content(chunk_size=None, decode_unicode=True):
                        if chunk:
                            chunks.append(chunk)
                    
                    return True, chunks, None
                    
                except requests.ConnectionError as e:
                    return False, None, e
                except requests.HTTPError as e:
                    return False, None, e
                except Exception as e:
                    return False, None, e
            
            success, chunks, error = await asyncio.to_thread(_stream)
            
            if not success:
                raise error # type: ignore
            
            for chunk in chunks: # type: ignore
                assistant_msg += chunk
                if response_label: # type: ignore
                    response_label.content = assistant_msg
                    response_label.update()

            self.messages.append({"role": "assistant", "content": assistant_msg})
            
            if self.status_label:
                self.status_label.visible = False

        except requests.HTTPError as e:
            error_msg = f"Request failed: {e.response.status_code if e.response else 'unknown'}"
            logger.error(error_msg)
            ui.notify(error_msg, color="negative")
            
            if self.status_label:
                self.status_label.text = "Error"
                await asyncio.sleep(2)
                self.status_label.visible = False

        except Exception as e:
            logger.error(f"Send message exception: {e}", exc_info=True)
            ui.notify(f"Error: {str(e)}", color="negative")
            
            if self.status_label:
                self.status_label.visible = False

    def _render_messages(self) -> None:
        """Render all chat messages."""
        if not self.chat_container:
            return

        self.chat_container.clear()
        
        
        with self.chat_container:
            for msg in self.messages:
                if msg["role"] == "user":
                    with ui.card().classes("w-full mb-2 bg-blue-100"):
                        ui.markdown(f"**You:** {msg['content']}").classes("text-black")
                else:
                    with ui.card().classes("w-full mb-2 bg-gray-100"):
                        ui.markdown(msg["content"]).classes("text-black")


def create_ui() -> None:
    """Create and configure the NiceGUI interface."""
    chat_ui = ChatUI()

    ui.dark_mode().enable()

    with ui.column().classes("w-full max-w-4xl mx-auto p-4"):
        # Header
        ui.label("RAG Chatbot").classes("text-3xl font-bold mb-4")
        
        # Backend health check
        health_label = ui.label("Checking backend...").classes("text-sm mb-2")
        
        async def update_health_status() -> None:
            """Update backend health status."""
            is_healthy, message = await check_backend_health()
            health_label.text = message
            if not is_healthy:
                health_label.classes("text-sm mb-2 text-red-500")
            else:
                health_label.classes("text-sm mb-2 text-green-500")
        
        ui.timer(0.5, update_health_status, once=True)
        
        # Upload section
        with ui.row().classes("w-full mb-4 gap-2"):
            ui.upload(
                label="Upload PDF",
                on_upload=chat_ui.upload_pdf,
                auto_upload=True,
            ).props("accept=.pdf").classes("flex-grow")
        
        # Status indicator
        chat_ui.status_label = ui.label("").classes("text-sm text-gray-500")
        chat_ui.status_label.visible = False
        
        # Chat container
        with ui.scroll_area().classes("w-full h-96 border rounded p-4 mb-4"):
            chat_ui.chat_container = ui.column().classes("w-full")
        
        # Input section
        with ui.row().classes("w-full gap-2"):
            input_field = ui.input(
                placeholder="Ask a question about your documents..."
            ).classes("flex-grow")
            
            async def handle_send() -> None:
                """Handle send button click."""
                user_text = input_field.value or ""
                input_field.value = ""
                await chat_ui.send_message(user_text)
            
            ui.button("Send", on_click=handle_send).props("color=primary")
            input_field.on("keydown.enter", handle_send)


if __name__ in {"__main__", "__mp_main__"}:
    create_ui()
    ui.run(title="RAG Chatbot", port=8080, reload=False)
