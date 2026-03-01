@echo off
echo ========================================
echo AI Image Colorization - Installation
echo ========================================
echo.

echo [1/3] Installing PyTorch...
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
if errorlevel 1 (
    echo ERROR: PyTorch installation failed
    pause
    exit /b 1
)
echo.

echo [2/3] Installing dependencies...
pip install flask pillow numpy opencv-python scikit-image werkzeug
if errorlevel 1 (
    echo ERROR: Dependencies installation failed
    pause
    exit /b 1
)
echo.

echo [3/3] Installing DeOldify...
pip install fastai deoldify
if errorlevel 1 (
    echo ERROR: DeOldify installation failed
    pause
    exit /b 1
)
echo.

echo ========================================
echo Installation complete!
echo Run: python app.py
echo ========================================
pause
