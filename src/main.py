from fastapi import FastAPI, HTTPException, Depends, status, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response, StreamingResponse
from typing import List
import io

from src.config import settings
from src.auth import verify_api_key
from src.models import *
from src.handlers import WordHandler, PDFHandler, PowerPointHandler, YouTubeHandler
from src.storage import storage

# Initialize FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Cloud AI Assistant Bridge - API for document processing and YouTube integration"
)

# CORS middleware
origins = settings.allowed_origins.split(",") if settings.allowed_origins != "*" else ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check endpoint (no authentication required)
@app.get("/", tags=["Health"])
async def root():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "app": settings.app_name,
        "version": settings.app_version
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "storage": settings.storage_type,
        "app": settings.app_name,
        "version": settings.app_version
    }


# ============================================================================
# WORD DOCUMENT ENDPOINTS
# ============================================================================

@app.post("/api/word/create", response_model=SuccessResponse, tags=["Word Documents"])
async def create_word_document(
    request: CreateWordDocumentRequest,
    api_key: str = Depends(verify_api_key)
):
    """Create a new Word document"""
    try:
        content = await WordHandler.create_document(
            title=request.title,
            content=request.content
        )

        file_name = request.file_name if request.file_name.endswith('.docx') else f"{request.file_name}.docx"
        await storage.save_file(file_name, content, "application/vnd.openxmlformats-officedocument.wordprocessingml.document")

        return SuccessResponse(
            message="Word document created successfully",
            data={"file_name": file_name}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/word/read/{file_name}", tags=["Word Documents"])
async def read_word_document(
    file_name: str,
    api_key: str = Depends(verify_api_key)
):
    """Read and extract content from a Word document"""
    try:
        file_name = file_name if file_name.endswith('.docx') else f"{file_name}.docx"
        content = await storage.get_file(file_name)
        document_data = await WordHandler.read_document(content)

        return SuccessResponse(
            message="Document read successfully",
            data=document_data
        )
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Document not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/word/add-paragraph", response_model=SuccessResponse, tags=["Word Documents"])
async def add_paragraph_to_word(
    request: AddParagraphRequest,
    api_key: str = Depends(verify_api_key)
):
    """Add a paragraph to an existing Word document"""
    try:
        file_name = request.file_name if request.file_name.endswith('.docx') else f"{request.file_name}.docx"
        original_content = await storage.get_file(file_name)
        updated_content = await WordHandler.add_paragraph(original_content, request.text, request.style)
        await storage.save_file(file_name, updated_content, "application/vnd.openxmlformats-officedocument.wordprocessingml.document")

        return SuccessResponse(message="Paragraph added successfully")
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Document not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/word/add-heading", response_model=SuccessResponse, tags=["Word Documents"])
async def add_heading_to_word(
    request: AddHeadingRequest,
    api_key: str = Depends(verify_api_key)
):
    """Add a heading to an existing Word document"""
    try:
        file_name = request.file_name if request.file_name.endswith('.docx') else f"{request.file_name}.docx"
        original_content = await storage.get_file(file_name)
        updated_content = await WordHandler.add_heading(original_content, request.text, request.level)
        await storage.save_file(file_name, updated_content, "application/vnd.openxmlformats-officedocument.wordprocessingml.document")

        return SuccessResponse(message="Heading added successfully")
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Document not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/word/update-content", response_model=SuccessResponse, tags=["Word Documents"])
async def update_word_content(
    request: UpdateWordContentRequest,
    api_key: str = Depends(verify_api_key)
):
    """Find and replace text in a Word document"""
    try:
        file_name = request.file_name if request.file_name.endswith('.docx') else f"{request.file_name}.docx"
        original_content = await storage.get_file(file_name)
        updated_content = await WordHandler.update_content(original_content, request.search_text, request.replace_text)
        await storage.save_file(file_name, updated_content, "application/vnd.openxmlformats-officedocument.wordprocessingml.document")

        return SuccessResponse(message="Content updated successfully")
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Document not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/word/add-table", response_model=SuccessResponse, tags=["Word Documents"])
async def add_table_to_word(
    request: AddTableRequest,
    api_key: str = Depends(verify_api_key)
):
    """Add a table to a Word document"""
    try:
        file_name = request.file_name if request.file_name.endswith('.docx') else f"{request.file_name}.docx"
        original_content = await storage.get_file(file_name)
        updated_content = await WordHandler.add_table(original_content, request.rows, request.cols, request.data)
        await storage.save_file(file_name, updated_content, "application/vnd.openxmlformats-officedocument.wordprocessingml.document")

        return SuccessResponse(message="Table added successfully")
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Document not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# PDF ENDPOINTS
# ============================================================================

@app.post("/api/pdf/create", response_model=SuccessResponse, tags=["PDF Documents"])
async def create_pdf_document(
    request: CreatePDFRequest,
    api_key: str = Depends(verify_api_key)
):
    """Create a new PDF document"""
    try:
        content = await PDFHandler.create_pdf(
            title=request.title,
            content=request.content
        )

        file_name = request.file_name if request.file_name.endswith('.pdf') else f"{request.file_name}.pdf"
        await storage.save_file(file_name, content, "application/pdf")

        return SuccessResponse(
            message="PDF created successfully",
            data={"file_name": file_name}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/pdf/read/{file_name}", tags=["PDF Documents"])
async def read_pdf_document(
    file_name: str,
    api_key: str = Depends(verify_api_key)
):
    """Read and extract content from a PDF"""
    try:
        file_name = file_name if file_name.endswith('.pdf') else f"{file_name}.pdf"
        content = await storage.get_file(file_name)
        pdf_data = await PDFHandler.read_pdf(content)

        return SuccessResponse(
            message="PDF read successfully",
            data=pdf_data
        )
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="PDF not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/pdf/extract-text/{file_name}", tags=["PDF Documents"])
async def extract_pdf_text(
    file_name: str,
    api_key: str = Depends(verify_api_key)
):
    """Extract all text from a PDF"""
    try:
        file_name = file_name if file_name.endswith('.pdf') else f"{file_name}.pdf"
        content = await storage.get_file(file_name)
        text = await PDFHandler.extract_text(content)

        return SuccessResponse(
            message="Text extracted successfully",
            data={"text": text}
        )
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="PDF not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/pdf/extract-page", tags=["PDF Documents"])
async def extract_pdf_page(
    request: ExtractPDFPageRequest,
    api_key: str = Depends(verify_api_key)
):
    """Extract a specific page from a PDF"""
    try:
        file_name = request.file_name if request.file_name.endswith('.pdf') else f"{request.file_name}.pdf"
        content = await storage.get_file(file_name)
        page_content = await PDFHandler.extract_page(content, request.page_number)

        output_name = f"{request.file_name}_page_{request.page_number}.pdf"
        await storage.save_file(output_name, page_content, "application/pdf")

        return SuccessResponse(
            message="Page extracted successfully",
            data={"output_file": output_name}
        )
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="PDF not found")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/pdf/merge", tags=["PDF Documents"])
async def merge_pdfs(
    request: MergePDFsRequest,
    api_key: str = Depends(verify_api_key)
):
    """Merge multiple PDFs into one"""
    try:
        pdf_contents = []
        for file_name in request.file_names:
            file_name = file_name if file_name.endswith('.pdf') else f"{file_name}.pdf"
            content = await storage.get_file(file_name)
            pdf_contents.append(content)

        merged_content = await PDFHandler.merge_pdfs(pdf_contents)

        output_name = request.output_name if request.output_name.endswith('.pdf') else f"{request.output_name}.pdf"
        await storage.save_file(output_name, merged_content, "application/pdf")

        return SuccessResponse(
            message="PDFs merged successfully",
            data={"output_file": output_name}
        )
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# POWERPOINT ENDPOINTS
# ============================================================================

