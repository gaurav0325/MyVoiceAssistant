import pytest
from src.handlers.pdf_handler import PDFHandler


@pytest.mark.asyncio
async def test_create_pdf():
    """Test creating a new PDF"""
    content = await PDFHandler.create_pdf(
        title="Test PDF",
        content="This is test content for PDF"
    )
    assert content is not None
    assert isinstance(content, bytes)
    assert len(content) > 0


@pytest.mark.asyncio
async def test_read_pdf():
    """Test reading a PDF"""
    # Create a PDF first
    content = await PDFHandler.create_pdf(
        title="Test PDF",
        content="This is test content"
    )

    # Read it back
    pdf_data = await PDFHandler.read_pdf(content)
    assert "text" in pdf_data
    assert "pages" in pdf_data
    assert "num_pages" in pdf_data
    assert pdf_data["num_pages"] > 0


@pytest.mark.asyncio
async def test_extract_text():
    """Test extracting text from PDF"""
    # Create a PDF with content
    content = await PDFHandler.create_pdf(
        content="Test content for extraction"
    )

    # Extract text
    text = await PDFHandler.extract_text(content)
    assert text is not None
    assert len(text) > 0


@pytest.mark.asyncio
async def test_get_page_count():
    """Test getting page count"""
    content = await PDFHandler.create_pdf(
        content="Single page content"
    )

    page_count = await PDFHandler.get_page_count(content)
    assert page_count == 1
