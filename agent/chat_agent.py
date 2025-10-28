"""Agno agent configuration and orchestration."""

import asyncio
import logging
from collections.abc import AsyncIterator

from agno.agent import Agent
from agno.models.openai import OpenAIChat

from backend.config import settings

logger = logging.getLogger(__name__)


class ChatAgent:
    """Manages the Agno agent and its knowledge base."""

    def __init__(self) -> None:
        """Initialize the agent with OpenAI model."""
        self.agent = Agent(
            model=OpenAIChat(id="gpt-4o-mini", api_key=settings.openai_api_key),
            description="A helpful RAG assistant that answers questions about uploaded documents",
            instructions=[
                "Answer questions based on the provided document context",
                "If information is not in the documents, state that clearly",
                "Be concise and accurate in responses",
            ],
            markdown=True,
        )
        self.knowledge_base: dict[str, str] = {}

    def add_document(self, filename: str, content: str) -> None:
        """Add a document to the agent's knowledge base."""
        self.knowledge_base[filename] = content

    async def stream_response(self, prompt: str, session_id: str | None = None) -> AsyncIterator[str]:
        """
        Stream agent response token by token.
        
        Args:
            prompt: User's input prompt
            session_id: Optional session ID for maintaining history
            
        Yields:
            Token strings from the agent's response
        """
        context_prompt = self._build_context_prompt(prompt)
        
        await asyncio.sleep(0)
        
        try:
            def _sync_generate() -> list[str]:
                chunks = []
                for chunk in self.agent.run(context_prompt, stream=True, session_id=session_id):
                    if hasattr(chunk, 'content'):
                        if chunk.content:
                            chunks.append(chunk.content)
                    elif isinstance(chunk, str):
                        chunks.append(chunk)
                return chunks
            
            chunks = await asyncio.to_thread(_sync_generate)
            
            for chunk in chunks:
                yield chunk
                
        except Exception as e:
            yield f"\n\n[Error: {str(e)}]"

    def _build_context_prompt(self, prompt: str) -> str:
        """Build prompt with document context."""
        if not self.knowledge_base:
            return f"You have no documents uploaded yet. Please politely inform the user that they need to upload a PDF document first before asking questions. User's question was: {prompt}"
        
        context_parts = ["Here are the available documents:\n"]
        for filename, content in self.knowledge_base.items():
            context_parts.append(f"--- {filename} ---\n{content[:5000]}\n")
        
        context_parts.append(f"\nUser question: {prompt}")
        return "\n".join(context_parts)

    def clear_knowledge(self) -> None:
        """Clear all documents from knowledge base."""
        self.knowledge_base.clear()
