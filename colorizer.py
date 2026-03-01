import torch
import os
import warnings
import urllib.request
from pathlib import Path

warnings.filterwarnings("ignore")

# Monkey patch torch.load to use weights_only=False for fastai compatibility
original_torch_load = torch.load
def patched_torch_load(*args, **kwargs):
    kwargs.setdefault('weights_only', False)
    return original_torch_load(*args, **kwargs)
torch.load = patched_torch_load

from deoldify.visualize import get_image_colorizer

class ImageColorizer:
    def __init__(self, device_type='cpu'):
        if device_type == 'cuda':
            os.environ['CUDA_VISIBLE_DEVICES'] = '0'
        else:
            os.environ['CUDA_VISIBLE_DEVICES'] = ''
        
        # Download model weights if not exists
        self._download_weights()
        
        self.colorizer = get_image_colorizer(artistic=True)
        print("🎨 DeOldify Artistic Mode Loaded")
    
    def _download_weights(self):
        """Download DeOldify pretrained weights"""
        models_dir = Path('models')
        models_dir.mkdir(exist_ok=True)
        
        weight_file = models_dir / 'ColorizeArtistic_gen.pth'
        
        if not weight_file.exists():
            print("Downloading DeOldify weights (~200MB)...")
            url = 'https://data.deepai.org/deoldify/ColorizeArtistic_gen.pth'
            try:
                urllib.request.urlretrieve(url, weight_file)
                print("✓ Weights downloaded successfully")
            except Exception as e:
                print(f"Download failed: {e}")
                print("Please download manually from:")
                print("https://data.deepai.org/deoldify/ColorizeArtistic_gen.pth")
                print(f"Save to: {weight_file}")
                raise

    def colorize(self, image_path, output_path, render_factor=40):
        result = self.colorizer.get_transformed_image(
            path=Path(image_path),
            render_factor=render_factor,
            watermarked=False
        )
        result.save(output_path, quality=95)
        return output_path
