@echo off
echo ========================================
echo AI Image Colorization - Quick Start
echo ========================================
echo.

echo [1/3] Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python not found. Please install Python 3.8+
    pause
    exit /b 1
)
echo.

echo [2/3] Installing dependencies...
pip install flask torch torchvision pillow numpy timm einops werkzeug --quiet
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully!
echo.

echo [3/3] Starting application...
echo.
echo ========================================
echo Server will start at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python app.py
pause
