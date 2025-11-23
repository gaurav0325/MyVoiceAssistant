import pytest
from src.handlers.word_handler import WordHandler


@pytest.mark.asyncio
async def test_create_document():
    """Test creating a new Word document"""
    content = await WordHandler.create_document(
        title="Test Document",
        content="This is test content"
    )
    assert content is not None
    assert isinstance(content, bytes)
    assert len(content) > 0


@pytest.mark.asyncio
async def test_read_document():
    """Test reading a Word document"""
    # Create a document first
    content = await WordHandler.create_document(
        title="Test Document",
        content="This is test content"
    )

    # Read it back
    document_data = await WordHandler.read_document(content)
    assert "paragraphs" in document_data
    assert "tables" in document_data
    assert "full_text" in document_data
    assert "Test Document" in document_data["full_text"]


@pytest.mark.asyncio
async def test_add_paragraph():
    """Test adding a paragraph to a document"""
    # Create a document
    content = await WordHandler.create_document(title="Test")

    # Add paragraph
    updated_content = await WordHandler.add_paragraph(
        content,
        "New paragraph text"
    )
    assert updated_content is not None

    # Verify the paragraph was added
    document_data = await WordHandler.read_document(updated_content)
    assert "New paragraph text" in document_data["full_text"]


@pytest.mark.asyncio
async def test_update_content():
    """Test finding and replacing text"""
    # Create a document with initial text
    content = await WordHandler.create_document(
        content="Hello World"
    )

    # Replace text
    updated_content = await WordHandler.update_content(
        content,
        "World",
        "Universe"
    )

    # Verify replacement
    document_data = await WordHandler.read_document(updated_content)
    assert "Hello Universe" in document_data["full_text"]
    assert "Hello World" not in document_data["full_text"]
