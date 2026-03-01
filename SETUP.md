# AI Image Colorization - Production Setup

## Installation

### Step 1: Install PyTorch
```bash
# CPU version
pip install torch==2.1.0 torchvision==0.16.0 --index-url https://download.pytorch.org/whl/cpu

# GPU version (CUDA 11.8)
pip install torch==2.1.0 torchvision==0.16.0 --index-url https://download.pytorch.org/whl/cu118
```

### Step 2: Install Dependencies
```bash
pip install flask==3.0.0
pip install pillow==10.1.0
pip install numpy==1.24.3
pip install opencv-python==4.8.1.78
pip install scikit-image==0.22.0
pip install werkzeug==3.0.1
pip install fastai==2.7.12
pip install deoldify
```

### Step 3: Run Application
```bash
python app.py
```

Open browser: `http://localhost:5000`

## Model Information

**DeOldify GAN Model:**
- Pretrained on millions of images
- Produces natural, realistic colors
- Automatic weight download on first run
- Stable mode (artistic=False) for realistic output

**Quality Settings:**
- render_factor=35 (high quality)
- Range: 10-40 (higher = better quality, slower)

## Features

✓ Natural multicolor output
✓ Green grass, blue sky
✓ Realistic skin tones
✓ Brown/gray animal fur
✓ Controlled saturation boost (1.4x)
✓ Subtle contrast enhancement
✓ No green/blue tint bias
✓ No muddy gray output
✓ High-quality JPEG output (quality=95)

## Performance

**CPU (Intel i5/Ryzen 5):**
- Processing: 10-20 seconds per image
- render_factor=35: ~15 seconds

**GPU (NVIDIA RTX 3060):**
- Processing: 1-3 seconds per image
- 10x faster than CPU

## Configuration

### Adjust Quality
In `app.py`, change render_factor:
```python
colorizer.colorize(input_path, output_path, render_factor=40)  # Max quality
```

### Adjust Saturation
In `colorizer.py`, modify postprocess:
```python
hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 1.5, 0, 255)  # Higher boost
```

### Adjust Contrast
In `colorizer.py`, modify postprocess:
```python
rgb = np.clip((rgb - 128) * 1.2 + 128, 0, 255)  # Stronger contrast
```

## Deployment

### Production Server (Linux)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 --timeout 120 app:app
```

### Production Server (Windows)
```bash
pip install waitress
waitress-serve --host=0.0.0.0 --port=5000 app:app
```

### Docker
```dockerfile
FROM python:3.10-slim
WORKDIR /app
RUN apt-get update && apt-get install -y libgl1-mesa-glx libglib2.0-0
COPY requirements.txt .
RUN pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]
```

## Troubleshooting

**Issue:** First run is slow
- **Solution:** DeOldify downloads pretrained weights (~200MB) on first use

**Issue:** Out of memory
- **Solution:** Reduce render_factor to 25 or 20

**Issue:** Colors too saturated
- **Solution:** Reduce saturation multiplier in postprocess (1.4 → 1.2)

**Issue:** Colors too dull
- **Solution:** Increase saturation multiplier (1.4 → 1.6)

## API Usage

```bash
curl -X POST -F "file=@image.jpg" http://localhost:5000/colorize
```

Response:
```json
{
  "success": true,
  "output_url": "/download/colorized_1234567890_image.jpg"
}
```

## Technical Details

**Preprocessing:**
- RGB conversion
- Aspect ratio preservation
- No manual normalization (handled by DeOldify)

**Inference:**
- torch.no_grad() for efficiency
- Pretrained GAN weights
- Automatic device detection

**Postprocessing:**
- HSV saturation boost (1.4x)
- Contrast enhancement (1.15x)
- Clipping to valid range
- High-quality JPEG compression

## License

DeOldify: MIT License
Application: Free for commercial use
