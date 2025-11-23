#!/bin/bash

# Cloud AI Assistant Bridge - Quick Start Script

set -e

echo "========================================"
echo "Cloud AI Assistant Bridge - Quick Start"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed."
    echo "Please install Python 3.11 or higher."
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1-2)
echo "Found Python $PYTHON_VERSION"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install --quiet --upgrade pip
pip install --quiet -r requirements.txt

# Create .env if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env

    # Generate secure keys
    API_KEY=$(openssl rand -hex 32)
    SECRET_KEY=$(openssl rand -hex 32)

    # Update .env with generated keys
    sed -i.bak "s/your-secure-api-key-here/$API_KEY/" .env
    sed -i.bak "s/your-secret-key-for-jwt-here/$SECRET_KEY/" .env
    rm .env.bak 2>/dev/null || true

    echo ""
    echo "Generated new API keys in .env file"
    echo "Your API Key: $API_KEY"
    echo ""
    echo "IMPORTANT: Save this API key - you'll need it to make requests!"
    echo ""
fi

# Create storage directories
mkdir -p storage/documents storage/temp

echo ""
echo "========================================"
echo "Setup complete! Starting server..."
echo "========================================"
echo ""
echo "API Documentation: http://localhost:8000/docs"
echo "Health Check: http://localhost:8000/health"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Start the server
python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
