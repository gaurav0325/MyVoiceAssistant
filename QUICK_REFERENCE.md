# Quick Reference Card

## Essential Commands

### Local Development

```bash
# Start server
./start.sh  # Linux/Mac
start.bat   # Windows

# Or manually
python -m uvicorn src.main:app --reload

# Run tests
pytest
```

### API Endpoints

Base URL: `http://localhost:8000` (local) or `https://your-app.onrender.com` (deployed)

All endpoints require header: `X-API-Key: your-api-key-here`

#### Word Documents

| Method | Endpoint | Body | Description |
|--------|----------|------|-------------|
| POST | `/api/word/create` | `{file_name, title, content}` | Create new document |
| GET | `/api/word/read/{name}` | - | Read document |
| POST | `/api/word/add-paragraph` | `{file_name, text, style}` | Add paragraph |
| POST | `/api/word/add-heading` | `{file_name, text, level}` | Add heading |
| POST | `/api/word/update-content` | `{file_name, search_text, replace_text}` | Find & replace |
| POST | `/api/word/add-table` | `{file_name, rows, cols, data}` | Add table |

#### PDF Documents

| Method | Endpoint | Body | Description |
|--------|----------|------|-------------|
| POST | `/api/pdf/create` | `{file_name, title, content}` | Create PDF |
| GET | `/api/pdf/read/{name}` | - | Read PDF |
| GET | `/api/pdf/extract-text/{name}` | - | Extract text |
| POST | `/api/pdf/extract-page` | `{file_name, page_number}` | Extract page |
| POST | `/api/pdf/merge` | `{file_names[], output_name}` | Merge PDFs |

#### PowerPoint

| Method | Endpoint | Body | Description |
|--------|----------|------|-------------|
| POST | `/api/pptx/create` | `{file_name, title}` | Create presentation |
| GET | `/api/pptx/read/{name}` | - | Read presentation |
| POST | `/api/pptx/add-slide` | `{file_name, title, content[]}` | Add slide |
| POST | `/api/pptx/update-slide` | `{file_name, slide_number, title, content[]}` | Update slide |
| POST | `/api/pptx/delete-slide` | `{file_name, slide_number}` | Delete slide |
| POST | `/api/pptx/add-notes` | `{file_name, slide_number, notes}` | Add notes |

#### YouTube

| Method | Endpoint | Body | Description |
|--------|----------|------|-------------|
| POST | `/api/youtube/video-info` | `{url}` | Get video info |
| POST | `/api/youtube/playlist-info` | `{url}` | Get playlist info |
| POST | `/api/youtube/search` | `{query, max_results}` | Search videos |
| POST | `/api/youtube/captions` | `{url, language}` | Get captions |

#### File Management

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/files/list` | List all files |
| GET | `/api/files/download/{name}` | Download file |
| DELETE | `/api/files/delete/{name}` | Delete file |
| POST | `/api/files/upload` | Upload file (multipart/form-data) |

## cURL Examples

### Create Word Document
```bash
curl -X POST http://localhost:8000/api/word/create \
  -H "X-API-Key: your-key" \
  -H "Content-Type: application/json" \
  -d '{"file_name": "Test", "title": "My Document", "content": "Hello World"}'
```

### Read Document
```bash
curl -X GET http://localhost:8000/api/word/read/Test \
  -H "X-API-Key: your-key"
```

### List Files
```bash
curl -X GET http://localhost:8000/api/files/list \
  -H "X-API-Key: your-key"
```

### Search YouTube
```bash
curl -X POST http://localhost:8000/api/youtube/search \
  -H "X-API-Key: your-key" \
  -H "Content-Type: application/json" \
  -d '{"query": "python tutorial", "max_results": 5}'
```

## Environment Variables

```env
# Required
API_KEY=your-secure-api-key-here
SECRET_KEY=your-secret-key-here

# Storage (optional)
STORAGE_TYPE=local          # or s3
STORAGE_PATH=./storage      # for local

# AWS (if using S3)
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
S3_BUCKET_NAME=your-bucket

# Server (optional)
HOST=0.0.0.0
PORT=8000
DEBUG=False
```

## Deployment Quick Start

### Railway
```bash
railway login
railway init
railway variables set API_KEY=your-key
railway up
```

### Render
1. Connect GitHub repo
2. Set environment variables
3. Deploy automatically

### Fly.io
```bash
fly auth login
fly launch
fly secrets set API_KEY=your-key
fly deploy
```

## ChatGPT Prompts

### Documents
- "Create a Word document called MeetingNotes"
- "Add a paragraph to MeetingNotes: Discuss Q1 goals"
- "Update MeetingNotes, replace 'Friday' with 'Monday'"
- "Show me what's in the Report PDF"

### Presentations
- "Create a presentation called Q1Results"
- "Add a slide titled 'Revenue' with bullets: 20% growth, New markets"
- "Update slide 3 of Q1Results"

### YouTube
- "Find Python tutorials on YouTube"
- "Get info about this video: [URL]"
- "Search for FastAPI videos"

### Files
- "List my files"
- "Delete old Report PDF"
- "What documents do I have?"

## Troubleshooting

### Problem: 401 Unauthorized
**Solution**: Check API key header: `X-API-Key: your-key`

### Problem: File not found
**Solution**: List files first, use exact file name including extension

### Problem: Server won't start
**Solution**:
```bash
# Check port availability
lsof -i :8000  # Linux/Mac
netstat -ano | findstr :8000  # Windows

# Use different port
uvicorn src.main:app --port 8001
```

### Problem: Dependencies fail to install
**Solution**:
```bash
# Update pip
pip install --upgrade pip

# Install one by one
pip install fastapi
pip install uvicorn
# etc.
```

## Testing

```bash
# All tests
pytest

# With coverage
pytest --cov=src

# Specific test
pytest tests/test_word_handler.py

# Verbose
pytest -v
```

## Documentation URLs

- API Docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
- OpenAPI: `http://localhost:8000/openapi.json`
- Health: `http://localhost:8000/health`

## File Locations

- **Config**: `src/config.py`
- **Main App**: `src/main.py`
- **Handlers**: `src/handlers/`
- **Storage**: `src/storage/`
- **Tests**: `tests/`
- **Docs**: `*.md` files

## Useful Commands

```bash
# Generate secure API key
openssl rand -hex 32

# Check Python version
python --version

# Activate virtual environment
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Freeze dependencies
pip freeze > requirements.txt

# Run in background (Linux/Mac)
nohup uvicorn src.main:app &

# Check logs (if deployed)
railway logs       # Railway
fly logs           # Fly.io
```

## Common File Extensions

- Word: `.docx`
- PDF: `.pdf`
- PowerPoint: `.pptx`

## HTTP Status Codes

- `200` - Success
- `401` - Unauthorized (invalid API key)
- `404` - Not Found (file doesn't exist)
- `500` - Server Error (check logs)

## Support Resources

- Full README: `README.md`
- Deployment Guide: `DEPLOYMENT.md`
- ChatGPT Integration: `CHATGPT_INTEGRATION.md`
- Contributing: `CONTRIBUTING.md`
- Project Summary: `PROJECT_SUMMARY.md`

---

**Tip**: Bookmark this page for quick reference!
