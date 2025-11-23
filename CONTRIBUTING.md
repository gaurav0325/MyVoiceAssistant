# Contributing to Cloud AI Assistant Bridge

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/your-username/MyVoiceAssistant.git`
3. Create a virtual environment: `python -m venv venv`
4. Activate it: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
5. Install dependencies: `pip install -r requirements.txt -r requirements-dev.txt`
6. Create a branch: `git checkout -b feature/your-feature-name`

## Development Workflow

### Running Locally

```bash
# Start the development server
python -m uvicorn src.main:app --reload

# Or use the quick start script
./start.sh  # Linux/Mac
start.bat   # Windows
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src tests/

# Run specific test file
pytest tests/test_word_handler.py
```

### Code Style

We follow PEP 8 guidelines. Before submitting:

```bash
# Install black and flake8
pip install black flake8

# Format code
black src/ tests/

# Check for issues
flake8 src/ tests/
```

## Project Structure

```
MyVoiceAssistant/
├── src/
│   ├── handlers/           # Document and YouTube handlers
│   ├── storage/           # Storage abstraction layer
│   ├── auth.py            # Authentication logic
│   ├── config.py          # Configuration management
│   ├── main.py            # FastAPI application
│   └── models.py          # Pydantic models
├── tests/                 # Unit and integration tests
├── requirements.txt       # Production dependencies
├── requirements-dev.txt   # Development dependencies
└── README.md             # Main documentation
```

## Adding New Features

### 1. Document Handler

To add support for a new document type:

```python
# src/handlers/new_handler.py
class NewDocumentHandler:
    @staticmethod
    async def create_document(title: str) -> bytes:
        # Implementation
        pass

    @staticmethod
    async def read_document(file_content: bytes) -> dict:
        # Implementation
        pass
```

### 2. Storage Backend

To add a new storage backend:

```python
# src/storage/new_storage.py
from src.storage.base import StorageBase

class NewStorage(StorageBase):
    async def save_file(self, file_name: str, file_content: bytes, content_type: str) -> str:
        # Implementation
        pass
    # Implement other required methods...
```

### 3. API Endpoint

To add a new endpoint:

```python
# src/main.py
@app.post("/api/new-endpoint", tags=["Category"])
async def new_endpoint(
    request: RequestModel,
    api_key: str = Depends(verify_api_key)
):
    """Endpoint description"""
    try:
        # Implementation
        return SuccessResponse(message="Success")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

## Testing Guidelines

### Unit Tests

```python
import pytest
from src.handlers.word_handler import WordHandler

@pytest.mark.asyncio
async def test_feature():
    """Test description"""
    result = await WordHandler.create_document(title="Test")
    assert result is not None
```

### Integration Tests

Test the full API flow:

```python
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_endpoint():
    response = client.post(
        "/api/word/create",
        headers={"X-API-Key": "test-key"},
        json={"file_name": "test", "title": "Test"}
    )
    assert response.status_code == 200
```

## Documentation

### Code Comments

- Add docstrings to all functions and classes
- Use clear, descriptive variable names
- Comment complex logic

### API Documentation

FastAPI auto-generates docs, but ensure:
- Pydantic models have descriptions
- Endpoints have clear summary and description
- Examples are provided where helpful

## Commit Guidelines

### Commit Message Format

```
type(scope): subject

body (optional)

footer (optional)
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**
```
feat(word): add table merging functionality
fix(pdf): resolve page extraction bug
docs(readme): update deployment instructions
```

## Pull Request Process

1. **Update Documentation**
   - Update README.md if needed
   - Add docstrings to new functions
   - Update API documentation

2. **Add Tests**
   - Write tests for new features
   - Ensure all tests pass
   - Maintain or improve code coverage

3. **Update Changelog**
   - Add entry to CHANGELOG.md (if it exists)
   - Describe your changes

4. **Create Pull Request**
   - Clear title and description
   - Reference related issues
   - Add screenshots for UI changes

5. **Code Review**
   - Address reviewer feedback
   - Keep discussions focused and respectful

## Feature Requests

To request a feature:

1. Check existing issues
2. Create a new issue with:
   - Clear description
   - Use case
   - Expected behavior
   - Potential implementation approach

## Bug Reports

When reporting bugs, include:

1. **Description**: Clear and concise
2. **Steps to Reproduce**:
   ```
   1. Call endpoint X
   2. With parameters Y
   3. See error Z
   ```
3. **Expected Behavior**: What should happen
4. **Actual Behavior**: What actually happens
5. **Environment**:
   - OS
   - Python version
   - Deployment platform
6. **Logs**: Relevant error messages

## Code Review Checklist

Before submitting:

- [ ] Code follows project style
- [ ] All tests pass
- [ ] New tests added for new features
- [ ] Documentation updated
- [ ] No unnecessary dependencies added
- [ ] Environment variables documented
- [ ] Security considerations addressed
- [ ] Performance impact considered

## Security

If you discover a security issue:

1. **DO NOT** open a public issue
2. Email security details privately
3. Allow time for patch before disclosure

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Questions?

- Check existing documentation
- Review closed issues
- Open a discussion issue
- Contact maintainers

## Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Project documentation

Thank you for contributing!
