@echo off
echo ========================================
echo AI Image Colorization - Setup
echo ========================================
echo.

echo [1/4] Installing PyTorch (CPU)...
pip install torch==2.1.0 torchvision==0.16.0 --index-url https://download.pytorch.org/whl/cpu
echo.

echo [2/4] Installing core dependencies...
pip install flask pillow numpy opencv-python scikit-image werkzeug
echo.

echo [3/4] Installing DeOldify...
pip install fastai==2.7.12 deoldify
echo.

echo [4/4] Starting application...
echo.
echo ========================================
echo Server: http://localhost:5000
echo Press Ctrl+C to stop
echo ========================================
echo.

python app.py
pause
