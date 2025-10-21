@echo off
REM Compiler Service VM Startup Script for Windows
REM This script helps start the compiler service in a VM environment

echo 🚀 Starting Compiler Service in VM Environment
echo ==============================================

REM Check if Docker is running
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker is not running. Please start Docker first.
    exit /b 1
)

REM Check if docker-compose is available
docker-compose --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ docker-compose is not installed. Please install docker-compose first.
    exit /b 1
)

REM Get the VM's IP address (Windows version)
for /f "tokens=2 delims=:" %%i in ('ipconfig ^| findstr /i "IPv4"') do (
    for /f "tokens=1" %%j in ("%%i") do (
        set VM_IP=%%j
        goto :ip_found
    )
)
:ip_found

echo 📍 VM IP Address: %VM_IP%

REM Set up environment
set HOST=0.0.0.0
set PORT=3001
set COMPILER_BACKEND_URL=http://%VM_IP%:3001

echo 🌐 Backend URL: %COMPILER_BACKEND_URL%

REM Create .env file
(
echo HOST=0.0.0.0
echo PORT=3001
echo COMPILER_BACKEND_URL=%COMPILER_BACKEND_URL%
) > .env

echo ✅ Created .env file

REM Build and start services
echo 🔨 Building Docker images...
docker-compose build

echo 🚀 Starting services...
docker-compose up -d

REM Wait for services to be ready
echo ⏳ Waiting for services to start...
timeout /t 10 /nobreak >nul

REM Check if the main server is running
curl -s "http://localhost:3001/schema" >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Compiler service is running successfully!
    echo.
    echo 📋 Service Information:
    echo    Main Service: http://%VM_IP%:3001
    echo    Schema Endpoint: http://%VM_IP%:3001/schema
    echo    Execute Endpoint: http://%VM_IP%:3001/execute
    echo.
    echo 🔧 Frontend Configuration:
    echo    Add this to your frontend:
    echo    window.COMPILER_BACKEND_URL = '%COMPILER_BACKEND_URL%';
    echo.
    echo 🧪 Test the service:
    echo    curl %COMPILER_BACKEND_URL%/schema
) else (
    echo ❌ Failed to start compiler service
    echo 📋 Checking logs...
    docker-compose logs server
    exit /b 1
)

echo.
echo 🎉 Compiler service is ready for use!
echo    Use the backend URL above in your frontend application.

pause
