# Cloud AI Assistant Bridge

A high-performance, cloud-based Python application that acts as a bridge between conversational AI assistants (like ChatGPT) and common productivity tools. Speak to AI from your phone and let this service perform document operations, manage files, and interact with YouTube on your behalf.

## Features

- **Document Operations**
  - Create, read, and edit Word (.docx) documents
  - Create, read, and manage PDF files
  - Create, edit, and update PowerPoint (.pptx) presentations

- **YouTube Integration**
  - Get video and playlist information
  - Search for videos
  - Extract metadata and captions

- **Cloud Storage**
  - Local filesystem storage
  - AWS S3 support
  - Extensible storage backend

- **Security**
  - API key authentication
  - HTTPS support
  - Secure file storage

## Architecture

```
┌──────────────┐      ┌──────────────┐      ┌──────────────┐
│   Your       │      │    Cloud     │      │   Storage    │
│   Phone      │─────▶│    API       │─────▶│   (Local/S3) │
│  (ChatGPT)   │      │  (FastAPI)   │      │              │
└──────────────┘      └──────────────┘      └──────────────┘
                             │
                             ▼
                      ┌──────────────┐
                      │  Document    │
                      │  Handlers    │
                      │  (Word/PDF/  │
                      │   PowerPoint)│
                      └──────────────┘
```

## Quick Start

### Prerequisites

- Python 3.11+
- pip

### Local Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd MyVoiceAssistant
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Copy the example environment file
   cp .env.example .env

   # Edit .env and set your API key
   # Required: API_KEY=your-secure-api-key-here
   ```

5. **Run the application**
   ```bash
   python -m src.main

   # Or with uvicorn directly
   uvicorn src.main:app --reload
   ```

6. **Test the API**
   ```bash
   curl http://localhost:8000/health
   ```

## Cloud Deployment

### Option 1: Railway.app (Recommended)

1. **Install Railway CLI**
   ```bash
   npm i -g @railway/cli
   ```

2. **Login and initialize**
   ```bash
   railway login
   railway init
   ```

3. **Set environment variables**
   ```bash
   railway variables set API_KEY=your-secure-api-key-here
   railway variables set SECRET_KEY=your-secret-key-here
   railway variables set STORAGE_TYPE=local
   ```

4. **Deploy**
   ```bash
   railway up
   ```

Your app will be live at: `https://your-app.railway.app`

### Option 2: Render

1. **Create account at render.com**

2. **Create a new Web Service**
   - Connect your GitHub repository
   - Select `Python 3`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn src.main:app --host 0.0.0.0 --port $PORT`

3. **Set environment variables**
   - `API_KEY`: Your secure API key
   - `SECRET_KEY`: Your secret key
   - `STORAGE_TYPE`: `local`

4. **Deploy**
   - Render will automatically deploy from your main branch

### Option 3: Fly.io

1. **Install Fly CLI**
   ```bash
   curl -L https://fly.io/install.sh | sh
   ```

2. **Login and launch**
   ```bash
   fly auth login
   fly launch
   ```

3. **Set secrets**
   ```bash
   fly secrets set API_KEY=your-secure-api-key-here
   fly secrets set SECRET_KEY=your-secret-key-here
   ```

4. **Deploy**
   ```bash
   fly deploy
   ```

## API Documentation

### Authentication

All API endpoints (except `/` and `/health`) require authentication via API key in the header:

```
X-API-Key: your-api-key-here
```

### Interactive API Documentation

Once running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Postman Collection

Import `postman_collection.json` into Postman for a complete set of example requests.

## Example Use Cases with ChatGPT

Here are example prompts you can use with ChatGPT to control your cloud application:

### Word Documents

**Create a new document:**
> "Create a new Word document called 'MeetingNotes' with the title 'Team Meeting' and add the content 'Today we discussed Q1 goals'"

**Add content to existing document:**
> "Open my Word document called 'MeetingNotes' and add a paragraph: 'Action item: Review budget by Friday'"

**Update existing content:**
> "In the MeetingNotes document, replace 'Friday' with 'Thursday'"

**Add a heading:**
> "Add a heading 'Next Steps' to MeetingNotes"

**Add a table:**
> "Add a table to MeetingNotes with 3 rows and 2 columns containing task assignments"

### PDF Documents

**Create a PDF:**
> "Create a new PDF called 'Report' with title 'Monthly Report' and content 'Sales increased by 20%'"

**Read a PDF:**
> "Read the PDF called 'Report' and summarize the content"

**Extract specific page:**
> "Extract page 3 from the Report PDF"

**Merge PDFs:**
> "Merge Report1 and Report2 into a single PDF called CombinedReport"

### PowerPoint Presentations

**Create a presentation:**
> "Create a new PowerPoint presentation called 'PaymentArchitecture' with title 'Payment System Overview'"

**Add a slide:**
> "Add a slide to PaymentArchitecture titled 'System Components' with bullets: API Gateway, Payment Processor, Database"

**Update a slide:**
> "Update slide 3 of the PaymentArchitecture presentation to say 'Enhanced Security Features'"

**Add speaker notes:**
> "Add notes to slide 2 of PaymentArchitecture: 'Discuss scalability concerns'"

### YouTube

**Get video information:**
> "Get information about this YouTube video: https://www.youtube.com/watch?v=dQw4w9WgXcQ"

**Search for videos:**
> "Search YouTube for 'Python FastAPI tutorial' and show me the top 5 results"

**Get playlist info:**
> "Tell me about this YouTube playlist: [playlist URL]"

### File Management

**List all files:**
> "Show me all files in storage"

**Download a file:**
> "Send me the MeetingNotes document"

**Delete a file:**
> "Delete the old Report PDF"

## Configuration for ChatGPT Custom GPT

To integrate with ChatGPT, you can create a Custom GPT with the following configuration:

### Instructions for Custom GPT

```
You are an AI assistant that helps users manage documents and media through a cloud API.

