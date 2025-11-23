from docx import Document
from docx.shared import Pt, Inches
from typing import Optional, List, Dict
import io


class WordHandler:
    """Handler for Word document operations"""

    @staticmethod
    async def create_document(title: Optional[str] = None, content: Optional[str] = None) -> bytes:
        """
        Create a new Word document.

        Args:
            title: Optional title for the document
            content: Optional initial content

        Returns:
            Document as bytes
        """
        doc = Document()

        if title:
            heading = doc.add_heading(title, level=1)

        if content:
            doc.add_paragraph(content)

        # Save to bytes
        file_stream = io.BytesIO()
        doc.save(file_stream)
        file_stream.seek(0)
        return file_stream.getvalue()

    @staticmethod
    async def read_document(file_content: bytes) -> Dict[str, any]:
        """
        Read a Word document and extract its content.

        Args:
            file_content: Document content as bytes

        Returns:
            Dictionary with document structure
        """
        file_stream = io.BytesIO(file_content)
        doc = Document(file_stream)

        content = {
            "paragraphs": [],
            "tables": [],
            "full_text": ""
        }

        # Extract paragraphs
        for para in doc.paragraphs:
            if para.text.strip():
                content["paragraphs"].append({
                    "text": para.text,
                    "style": para.style.name
                })

        # Extract tables
        for table in doc.tables:
            table_data = []
            for row in table.rows:
                row_data = [cell.text for cell in row.cells]
                table_data.append(row_data)
            content["tables"].append(table_data)

        # Full text
        content["full_text"] = "\n".join([p.text for p in doc.paragraphs])

        return content

    @staticmethod
    async def add_paragraph(file_content: bytes, text: str, style: str = "Normal") -> bytes:
        """
        Add a paragraph to an existing document.

        Args:
            file_content: Original document content
            text: Text to add
            style: Paragraph style (default: Normal)

        Returns:
            Modified document as bytes
        """
        file_stream = io.BytesIO(file_content)
        doc = Document(file_stream)

        doc.add_paragraph(text, style=style)

        # Save to bytes
        output_stream = io.BytesIO()
        doc.save(output_stream)
        output_stream.seek(0)
        return output_stream.getvalue()

    @staticmethod
    async def add_heading(file_content: bytes, text: str, level: int = 1) -> bytes:
        """
        Add a heading to an existing document.

        Args:
            file_content: Original document content
            text: Heading text
            level: Heading level (1-9)

        Returns:
            Modified document as bytes
        """
        file_stream = io.BytesIO(file_content)
        doc = Document(file_stream)

        doc.add_heading(text, level=level)

        output_stream = io.BytesIO()
        doc.save(output_stream)
        output_stream.seek(0)
        return output_stream.getvalue()

    @staticmethod
    async def update_content(file_content: bytes, search_text: str, replace_text: str) -> bytes:
        """
        Find and replace text in a document.

        Args:
            file_content: Original document content
            search_text: Text to search for
            replace_text: Text to replace with

        Returns:
            Modified document as bytes
        """
        file_stream = io.BytesIO(file_content)
        doc = Document(file_stream)

        for para in doc.paragraphs:
            if search_text in para.text:
                # Replace text in runs to preserve formatting
                for run in para.runs:
                    if search_text in run.text:
                        run.text = run.text.replace(search_text, replace_text)

        # Also check tables
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for para in cell.paragraphs:
                        if search_text in para.text:
                            for run in para.runs:
                                if search_text in run.text:
                                    run.text = run.text.replace(search_text, replace_text)

        output_stream = io.BytesIO()
        doc.save(output_stream)
        output_stream.seek(0)
        return output_stream.getvalue()

    @staticmethod
    async def add_table(file_content: bytes, rows: int, cols: int, data: Optional[List[List[str]]] = None) -> bytes:
        """
        Add a table to an existing document.

        Args:
            file_content: Original document content
            rows: Number of rows
            cols: Number of columns
            data: Optional data to populate table

        Returns:
            Modified document as bytes
        """
        file_stream = io.BytesIO(file_content)
        doc = Document(file_stream)

        table = doc.add_table(rows=rows, cols=cols)
        table.style = 'Light Grid Accent 1'

        if data:
            for i, row_data in enumerate(data):
                if i < rows:
                    for j, cell_data in enumerate(row_data):
                        if j < cols:
                            table.rows[i].cells[j].text = str(cell_data)

        output_stream = io.BytesIO()
        doc.save(output_stream)
        output_stream.seek(0)
        return output_stream.getvalue()
