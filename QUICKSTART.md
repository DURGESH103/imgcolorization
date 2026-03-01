# Quick Start - DeOldify Production Setup

## Prerequisites
- Python 3.10.11 installed
- Windows/Linux/Mac

## Installation (Windows)

### Option 1: Automated Setup
```bash
setup_py310.bat
```

### Option 2: Manual Setup
```bash
# Create virtual environment
python -m venv venv310
venv310\Scripts\activate

# Install dependencies
pip install torch==1.13.1+cpu torchvision==0.14.1+cpu --index-url https://download.pytorch.org/whl/cpu
pip install fastai==1.0.61
pip install deoldify
pip install flask pillow werkzeug
```

## Installation (Linux/Mac)
```bash
# Create virtual environment
python3.10 -m venv venv310
source venv310/bin/activate

# Install dependencies
pip install torch==1.13.1+cpu torchvision==0.14.1+cpu --index-url https://download.pytorch.org/whl/cpu
pip install fastai==1.0.61
pip install deoldify
pip install flask pillow werkzeug
```

## Run Application
```bash
# Activate environment
venv310\Scripts\activate  # Windows
source venv310/bin/activate  # Linux/Mac

# Start server
python app.py
```

Open: http://localhost:5000

## Configuration

### Artistic Mode (Strong Colors)
```python
# In colorizer.py
self.colorizer = get_image_colorizer(artistic=True)
```

### Stable Mode (Realistic Colors)
```python
# In colorizer.py
self.colorizer = get_image_colorizer(artistic=False)
```

### Quality Settings
```python
# In app.py, line 62
colorizer.colorize(input_path, output_path, render_factor=40)
# Range: 10-40 (higher = better quality)
```

## Folder Structure
```
pythoneprojectimgcolor/
├── venv310/              # Virtual environment
├── app.py                # Flask backend
├── colorizer.py          # DeOldify wrapper
├── templates/
│   └── index.html        # Frontend
├── uploads/              # Temp uploads
├── outputs/              # Results
├── requirements_py310.txt
└── setup_py310.bat
```

## Verify Installation
```bash
python -c "from deoldify.visualize import get_image_colorizer; print('✓ DeOldify OK')"
```

## Performance
- CPU: 10-30 seconds per image
- GPU: 1-3 seconds per image
- render_factor=40: Best quality
- render_factor=25: Balanced
- render_factor=10: Fast

## Troubleshooting

**Error: No module named 'pkg_resources'**
```bash
pip install setuptools
```

**Error: fastai version conflict**
```bash
pip uninstall fastai
pip install fastai==1.0.61
```

**Error: Python 3.13 detected**
- Uninstall Python 3.13
- Install Python 3.10.11
- Recreate virtual environment
