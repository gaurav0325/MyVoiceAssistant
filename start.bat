@echo off
REM Cloud AI Assistant Bridge - Quick Start Script for Windows

echo ========================================
echo Cloud AI Assistant Bridge - Quick Start
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed.
    echo Please install Python 3.11 or higher from python.org
    pause
    exit /b 1
)

echo Found Python
python --version

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install --quiet --upgrade pip
pip install --quiet -r requirements.txt

REM Create .env if it doesn't exist
if not exist ".env" (
    echo Creating .env file...
    copy .env.example .env

    echo.
    echo IMPORTANT: Please edit .env file and set your API_KEY and SECRET_KEY
    echo You can generate secure keys at: https://www.random.org/strings/
    echo.
)

REM Create storage directories
if not exist "storage\documents" mkdir storage\documents
if not exist "storage\temp" mkdir storage\temp

echo.
echo ========================================
echo Setup complete! Starting server...
echo ========================================
echo.
echo API Documentation: http://localhost:8000/docs
echo Health Check: http://localhost:8000/health
echo.
echo Press Ctrl+C to stop the server
echo.

REM Start the server
python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
