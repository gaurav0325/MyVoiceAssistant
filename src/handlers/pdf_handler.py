import io
from typing import Dict, List, Optional
import PyPDF2
import pdfplumber
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch


class PDFHandler:
    """Handler for PDF document operations"""

    @staticmethod
    async def create_pdf(title: Optional[str] = None, content: Optional[str] = None) -> bytes:
        """
        Create a new PDF document.

        Args:
            title: Optional title for the PDF
            content: Optional initial content

        Returns:
            PDF as bytes
        """
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        story = []
        styles = getSampleStyleSheet()

        if title:
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                spaceAfter=30,
            )
            story.append(Paragraph(title, title_style))
            story.append(Spacer(1, 0.2 * inch))

        if content:
            for paragraph in content.split('\n'):
                if paragraph.strip():
                    story.append(Paragraph(paragraph, styles['Normal']))
                    story.append(Spacer(1, 0.1 * inch))

        doc.build(story)
        buffer.seek(0)
        return buffer.getvalue()

    @staticmethod
    async def read_pdf(file_content: bytes) -> Dict[str, any]:
        """
        Read a PDF document and extract its content.

        Args:
            file_content: PDF content as bytes

        Returns:
            Dictionary with PDF structure
        """
        content = {
            "text": "",
            "pages": [],
            "metadata": {},
            "num_pages": 0
        }

        # Use PyPDF2 for metadata
        pdf_stream = io.BytesIO(file_content)
        pdf_reader = PyPDF2.PdfReader(pdf_stream)
        content["num_pages"] = len(pdf_reader.pages)
        content["metadata"] = pdf_reader.metadata or {}

        # Use pdfplumber for better text extraction
        pdf_stream.seek(0)
        with pdfplumber.open(pdf_stream) as pdf:
            all_text = []
            for i, page in enumerate(pdf.pages):
                page_text = page.extract_text() or ""
                content["pages"].append({
                    "page_number": i + 1,
                    "text": page_text
                })
                all_text.append(page_text)

            content["text"] = "\n\n".join(all_text)

        return content

    @staticmethod
    async def extract_text(file_content: bytes) -> str:
        """
        Extract all text from a PDF.

        Args:
            file_content: PDF content as bytes

        Returns:
            Extracted text
        """
        pdf_stream = io.BytesIO(file_content)
        text_parts = []

        with pdfplumber.open(pdf_stream) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)

        return "\n\n".join(text_parts)

    @staticmethod
    async def get_page_count(file_content: bytes) -> int:
        """
        Get the number of pages in a PDF.

        Args:
            file_content: PDF content as bytes

        Returns:
            Number of pages
        """
        pdf_stream = io.BytesIO(file_content)
        pdf_reader = PyPDF2.PdfReader(pdf_stream)
        return len(pdf_reader.pages)

    @staticmethod
    async def extract_page(file_content: bytes, page_number: int) -> bytes:
        """
        Extract a specific page from a PDF.

        Args:
            file_content: PDF content as bytes
            page_number: Page number to extract (1-indexed)

        Returns:
            New PDF with only the specified page
        """
        pdf_stream = io.BytesIO(file_content)
        pdf_reader = PyPDF2.PdfReader(pdf_stream)

        if page_number < 1 or page_number > len(pdf_reader.pages):
            raise ValueError(f"Invalid page number: {page_number}")

        pdf_writer = PyPDF2.PdfWriter()
        pdf_writer.add_page(pdf_reader.pages[page_number - 1])

        output_stream = io.BytesIO()
        pdf_writer.write(output_stream)
        output_stream.seek(0)
        return output_stream.getvalue()

    @staticmethod
    async def merge_pdfs(pdf_files: List[bytes]) -> bytes:
        """
        Merge multiple PDFs into one.

        Args:
            pdf_files: List of PDF contents as bytes

        Returns:
            Merged PDF as bytes
        """
        pdf_writer = PyPDF2.PdfWriter()

        for pdf_content in pdf_files:
            pdf_stream = io.BytesIO(pdf_content)
            pdf_reader = PyPDF2.PdfReader(pdf_stream)

            for page in pdf_reader.pages:
                pdf_writer.add_page(page)

        output_stream = io.BytesIO()
        pdf_writer.write(output_stream)
        output_stream.seek(0)
        return output_stream.getvalue()

    @staticmethod
    async def add_content_to_pdf(file_content: bytes, new_content: str) -> bytes:
        """
        Add new content to an existing PDF (by creating a new PDF with original + new content).

        Args:
            file_content: Original PDF content
            new_content: New content to add

        Returns:
            New PDF with added content as bytes
        """
        # Extract existing text
        existing_text = await PDFHandler.extract_text(file_content)

        # Create new PDF with combined content
        combined_content = existing_text + "\n\n" + new_content
        return await PDFHandler.create_pdf(content=combined_content)
