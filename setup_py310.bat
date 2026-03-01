@echo off
echo ========================================
echo DeOldify Setup - Python 3.10 Required
echo ========================================
echo.

echo Checking Python version...
python --version | findstr "3.10" >nul
if errorlevel 1 (
    echo ERROR: Python 3.10 is required
    echo Download from: https://www.python.org/downloads/release/python-31011/
    pause
    exit /b 1
)
echo ✓ Python 3.10 detected
echo.

echo Creating virtual environment...
python -m venv venv310
call venv310\Scripts\activate
echo.

echo Upgrading pip...
python -m pip install --upgrade pip
echo.

echo Installing PyTorch CPU...
pip install torch==1.13.1+cpu torchvision==0.14.1+cpu --index-url https://download.pytorch.org/whl/cpu
echo.

echo Installing fastai 1.x...
pip install fastai==1.0.61
echo.

echo Installing DeOldify...
pip install deoldify
echo.

echo Installing Flask...
pip install flask pillow werkzeug
echo.

echo ========================================
echo Setup Complete!
echo Run: venv310\Scripts\activate
echo Then: python app.py
echo ========================================
pause
