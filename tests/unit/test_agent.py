"""Unit tests for chat agent."""

import pytest
import pytest_check as check

from agent.chat_agent import ChatAgent


@pytest.fixture
def mock_agent(monkeypatch: pytest.MonkeyPatch) -> ChatAgent:
    """Create a chat agent with mocked OpenAI for unit tests."""
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    return ChatAgent()


def test_agent_initialization(mock_agent: ChatAgent) -> None:
    """Test that agent initializes correctly."""
    check.is_not_none(mock_agent.agent)
    check.is_instance(mock_agent.knowledge_base, dict)
    check.equal(len(mock_agent.knowledge_base), 0)


def test_add_document(mock_agent: ChatAgent) -> None:
    """Test adding documents to knowledge base."""
    mock_agent.add_document("doc1.pdf", "Content of document 1")
    
    check.equal(len(mock_agent.knowledge_base), 1)
    check.is_true("doc1.pdf" in mock_agent.knowledge_base)
    check.equal(mock_agent.knowledge_base["doc1.pdf"], "Content of document 1")
    
    # Add second document
    mock_agent.add_document("doc2.pdf", "Content of document 2")
    check.equal(len(mock_agent.knowledge_base), 2)


def test_clear_knowledge(mock_agent: ChatAgent) -> None:
    """Test clearing knowledge base."""
    mock_agent.add_document("doc1.pdf", "Content 1")
    mock_agent.add_document("doc2.pdf", "Content 2")
    check.equal(len(mock_agent.knowledge_base), 2)
    
    mock_agent.clear_knowledge()
    check.equal(len(mock_agent.knowledge_base), 0)


def test_build_context_prompt_no_documents(mock_agent: ChatAgent) -> None:
    """Test context prompt building with no documents."""
    prompt = mock_agent._build_context_prompt("What is the answer?")
    
    check.equal(prompt, "What is the answer?")


def test_build_context_prompt_with_documents(mock_agent: ChatAgent) -> None:
    """Test context prompt building with documents."""
    mock_agent.add_document("test.pdf", "This is test content")
    
    prompt = mock_agent._build_context_prompt("What is in the document?")
    
    check.is_true("test.pdf" in prompt)
    check.is_true("This is test content" in prompt)
    check.is_true("What is in the document?" in prompt)


def test_build_context_prompt_truncates_long_content(mock_agent: ChatAgent) -> None:
    """Test that very long documents are truncated in context."""
    long_content = "x" * 10000
    mock_agent.add_document("long.pdf", long_content)
    
    prompt = mock_agent._build_context_prompt("Question")
    
    # Should be truncated to 5000 chars per document
    check.less_equal(prompt.count("x"), 5000)
