
# Deepfake Shield Launcher - PowerShell Script
# This script starts the Streamlit application

Write-Host ""
Write-Host "====================================" -ForegroundColor Cyan
Write-Host "  🛡️  DEEPFAKE SHIELD" -ForegroundColor Cyan
Write-Host "====================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Starting Deepfake Detection System..." -ForegroundColor Yellow
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python from https://www.python.org" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if streamlit is installed
try {
    python -c "import streamlit" 2>&1 | Out-Null
    Write-Host "Streamlit found" -ForegroundColor Green
} catch {
    Write-Host "WARNING: Streamlit not found. Installing dependencies..." -ForegroundColor Yellow
    python -m pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: Failed to install dependencies" -ForegroundColor Red
        Read-Host "Press Enter to exit"
        exit 1
    }
}

Write-Host ""
Write-Host "Launching Streamlit app..." -ForegroundColor Cyan
Write-Host "URL: http://localhost:8501" -ForegroundColor Green
Write-Host "(Press Ctrl+C to stop the server)" -ForegroundColor Gray
Write-Host ""

python -m streamlit run app.py

Read-Host "Press Enter to exit"
