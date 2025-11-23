from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


# Word Document Models
class CreateWordDocumentRequest(BaseModel):
    file_name: str = Field(..., description="Name of the document file")
    title: Optional[str] = Field(None, description="Document title")
    content: Optional[str] = Field(None, description="Initial content")


class AddParagraphRequest(BaseModel):
    file_name: str = Field(..., description="Name of the document file")
    text: str = Field(..., description="Paragraph text to add")
    style: str = Field("Normal", description="Paragraph style")


class AddHeadingRequest(BaseModel):
    file_name: str = Field(..., description="Name of the document file")
    text: str = Field(..., description="Heading text")
    level: int = Field(1, description="Heading level (1-9)")


class UpdateWordContentRequest(BaseModel):
    file_name: str = Field(..., description="Name of the document file")
    search_text: str = Field(..., description="Text to search for")
    replace_text: str = Field(..., description="Text to replace with")


class AddTableRequest(BaseModel):
    file_name: str = Field(..., description="Name of the document file")
    rows: int = Field(..., description="Number of rows")
    cols: int = Field(..., description="Number of columns")
    data: Optional[List[List[str]]] = Field(None, description="Table data")


# PDF Models
class CreatePDFRequest(BaseModel):
    file_name: str = Field(..., description="Name of the PDF file")
    title: Optional[str] = Field(None, description="PDF title")
    content: Optional[str] = Field(None, description="Initial content")


class ExtractPDFPageRequest(BaseModel):
    file_name: str = Field(..., description="Name of the PDF file")
    page_number: int = Field(..., description="Page number to extract (1-indexed)")


class MergePDFsRequest(BaseModel):
    file_names: List[str] = Field(..., description="List of PDF file names to merge")
    output_name: str = Field(..., description="Name for the merged PDF")


class AddPDFContentRequest(BaseModel):
    file_name: str = Field(..., description="Name of the PDF file")
    content: str = Field(..., description="Content to add")


# PowerPoint Models
class CreatePresentationRequest(BaseModel):
    file_name: str = Field(..., description="Name of the presentation file")
    title: Optional[str] = Field(None, description="Title for the first slide")


class AddSlideRequest(BaseModel):
    file_name: str = Field(..., description="Name of the presentation file")
    title: str = Field(..., description="Slide title")
    content: Optional[List[str]] = Field(None, description="Slide content (bullet points)")
    layout_index: int = Field(1, description="Slide layout index")


class UpdateSlideRequest(BaseModel):
    file_name: str = Field(..., description="Name of the presentation file")
    slide_number: int = Field(..., description="Slide number to update (1-indexed)")
    title: Optional[str] = Field(None, description="New slide title")
    content: Optional[List[str]] = Field(None, description="New slide content")


class DeleteSlideRequest(BaseModel):
    file_name: str = Field(..., description="Name of the presentation file")
    slide_number: int = Field(..., description="Slide number to delete (1-indexed)")


class AddSlideNotesRequest(BaseModel):
    file_name: str = Field(..., description="Name of the presentation file")
    slide_number: int = Field(..., description="Slide number (1-indexed)")
    notes: str = Field(..., description="Notes text")


# YouTube Models
class YouTubeURLRequest(BaseModel):
    url: str = Field(..., description="YouTube video or playlist URL")


class YouTubeSearchRequest(BaseModel):
    query: str = Field(..., description="Search query")
    max_results: int = Field(10, description="Maximum number of results")


class YouTubeCaptionsRequest(BaseModel):
    url: str = Field(..., description="YouTube video URL")
    language: str = Field("en", description="Language code for captions")


# Generic Response Models
class SuccessResponse(BaseModel):
    success: bool = True
    message: str
    data: Optional[Dict[str, Any]] = None


class ErrorResponse(BaseModel):
    success: bool = False
    error: str
    details: Optional[str] = None