@app.post("/api/pptx/create", response_model=SuccessResponse, tags=["PowerPoint Presentations"])
async def create_presentation(
    request: CreatePresentationRequest,
    api_key: str = Depends(verify_api_key)
):
    """Create a new PowerPoint presentation"""
    try:
        content = await PowerPointHandler.create_presentation(title=request.title)

        file_name = request.file_name if request.file_name.endswith('.pptx') else f"{request.file_name}.pptx"
        await storage.save_file(file_name, content, "application/vnd.openxmlformats-officedocument.presentationml.presentation")

        return SuccessResponse(
            message="Presentation created successfully",
            data={"file_name": file_name}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/pptx/read/{file_name}", tags=["PowerPoint Presentations"])
async def read_presentation(
    file_name: str,
    api_key: str = Depends(verify_api_key)
):
    """Read and extract content from a PowerPoint presentation"""
    try:
        file_name = file_name if file_name.endswith('.pptx') else f"{file_name}.pptx"
        content = await storage.get_file(file_name)
        pptx_data = await PowerPointHandler.read_presentation(content)

        return SuccessResponse(
            message="Presentation read successfully",
            data=pptx_data
        )
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Presentation not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/pptx/add-slide", response_model=SuccessResponse, tags=["PowerPoint Presentations"])
async def add_slide(
    request: AddSlideRequest,
    api_key: str = Depends(verify_api_key)
):
    """Add a new slide to a presentation"""
    try:
        file_name = request.file_name if request.file_name.endswith('.pptx') else f"{request.file_name}.pptx"
        original_content = await storage.get_file(file_name)
        updated_content = await PowerPointHandler.add_slide(
            original_content,
            request.title,
            request.content,
            request.layout_index
        )
        await storage.save_file(file_name, updated_content, "application/vnd.openxmlformats-officedocument.presentationml.presentation")

        return SuccessResponse(message="Slide added successfully")
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Presentation not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/pptx/update-slide", response_model=SuccessResponse, tags=["PowerPoint Presentations"])
async def update_slide(
    request: UpdateSlideRequest,
    api_key: str = Depends(verify_api_key)
):
    """Update an existing slide in a presentation"""
    try:
        file_name = request.file_name if request.file_name.endswith('.pptx') else f"{request.file_name}.pptx"
        original_content = await storage.get_file(file_name)
        updated_content = await PowerPointHandler.update_slide(
            original_content,
            request.slide_number,
            request.title,
            request.content
        )
        await storage.save_file(file_name, updated_content, "application/vnd.openxmlformats-officedocument.presentationml.presentation")

        return SuccessResponse(message="Slide updated successfully")
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Presentation not found")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/pptx/delete-slide", response_model=SuccessResponse, tags=["PowerPoint Presentations"])
async def delete_slide(
    request: DeleteSlideRequest,
    api_key: str = Depends(verify_api_key)
):
    """Delete a slide from a presentation"""
    try:
        file_name = request.file_name if request.file_name.endswith('.pptx') else f"{request.file_name}.pptx"
        original_content = await storage.get_file(file_name)
        updated_content = await PowerPointHandler.delete_slide(original_content, request.slide_number)
        await storage.save_file(file_name, updated_content, "application/vnd.openxmlformats-officedocument.presentationml.presentation")

        return SuccessResponse(message="Slide deleted successfully")
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Presentation not found")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/pptx/add-notes", response_model=SuccessResponse, tags=["PowerPoint Presentations"])
async def add_slide_notes(
    request: AddSlideNotesRequest,
    api_key: str = Depends(verify_api_key)
):
    """Add or update notes for a slide"""
    try:
        file_name = request.file_name if request.file_name.endswith('.pptx') else f"{request.file_name}.pptx"
        original_content = await storage.get_file(file_name)
        updated_content = await PowerPointHandler.add_notes(
            original_content,
            request.slide_number,
            request.notes
        )
        await storage.save_file(file_name, updated_content, "application/vnd.openxmlformats-officedocument.presentationml.presentation")

        return SuccessResponse(message="Notes added successfully")
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Presentation not found")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# YOUTUBE ENDPOINTS
# ============================================================================

