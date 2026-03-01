# SETUP GUIDE - Python 3.10 + DeOldify

## Step 1: Install Python 3.10
Download and install Python 3.10.11 from:
https://www.python.org/downloads/release/python-31011/

## Step 2: Create Virtual Environment
```bash
cd D:\pythoneprojectimgcolor
python -m venv venv310
venv310\Scripts\activate
```

## Step 3: Upgrade pip
```bash
python -m pip install --upgrade pip
```

## Step 4: Install PyTorch (CPU)
```bash
pip install torch==1.13.1+cpu torchvision==0.14.1+cpu --index-url https://download.pytorch.org/whl/cpu
```

## Step 5: Install fastai 1.x
```bash
pip install fastai==1.0.61
```

## Step 6: Install DeOldify
```bash
pip install deoldify
```

## Step 7: Install Flask Dependencies
```bash
pip install flask pillow werkzeug
```

## Step 8: Run Application
```bash
python app.py
```

Open: http://localhost:5000

## Troubleshooting

If pkg_resources error:
```bash
pip install setuptools
```

If fastai error:
```bash
pip uninstall fastai
pip install fastai==1.0.61
```

## Verify Installation
```bash
python -c "from deoldify.visualize import get_image_colorizer; print('OK')"
```
