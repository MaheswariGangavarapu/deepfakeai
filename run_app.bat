@echo off
REM Deepfake Shield Launcher Script
REM This script starts the Streamlit application

echo.
echo ====================================
echo   🛡️  DEEPFAKE SHIELD
echo ====================================
echo.
echo Starting Deepfake Detection System...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org
    pause
    exit /b 1
)

REM Check if streamlit is installed
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo WARNING: Streamlit not found. Installing dependencies...
    python -m pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
)

REM Start the application
echo Launching Streamlit app...
echo URL: http://localhost:8501
echo.
echo (Press Ctrl+C to stop the server)
echo.

python -m streamlit run app.py

pause
