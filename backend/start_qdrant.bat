@echo off
REM Quick script to start Qdrant for local development

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║                    Starting Qdrant Vector DB                   ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.

REM Check if Docker is installed
docker --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Docker is not installed or not accessible.
    echo.
    echo Please install Docker Desktop from:
    echo https://www.docker.com/products/docker-desktop
    echo.
    echo After installation, restart your computer and try again.
    pause
    exit /b 1
)

echo [INFO] Checking if Qdrant is already running...
docker ps | findstr qdrant >nul 2>&1
if errorlevel 0 (
    docker ps | findstr qdrant >nul 2>&1
    if not errorlevel 1 (
        echo [INFO] Qdrant is already running!
        pause
        exit /b 0
    )
)

echo [INFO] Cleaning up old Qdrant containers...
docker rm -f qdrant >nul 2>&1

echo [INFO] Starting Qdrant container...
docker run -d ^
  --name qdrant ^
  -p 6333:6333 ^
  -p 6334:6334 ^
  qdrant/qdrant:latest

if errorlevel 1 (
    echo [ERROR] Failed to start Qdrant. Please check that Docker daemon is running.
    pause
    exit /b 1
)

echo.
echo [SUCCESS] Qdrant is starting!
echo.
echo Waiting for Qdrant to be ready...
timeout /t 5 /nobreak

REM Verify Qdrant is responding
curl http://localhost:6333/health >nul 2>&1
if errorlevel 0 (
    echo.
    echo [SUCCESS] Qdrant is ready at http://localhost:6333
    echo You can now run the backend API in another terminal with: start.bat
    echo.
) else (
    echo [WARNING] Qdrant may still be starting. Waiting a bit more...
    timeout /t 5 /nobreak
)

pause
