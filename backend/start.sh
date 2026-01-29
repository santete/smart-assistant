#!/bin/bash
# Linux/Mac startup script for ERP Smart Assistant

echo ""
echo "╔════════════════════════════════════════════════════════════════╗"
echo "║     ERP Smart Assistant - AI-Powered Migration Guide          ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is not installed. Please install Python 3.9+ and try again."
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "[INFO] Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "[INFO] Installing dependencies..."
pip install -r requirements.txt

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "[INFO] Creating .env file from template..."
    cp .env.example .env
    echo "[WARNING] Please edit .env file and add your GEMINI_API_KEY"
    read -p "Press enter to continue..."
fi

# Check for Qdrant
echo ""
echo "[INFO] Checking Qdrant status..."
if ! curl -s http://localhost:6333/health > /dev/null; then
    echo "[WARNING] Qdrant is not running locally at localhost:6333"
    echo "[INFO] Starting Qdrant with Docker..."
    docker run -d --name qdrant -p 6333:6333 -p 6334:6334 qdrant/qdrant:latest
    echo "[INFO] Waiting for Qdrant to start..."
    sleep 3
fi

# Start the API server
echo ""
echo "[INFO] Starting ERP Smart Assistant API..."
echo "[INFO] Server will be available at http://localhost:8000"
echo "[INFO] API Documentation: http://localhost:8000/docs"
echo ""

cd src
python -m uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload
