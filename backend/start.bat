@echo off
REM Windows startup script for ERP Smart Assistant

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║     ERP Smart Assistant - AI-Powered Migration Guide          ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed. Please install Python 3.9+ and try again.
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist venv (
    echo [INFO] Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
echo [INFO] Installing dependencies...
pip install -r requirements.txt

REM Check if .env file exists
if not exist .env (
    echo [INFO] Creating .env file from template...
    copy .env.example .env
    echo [WARNING] Please edit .env file and add your GEMINI_API_KEY
    pause
)

REM Check for Qdrant
echo.
echo [INFO] Checking Qdrant status...
curl http://localhost:6333/health >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Qdrant is not running locally at localhost:6333
    
    REM Check if Docker is installed
    docker --version >nul 2>&1
    if errorlevel 1 (
        echo.
        echo [ERROR] Docker is not installed or not accessible
        echo.
        echo Please choose one of these options:
        echo 1. Install Docker Desktop from https://www.docker.com/products/docker-desktop
        echo 2. Or run this command in a separate terminal:
        echo    docker run -d --name qdrant -p 6333:6333 -p 6334:6334 qdrant/qdrant:latest
        echo.
        pause
        exit /b 1
    ) else (
        REM Try to remove existing container if it exists
        docker rm -f qdrant >nul 2>&1
        
        echo [INFO] Starting Qdrant with Docker...
        docker run -d --name qdrant -p 6333:6333 -p 6334:6334 qdrant/qdrant:latest
        if errorlevel 1 (
            echo [ERROR] Failed to start Qdrant container. Make sure Docker daemon is running.
            pause
            exit /b 1
        )
        
        echo [INFO] Waiting for Qdrant to start...
        timeout /t 5 /nobreak
    )
)


REM Start the API server
echo.
echo [INFO] Starting ERP Smart Assistant API...
echo [INFO] Server will be available at http://localhost:8000
echo [INFO] API Documentation: http://localhost:8000/docs
echo.

cd src
python -m uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload

pause