@app.post("/api/youtube/video-info", tags=["YouTube"])
async def get_youtube_video_info(
    request: YouTubeURLRequest,
    api_key: str = Depends(verify_api_key)
):
    """Get information about a YouTube video"""
    try:
        if not YouTubeHandler.validate_url(request.url):
            raise HTTPException(status_code=400, detail="Invalid YouTube URL")

        info = await YouTubeHandler.get_video_info(request.url)
        return SuccessResponse(
            message="Video info retrieved successfully",
            data=info
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/youtube/playlist-info", tags=["YouTube"])
async def get_youtube_playlist_info(
    request: YouTubeURLRequest,
    api_key: str = Depends(verify_api_key)
):
    """Get information about a YouTube playlist"""
    try:
        if not YouTubeHandler.validate_url(request.url):
            raise HTTPException(status_code=400, detail="Invalid YouTube URL")

        info = await YouTubeHandler.get_playlist_info(request.url)
        return SuccessResponse(
            message="Playlist info retrieved successfully",
            data=info
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/youtube/search", tags=["YouTube"])
async def search_youtube(
    request: YouTubeSearchRequest,
    api_key: str = Depends(verify_api_key)
):
    """Search for YouTube videos"""
    try:
        results = await YouTubeHandler.search_videos(request.query, request.max_results)
        return SuccessResponse(
            message="Search completed successfully",
            data={"results": results, "count": len(results)}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/youtube/captions", tags=["YouTube"])
async def get_youtube_captions(
    request: YouTubeCaptionsRequest,
    api_key: str = Depends(verify_api_key)
):
    """Get captions for a YouTube video"""
    try:
        if not YouTubeHandler.validate_url(request.url):
            raise HTTPException(status_code=400, detail="Invalid YouTube URL")

        captions = await YouTubeHandler.get_video_captions(request.url, request.language)
        return SuccessResponse(
            message="Captions retrieved successfully",
            data={"captions": captions}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# FILE MANAGEMENT ENDPOINTS
# ============================================================================

@app.get("/api/files/list", tags=["File Management"])
async def list_files(
    prefix: str = None,
    api_key: str = Depends(verify_api_key)
):
    """List all files in storage"""
    try:
        files = await storage.list_files(prefix)
        return SuccessResponse(
            message="Files listed successfully",
            data={"files": files, "count": len(files)}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/api/files/delete/{file_name}", tags=["File Management"])
async def delete_file(
    file_name: str,
    api_key: str = Depends(verify_api_key)
):
    """Delete a file from storage"""
    try:
        success = await storage.delete_file(file_name)
        if success:
            return SuccessResponse(message="File deleted successfully")
        else:
            raise HTTPException(status_code=404, detail="File not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/files/download/{file_name}", tags=["File Management"])
async def download_file(
    file_name: str,
    api_key: str = Depends(verify_api_key)
):
    """Download a file from storage"""
    try:
        content = await storage.get_file(file_name)

        # Determine content type
        content_type = "application/octet-stream"
        if file_name.endswith('.docx'):
            content_type = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        elif file_name.endswith('.pdf'):
            content_type = "application/pdf"
        elif file_name.endswith('.pptx'):
            content_type = "application/vnd.openxmlformats-officedocument.presentationml.presentation"

        return Response(
            content=content,
            media_type=content_type,
            headers={"Content-Disposition": f"attachment; filename={file_name}"}
        )
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="File not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/files/upload", tags=["File Management"])
async def upload_file(
    file: UploadFile = File(...),
    api_key: str = Depends(verify_api_key)
):
    """Upload a file to storage"""
    try:
        content = await file.read()
        await storage.save_file(file.filename, content, file.content_type or "application/octet-stream")

        return SuccessResponse(
            message="File uploaded successfully",
            data={"file_name": file.filename}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
