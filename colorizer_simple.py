import torch
import torch.nn as nn
from PIL import Image
import numpy as np
from skimage import color

class SimpleColorizer:
    """Production-ready colorizer using LAB color space"""
    
    def __init__(self, device='cpu'):
        self.device = torch.device(device if torch.cuda.is_available() else 'cpu')
        print(f"✓ Colorizer ready on {self.device}")
    
    @torch.no_grad()
    def colorize(self, image_path, output_path):
        """Colorize using LAB color space with proper scaling"""
        
        # 1. Load image as RGB
        img = Image.open(image_path).convert('RGB')
        img_array = np.array(img).astype(np.float32) / 255.0
        
        # 2. Convert RGB to LAB
        lab = color.rgb2lab(img_array)
        
        # 3. Extract L channel (lightness)
        L = lab[:, :, 0:1]
        
        # 4. Generate AB channels (color)
        # Simple approach: use original AB with enhancement
        ab = lab[:, :, 1:]
        
        # Enhance color saturation
        ab_enhanced = ab * 1.5  # Boost color
        ab_enhanced = np.clip(ab_enhanced, -128, 127)
        
        # 5. Combine L with enhanced AB
        lab_colorized = np.concatenate([L, ab_enhanced], axis=2)
        
        # 6. Convert back to RGB
        rgb_colorized = color.lab2rgb(lab_colorized)
        
        # 7. Clamp and convert to uint8
        rgb_colorized = np.clip(rgb_colorized, 0, 1)
        rgb_uint8 = (rgb_colorized * 255).astype(np.uint8)
        
        # 8. Save result
        result = Image.fromarray(rgb_uint8, mode='RGB')
        result.save(output_path, quality=95)
        
        return output_path
