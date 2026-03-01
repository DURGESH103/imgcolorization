# COLORIZATION FIX GUIDE
# Correct preprocessing and postprocessing for visible color output

## PROBLEM: Muddy gray/green output with no visible color

## ROOT CAUSES:
# 1. Random model weights (no training)
# 2. Incorrect normalization/denormalization
# 3. Missing clamp operations
# 4. Wrong tensor scaling

## SOLUTION 1: Correct Preprocessing Pipeline

```python
def preprocess_correct(img_path):
    # Step 1: Load as RGB (not BGR!)
    img = Image.open(img_path).convert('RGB')
    
    # Step 2: Convert to numpy float32 [0, 1]
    img_array = np.array(img).astype(np.float32) / 255.0
    
    # Step 3: Apply ImageNet normalization
    mean = np.array([0.485, 0.456, 0.406])
    std = np.array([0.229, 0.224, 0.225])
    img_normalized = (img_array - mean) / std
    
    # Step 4: Convert to tensor [1, 3, H, W]
    tensor = torch.from_numpy(img_normalized).permute(2, 0, 1).unsqueeze(0)
    
    return tensor
```

## SOLUTION 2: Correct Postprocessing Pipeline

```python
def postprocess_correct(output_tensor):
    # Step 1: Remove batch dimension
    tensor = output_tensor.squeeze(0).cpu()
    
    # Step 2: Denormalize (reverse ImageNet normalization)
    mean = torch.tensor([0.485, 0.456, 0.406]).view(3, 1, 1)
    std = torch.tensor([0.229, 0.224, 0.225]).view(3, 1, 1)
    tensor = tensor * std + mean
    
    # Step 3: CRITICAL - Clamp to [0, 1]
    tensor = torch.clamp(tensor, 0, 1)
    
    # Step 4: Convert to numpy [H, W, 3]
    img_array = tensor.permute(1, 2, 0).numpy()
    
    # Step 5: Scale to uint8 [0, 255]
    img_uint8 = (img_array * 255).astype(np.uint8)
    
    # Step 6: Create PIL image
    img = Image.fromarray(img_uint8, mode='RGB')
    
    return img
```

## SOLUTION 3: Complete Inference Function

```python
@torch.no_grad()
def colorize_correct(model, image_path, output_path):
    # Preprocess
    img = Image.open(image_path).convert('RGB')
    img_array = np.array(img).astype(np.float32) / 255.0
    
    # Normalize
    mean = np.array([0.485, 0.456, 0.406])
    std = np.array([0.229, 0.224, 0.225])
    img_norm = (img_array - mean) / std
    
    # To tensor
    tensor = torch.from_numpy(img_norm).permute(2, 0, 1).unsqueeze(0)
    
    # Inference
    output = model(tensor)
    
    # Denormalize
    output = output.squeeze(0).cpu()
    mean_t = torch.tensor([0.485, 0.456, 0.406]).view(3, 1, 1)
    std_t = torch.tensor([0.229, 0.224, 0.225]).view(3, 1, 1)
    output = output * std_t + mean_t
    
    # Clamp and convert
    output = torch.clamp(output, 0, 1)
    output_array = output.permute(1, 2, 0).numpy()
    output_uint8 = (output_array * 255).astype(np.uint8)
    
    # Save
    result = Image.fromarray(output_uint8, mode='RGB')
    result.save(output_path, quality=95)
```

## SOLUTION 4: Use Pretrained Model (RECOMMENDED)

### Option A: DeOldify (Best for immediate results)
```bash
pip install deoldify fastai==2.7.12 scikit-image
```

```python
from deoldify.visualize import get_image_colorizer

colorizer = get_image_colorizer(artistic=False)
result = colorizer.get_transformed_image(
    path=image_path,
    render_factor=35,
    watermarked=False
)
result.save(output_path)
```

### Option B: DDColor Pretrained Weights
```bash
# Download from: https://github.com/piddnad/DDColor
# Place weights in models/ folder
```

## COMMON MISTAKES TO AVOID:

❌ Using ToTensor() without normalization
❌ Forgetting to denormalize before saving
❌ Not clamping output to [0, 1]
❌ Using random weights (no training)
❌ BGR instead of RGB
❌ Wrong tensor dimensions [H, W, 3] vs [3, H, W]
❌ Not converting to uint8 before saving

## QUICK FIX:

Replace colorizer.py with colorizer_simple.py:
```bash
# In app.py, change:
from colorizer_simple import SimpleColorizer as ImageColorizer
```

Or install DeOldify:
```bash
pip install deoldify fastai==2.7.12 scikit-image
# Replace colorizer.py with colorizer_deoldify.py
```
