import pytest
from src.handlers.pptx_handler import PowerPointHandler


@pytest.mark.asyncio
async def test_create_presentation():
    """Test creating a new presentation"""
    content = await PowerPointHandler.create_presentation(
        title="Test Presentation"
    )
    assert content is not None
    assert isinstance(content, bytes)
    assert len(content) > 0


@pytest.mark.asyncio
async def test_read_presentation():
    """Test reading a presentation"""
    # Create a presentation
    content = await PowerPointHandler.create_presentation(
        title="Test Presentation"
    )

    # Read it back
    pptx_data = await PowerPointHandler.read_presentation(content)
    assert "num_slides" in pptx_data
    assert "slides" in pptx_data
    assert pptx_data["num_slides"] > 0


@pytest.mark.asyncio
async def test_add_slide():
    """Test adding a slide"""
    # Create a presentation
    content = await PowerPointHandler.create_presentation(
        title="Test"
    )

    # Add a slide
    updated_content = await PowerPointHandler.add_slide(
        content,
        title="New Slide",
        content=["Bullet 1", "Bullet 2"]
    )
    assert updated_content is not None

    # Verify slide was added
    pptx_data = await PowerPointHandler.read_presentation(updated_content)
    assert pptx_data["num_slides"] >= 2


@pytest.mark.asyncio
async def test_update_slide():
    """Test updating a slide"""
    # Create a presentation with a title slide
    content = await PowerPointHandler.create_presentation(
        title="Original Title"
    )

    # Update the slide
    updated_content = await PowerPointHandler.update_slide(
        content,
        slide_number=1,
        title="Updated Title"
    )

    # Verify update
    pptx_data = await PowerPointHandler.read_presentation(updated_content)
    assert any("Updated Title" in slide["title"] for slide in pptx_data["slides"])