When the user asks to create, read, update, or manage documents (Word, PDF, PowerPoint), YouTube videos, or files, you should:

1. Identify the operation they want to perform
2. Make the appropriate API call to: [YOUR_CLOUD_URL]
3. Use the API key in the X-API-Key header
4. Return the results in a user-friendly format

Available operations:
- Word documents: create, read, add paragraphs, add headings, update content, add tables
- PDFs: create, read, extract text, merge, extract pages
- PowerPoint: create, read, add slides, update slides, delete slides, add notes
- YouTube: get video info, search videos, get playlist info, get captions
- Files: list, download, delete, upload

Always confirm the operation was successful and summarize what was done.
```

### Actions Configuration

Add the OpenAPI schema from: `http://your-app-url/openapi.json`

Or manually configure actions for each endpoint using the Postman collection as reference.

## API Endpoints Reference

### Word Documents

- `POST /api/word/create` - Create new Word document
- `GET /api/word/read/{file_name}` - Read Word document
- `POST /api/word/add-paragraph` - Add paragraph
- `POST /api/word/add-heading` - Add heading
- `POST /api/word/update-content` - Find and replace text
- `POST /api/word/add-table` - Add table

### PDF Documents

- `POST /api/pdf/create` - Create new PDF
- `GET /api/pdf/read/{file_name}` - Read PDF
- `GET /api/pdf/extract-text/{file_name}` - Extract all text
- `POST /api/pdf/extract-page` - Extract specific page
- `POST /api/pdf/merge` - Merge multiple PDFs

### PowerPoint Presentations

- `POST /api/pptx/create` - Create new presentation
- `GET /api/pptx/read/{file_name}` - Read presentation
- `POST /api/pptx/add-slide` - Add new slide
- `POST /api/pptx/update-slide` - Update existing slide
- `POST /api/pptx/delete-slide` - Delete slide
- `POST /api/pptx/add-notes` - Add speaker notes

### YouTube

- `POST /api/youtube/video-info` - Get video information
- `POST /api/youtube/playlist-info` - Get playlist information
- `POST /api/youtube/search` - Search for videos
- `POST /api/youtube/captions` - Get video captions

### File Management

- `GET /api/files/list` - List all files
- `GET /api/files/download/{file_name}` - Download file
- `DELETE /api/files/delete/{file_name}` - Delete file
- `POST /api/files/upload` - Upload file

## Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `API_KEY` | API authentication key | - | Yes |
| `SECRET_KEY` | Secret key for encryption | - | Yes |
| `STORAGE_TYPE` | Storage backend (local/s3) | local | No |
| `STORAGE_PATH` | Local storage path | ./storage | No |
| `AWS_ACCESS_KEY_ID` | AWS access key (if using S3) | - | No |
| `AWS_SECRET_ACCESS_KEY` | AWS secret key (if using S3) | - | No |
| `S3_BUCKET_NAME` | S3 bucket name (if using S3) | - | No |
| `HOST` | Server host | 0.0.0.0 | No |
| `PORT` | Server port | 8000 | No |

## Running Tests

```bash
# Install dev dependencies
pip install -r requirements-dev.txt

# Run tests
pytest

# Run tests with coverage
pytest --cov=src tests/
```

## Performance Optimization

The application is optimized for free-tier cloud hosting:

- Async/await throughout for non-blocking I/O
- Minimal memory footprint
- Efficient document processing
- Lightweight FastAPI framework
- Automatic cold start optimization

## Security Best Practices

1. **Never commit `.env` file** - Always use environment variables
2. **Use strong API keys** - Generate with: `openssl rand -hex 32`
3. **Enable HTTPS** - Free-tier platforms provide automatic HTTPS
4. **Rotate keys regularly** - Update API keys periodically
5. **Limit file sizes** - Configure max upload sizes in production

## Troubleshooting

### Issue: API key not working

Check that you're including the header correctly:
```bash
curl -H "X-API-Key: your-key-here" http://localhost:8000/api/files/list
```

### Issue: Storage errors

Ensure the storage directory exists and has write permissions:
```bash
mkdir -p storage/documents storage/temp
```

### Issue: YouTube operations failing

Some YouTube operations may be rate-limited. Consider adding retry logic or using the official YouTube Data API.

## Future Enhancements

- [ ] Google Drive integration
- [ ] OneDrive/SharePoint support
- [ ] Audio transcription
- [ ] Document versioning
- [ ] Collaborative editing
- [ ] Web UI portal
- [ ] Webhook callbacks
- [ ] Advanced search
- [ ] OCR for scanned documents
- [ ] Email notifications

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

For issues and questions:
- Open an issue on GitHub
- Check existing documentation
- Review the Postman collection

## Acknowledgments

Built with:
- [FastAPI](https://fastapi.tiangolo.com/)
- [python-docx](https://python-docx.readthedocs.io/)
- [python-pptx](https://python-pptx.readthedocs.io/)
- [PyPDF2](https://pypdf2.readthedocs.io/)
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)

---

**Made with Claude Code** - Your AI-powered development assistant
