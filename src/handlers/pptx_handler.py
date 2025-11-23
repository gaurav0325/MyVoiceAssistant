from pptx import Presentation
from pptx.util import Inches, Pt
from typing import Optional, List, Dict
import io


class PowerPointHandler:
    """Handler for PowerPoint presentation operations"""

    @staticmethod
    async def create_presentation(title: Optional[str] = None) -> bytes:
        """
        Create a new PowerPoint presentation.

        Args:
            title: Optional title for the first slide

        Returns:
            Presentation as bytes
        """
        prs = Presentation()
        prs.slide_width = Inches(10)
        prs.slide_height = Inches(7.5)

        if title:
            # Add title slide
            title_slide_layout = prs.slide_layouts[0]
            slide = prs.slides.add_slide(title_slide_layout)
            slide.shapes.title.text = title

        # Save to bytes
        file_stream = io.BytesIO()
        prs.save(file_stream)
        file_stream.seek(0)
        return file_stream.getvalue()

    @staticmethod
    async def read_presentation(file_content: bytes) -> Dict[str, any]:
        """
        Read a PowerPoint presentation and extract its content.

        Args:
            file_content: Presentation content as bytes

        Returns:
            Dictionary with presentation structure
        """
        file_stream = io.BytesIO(file_content)
        prs = Presentation(file_stream)

        content = {
            "num_slides": len(prs.slides),
            "slides": [],
            "full_text": ""
        }

        all_text = []

        for i, slide in enumerate(prs.slides):
            slide_data = {
                "slide_number": i + 1,
                "title": "",
                "content": [],
                "notes": ""
            }

            # Extract title
            if slide.shapes.title:
                slide_data["title"] = slide.shapes.title.text
                all_text.append(slide.shapes.title.text)

            # Extract text from all shapes
            for shape in slide.shapes:
                if hasattr(shape, "text") and shape.text:
                    if shape != slide.shapes.title:
                        slide_data["content"].append(shape.text)
                        all_text.append(shape.text)

            # Extract notes
            if slide.has_notes_slide:
                notes_slide = slide.notes_slide
                if notes_slide.notes_text_frame:
                    slide_data["notes"] = notes_slide.notes_text_frame.text

            content["slides"].append(slide_data)

        content["full_text"] = "\n\n".join(all_text)

        return content

    @staticmethod
    async def add_slide(file_content: bytes, title: str, content: Optional[List[str]] = None, layout_index: int = 1) -> bytes:
        """
        Add a new slide to an existing presentation.

        Args:
            file_content: Original presentation content
            title: Title for the new slide
            content: Optional list of content items (bullet points)
            layout_index: Slide layout index (default: 1 for title and content)

        Returns:
            Modified presentation as bytes
        """
        file_stream = io.BytesIO(file_content)
        prs = Presentation(file_stream)

        # Add new slide
        slide_layout = prs.slide_layouts[layout_index]
        slide = prs.slides.add_slide(slide_layout)

        # Set title
        if slide.shapes.title:
            slide.shapes.title.text = title

        # Add content if provided
        if content and len(slide.placeholders) > 1:
            text_frame = slide.placeholders[1].text_frame
            text_frame.clear()

            for item in content:
                p = text_frame.add_paragraph()
                p.text = item
                p.level = 0

        # Save to bytes
        output_stream = io.BytesIO()
        prs.save(output_stream)
        output_stream.seek(0)
        return output_stream.getvalue()

    @staticmethod
    async def update_slide(file_content: bytes, slide_number: int, title: Optional[str] = None,
                          content: Optional[List[str]] = None) -> bytes:
        """
        Update an existing slide in a presentation.

        Args:
            file_content: Original presentation content
            slide_number: Slide number to update (1-indexed)
            title: New title (optional)
            content: New content items (optional)

        Returns:
            Modified presentation as bytes
        """
        file_stream = io.BytesIO(file_content)
        prs = Presentation(file_stream)

        if slide_number < 1 or slide_number > len(prs.slides):
            raise ValueError(f"Invalid slide number: {slide_number}")

        slide = prs.slides[slide_number - 1]

        # Update title if provided
        if title and slide.shapes.title:
            slide.shapes.title.text = title

        # Update content if provided
        if content:
            # Find the content placeholder
            for shape in slide.shapes:
                if shape.has_text_frame and shape != slide.shapes.title:
                    text_frame = shape.text_frame
                    text_frame.clear()

                    for item in content:
                        p = text_frame.add_paragraph()
                        p.text = item
                        p.level = 0
                    break

        # Save to bytes
        output_stream = io.BytesIO()
        prs.save(output_stream)
        output_stream.seek(0)
        return output_stream.getvalue()

    @staticmethod
    async def delete_slide(file_content: bytes, slide_number: int) -> bytes:
        """
        Delete a slide from a presentation.

        Args:
            file_content: Original presentation content
            slide_number: Slide number to delete (1-indexed)

        Returns:
            Modified presentation as bytes
        """
        file_stream = io.BytesIO(file_content)
        prs = Presentation(file_stream)

        if slide_number < 1 or slide_number > len(prs.slides):
            raise ValueError(f"Invalid slide number: {slide_number}")

        # Get the slide ID and remove it
        slide_id = prs.slides._sldIdLst[slide_number - 1]
        prs.slides._sldIdLst.remove(slide_id)

        # Save to bytes
        output_stream = io.BytesIO()
        prs.save(output_stream)
        output_stream.seek(0)
        return output_stream.getvalue()

    @staticmethod
    async def add_notes(file_content: bytes, slide_number: int, notes: str) -> bytes:
        """
        Add or update notes for a specific slide.

        Args:
            file_content: Original presentation content
            slide_number: Slide number (1-indexed)
            notes: Notes text to add

        Returns:
            Modified presentation as bytes
        """
        file_stream = io.BytesIO(file_content)
        prs = Presentation(file_stream)

        if slide_number < 1 or slide_number > len(prs.slides):
            raise ValueError(f"Invalid slide number: {slide_number}")

        slide = prs.slides[slide_number - 1]
        notes_slide = slide.notes_slide
        notes_slide.notes_text_frame.text = notes

        # Save to bytes
        output_stream = io.BytesIO()
        prs.save(output_stream)
        output_stream.seek(0)
        return output_stream.getvalue()
