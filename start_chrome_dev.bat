@echo off
echo ========================================
echo  Chrome with Camera/Microphone for VM
echo ========================================
echo.
echo This starts Chrome with special permissions to allow
echo camera and microphone access on HTTP sites.
echo.
echo Target site: http://facedinterview.com:8000
echo.

"C:\Program Files\Google\Chrome\Application\chrome.exe" ^
  --unsafely-treat-insecure-origin-as-secure=http://facedinterview.com:8000 ^
  --user-data-dir="%TEMP%\chrome-vm-session" ^
  --allow-running-insecure-content ^
  --ignore-certificate-errors

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ERROR: Chrome not found at default location
    echo Please check Chrome installation path
    echo.
    pause
    exit /b 1
)

echo.
echo Chrome started successfully!
echo You can now access http://facedinterview.com:8000
echo Camera and microphone should work on HTTP
echo.
pause
