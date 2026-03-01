from flask import Flask, render_template, request, send_file, jsonify
from werkzeug.utils import secure_filename
import os
import time
from colorizer import ImageColorizer
import torch

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'outputs'

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'bmp', 'tiff'}

# Initialize model globally
device = 'cuda' if torch.cuda.is_available() else 'cpu'
colorizer = ImageColorizer(device_type=device)
print(f"🚀 Server ready on {device.upper()}")

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def cleanup_old_files(folder, max_age=3600):
    """Remove files older than max_age seconds"""
    now = time.time()
    for filename in os.listdir(folder):
        filepath = os.path.join(folder, filename)
        if os.path.isfile(filepath) and now - os.path.getmtime(filepath) > max_age:
            try:
                os.remove(filepath)
            except:
                pass

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/colorize', methods=['POST'])
def colorize():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type'}), 400
    
    try:
        # Cleanup old files
        cleanup_old_files(app.config['UPLOAD_FOLDER'])
        cleanup_old_files(app.config['OUTPUT_FOLDER'])
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        timestamp = str(int(time.time() * 1000))
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{timestamp}_{filename}")
        output_filename = f"colorized_{timestamp}_{filename}"
        output_path = os.path.join(app.config['OUTPUT_FOLDER'], output_filename)
        
        file.save(input_path)
        
        # Colorize with high quality settings
        colorizer.colorize(input_path, output_path, render_factor=40)
        
        return jsonify({
            'success': True,
            'output_url': f'/download/{output_filename}'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download/<filename>')
def download(filename):
    filepath = os.path.join(app.config['OUTPUT_FOLDER'], secure_filename(filename))
    if os.path.exists(filepath):
        return send_file(filepath, mimetype='image/jpeg')
    return jsonify({'error': 'File not found'}), 404

if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)
    
    from werkzeug.serving import WSGIRequestHandler
    WSGIRequestHandler.timeout = 300  # 5 minutes timeout
    
    app.run(debug=True, host='0.0.0.0', port=5000, threaded=True)
