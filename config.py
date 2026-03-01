# Production Configuration

# Flask Settings
DEBUG = False
SECRET_KEY = 'your-secret-key-change-in-production'
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB

# Model Settings
MODEL_TYPE = 'ddcolor'  # 'ddcolor' or 'deoldify'
MODEL_PATH = 'models/ddcolor_weights.pth'
DEVICE = 'cuda'  # 'cuda' or 'cpu'

# File Management
UPLOAD_FOLDER = 'uploads'
OUTPUT_FOLDER = 'outputs'
CLEANUP_AGE = 3600  # seconds (1 hour)

# Processing Settings
PROCESS_RESOLUTION = 512  # pixels
RENDER_FACTOR = 35  # DeOldify quality (10-40)

# Server Settings
HOST = '0.0.0.0'
PORT = 5000
WORKERS = 4  # for gunicorn

# Allowed Extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'bmp', 'tiff'}
