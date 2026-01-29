@echo off
REM Windows Local Deployment - Quick Check Script
REM Run this to verify everything is working

setlocal enabledelayedexpansion

echo.
echo ===== ERP Smart Assistant - Status Check =====
echo.

REM Check Python
echo [1/5] Checking Python...
python --version >nul 2>&1
if %errorlevel% equ 0 (
    python --version
    echo ✓ Python installed
) else (
    echo ✗ Python NOT found
    echo   Download: https://www.python.org/downloads/
)

echo.

REM Check Backend (Port 8000)
echo [2/5] Checking Backend API (Port 8000)...
netstat -ano | findstr :8000 >nul 2>&1
if %errorlevel% equ 0 (
    echo ✓ Backend appears to be running
) else (
    echo ✗ Backend NOT running (need to run start.bat)
)

echo.

REM Check Qdrant (Port 6333)
echo [3/5] Checking Qdrant Vector DB (Port 6333)...
netstat -ano | findstr :6333 >nul 2>&1
if %errorlevel% equ 0 (
    echo ✓ Qdrant appears to be running
) else (
    echo ✗ Qdrant NOT running (may be auto-started with backend)
)

echo.

REM Check .env file
echo [4/5] Checking .env file...
if exist "backend\.env" (
    echo ✓ .env file found
) else (
    echo ✗ .env file NOT found
    echo   Create with: copy backend\.env.example backend\.env
)

echo.

REM Check required files
echo [5/5] Checking required files...
setlocal
set missing=0

if not exist "backend\src\api\main.py" (
    echo ✗ Missing: backend\src\api\main.py
    set missing=1
) else (
    echo ✓ backend\src\api\main.py
)

if not exist "backend\start.bat" (
    echo ✗ Missing: backend\start.bat
    set missing=1
) else (
    echo ✓ backend\start.bat
)

if not exist "frontend\ChatWidget.tsx" (
    echo ✗ Missing: frontend\ChatWidget.tsx
    set missing=1
) else (
    echo ✓ frontend\ChatWidget.tsx
)

if %missing% equ 0 (
    echo.
    echo ✓ All files present
) else (
    echo.
    echo ✗ Some files missing - verify workspace
)

endlocal

echo.
echo ===== SUMMARY =====
echo Backend: http://localhost:8000
echo Swagger: http://localhost:8000/docs
echo Health: http://localhost:8000/health
echo.
echo To start backend: cd backend ^&^& start.bat
echo.
pause
