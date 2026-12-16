@echo off
setlocal
cd /d "%~dp0"
if not exist ".runtime\Scripts\python.exe" (
    echo Please follow README.md to create the project environment first.
    pause
    exit /b 1
)
echo Open http://127.0.0.1:8000/ in your browser. Press Ctrl+C to stop.
".runtime\Scripts\python.exe" -B -m uvicorn main:app --host 127.0.0.1 --port 8000
if errorlevel 1 pause
