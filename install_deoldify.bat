@echo off
echo ========================================
echo DeOldify Setup - Python 3.10
echo ========================================
echo.

echo [1/5] Installing latest PyTorch CPU...
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
echo.

echo [2/5] Installing fastai 1.x...
pip install fastai==1.0.61
echo.

echo [3/5] Installing DeOldify...
pip install deoldify
echo.

echo [4/5] Installing Flask...
pip install flask pillow werkzeug
echo.

echo [5/5] Verifying installation...
python -c "from deoldify.visualize import get_image_colorizer; print('✓ DeOldify OK')"
echo.

echo ========================================
echo Setup Complete!
echo Run: python app.py
echo ========================================
pause
