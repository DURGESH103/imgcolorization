# Technical Documentation - AI Image Colorization

## Architecture Overview

```
Input Image → Preprocessing → DeOldify GAN → Postprocessing → Output Image
```

## 1. Preprocessing Pipeline

```python
def preprocess(self, img):
    # Step 1: RGB conversion
    if img.mode != 'RGB':
        img = img.convert('RGB')
    return img
```

**Key Points:**
- Ensures RGB color space (not BGR)
- Preserves original resolution
- No manual normalization (DeOldify handles internally)
- Maintains aspect ratio

## 2. Inference Pipeline

```python
@torch.no_grad()
def colorize(self, image_path, output_path, render_factor=35):
    # DeOldify inference
    colorized = self.colorizer.get_transformed_image(
        path=image_path,
        render_factor=render_factor,
        watermarked=False
    )
```

**Key Points:**
- Uses torch.no_grad() for memory efficiency
- render_factor controls quality (10-40)
- Pretrained GAN weights (automatic download)
- No manual tensor manipulation needed

## 3. Postprocessing Pipeline

```python
def postprocess(self, img, enhance=True):
    # Convert to numpy
    img_array = np.array(img).astype(np.float32)
    
    # RGB to HSV
    hsv = cv2.cvtColor(img_array.astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
    
    # Saturation boost (1.4x)
    hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 1.4, 0, 255)
    
    # HSV to RGB
    rgb = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)
    
    # Contrast enhancement (1.15x)
    rgb = rgb.astype(np.float32)
    rgb = np.clip((rgb - 128) * 1.15 + 128, 0, 255)
    
    return Image.fromarray(rgb.astype(np.uint8))
```

**Key Points:**
- Controlled saturation boost (1.4x, not over-saturated)
- Subtle contrast enhancement (1.15x)
- Proper clipping to [0, 255]
- RGB color space maintained (not BGR)

## 4. Color Enhancement Strategy

### Saturation Boost
- **Purpose:** Make colors more vibrant
- **Method:** HSV color space manipulation
- **Range:** 1.3-1.6x (1.4x default)
- **Effect:** Green grass, blue sky, vivid colors

### Contrast Enhancement
- **Purpose:** Improve image sharpness
- **Method:** Linear contrast stretching
- **Range:** 1.1-1.2x (1.15x default)
- **Effect:** Better definition, no washed-out look

## 5. Quality Parameters

### render_factor
- **Range:** 10-40
- **Default:** 35 (high quality)
- **Low (10-20):** Fast, lower quality
- **Medium (25-30):** Balanced
- **High (35-40):** Best quality, slower

### JPEG Quality
- **Setting:** 95
- **Range:** 0-100
- **Effect:** Minimal compression artifacts

## 6. Model Specifications

**DeOldify GAN:**
- Architecture: U-Net with self-attention
- Training: Millions of historical images
- Mode: Stable (artistic=False)
- Weights: Pretrained, auto-downloaded
- Size: ~200MB

**Output Characteristics:**
- Natural multicolor output
- Realistic skin tones
- Green vegetation
- Blue sky
- Brown/gray animal fur
- No green/blue tint bias
- No muddy gray output

## 7. Performance Optimization

### CPU Mode
```python
# Automatic thread optimization
torch.backends.cudnn.benchmark = True
```

### GPU Mode
```python
# Automatic CUDA detection
device = 'cuda' if torch.cuda.is_available() else 'cpu'
```

### Memory Management
- Automatic file cleanup (1 hour retention)
- torch.no_grad() for inference
- Efficient tensor operations

## 8. Error Handling

```python
try:
    colorizer.colorize(input_path, output_path, render_factor=35)
except Exception as e:
    return jsonify({'error': str(e)}), 500
```

**Handled Cases:**
- Invalid file format
- File size exceeded
- Processing errors
- Missing files

## 9. Security Features

- Secure filename handling
- File type validation
- Max upload size (16MB)
- Automatic file cleanup
- No user data persistence

## 10. API Specification

### Endpoint: POST /colorize

**Request:**
```
Content-Type: multipart/form-data
file: <image_file>
```

**Response (Success):**
```json
{
  "success": true,
  "output_url": "/download/colorized_1234567890_image.jpg"
}
```

**Response (Error):**
```json
{
  "error": "Error message"
}
```

### Endpoint: GET /download/<filename>

**Response:**
```
Content-Type: image/jpeg
<image_data>
```

## 11. Customization Guide

### Increase Saturation
```python
# In colorizer.py, line 35
hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 1.6, 0, 255)  # 1.4 → 1.6
```

### Increase Contrast
```python
# In colorizer.py, line 41
rgb = np.clip((rgb - 128) * 1.25 + 128, 0, 255)  # 1.15 → 1.25
```

### Increase Quality
```python
# In app.py, line 62
colorizer.colorize(input_path, output_path, render_factor=40)  # 35 → 40
```

### Disable Enhancement
```python
# In app.py, line 62
colorizer.colorize(input_path, output_path, render_factor=35)
# In colorizer.py, modify colorize method:
result = self.postprocess(colorized, enhance=False)
```

## 12. Testing Checklist

- [ ] Grayscale images produce color output
- [ ] Grass appears green
- [ ] Sky appears blue
- [ ] Skin tones look natural
- [ ] Animals have realistic colors
- [ ] No muddy gray output
- [ ] No excessive green/blue tint
- [ ] Original resolution preserved
- [ ] High-quality JPEG output
- [ ] Fast processing time

## 13. Deployment Checklist

- [ ] Install all dependencies
- [ ] Test on sample images
- [ ] Configure render_factor
- [ ] Set up production server (gunicorn/waitress)
- [ ] Configure firewall/security groups
- [ ] Set up HTTPS/SSL
- [ ] Add rate limiting
- [ ] Set up monitoring
- [ ] Configure logging
- [ ] Test error handling
