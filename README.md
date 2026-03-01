# 🎨 AI Image Colorization

Transform black & white images into vibrant color using state-of-the-art deep learning.

![Python](https://img.shields.io/badge/Python-3.10-blue)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

- 🤖 **DeOldify GAN** - State-of-the-art colorization model
- 🎨 **Artistic Mode** - Strong, vibrant colors
- 🖼️ **High Quality** - render_factor=40 for best results
- 🌐 **Modern UI** - Premium SaaS-style interface
- ⚡ **Fast Processing** - Optimized inference pipeline
- 📱 **Responsive** - Works on desktop and mobile

## 🚀 Quick Start

### Prerequisites

- Python 3.10
- pip

### Installation

```bash
# Clone repository
git clone https://github.com/DURGESH103/imagecolorization.git
cd imagecolorization

# Create virtual environment
python -m venv venv310
venv310\Scripts\activate  # Windows
source venv310/bin/activate  # Linux/Mac

# Install PyTorch CPU
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu

# Install dependencies
pip install -r requirements_py310.txt

# Run application
python app.py
```

Open: `http://localhost:5000`

## 📦 Project Structure

```
imagecolorization/
├── app.py                    # Flask backend
├── colorizer.py              # DeOldify wrapper
├── templates/
│   └── index.html           # Modern UI
├── uploads/                 # Temp uploads
├── outputs/                 # Colorized results
├── models/                  # Model weights (auto-downloaded)
├── requirements_py310.txt   # Dependencies
└── README.md
```

## 🎯 Usage

1. **Upload Image**: Drag & drop or click to browse
2. **Wait**: Processing takes 10-30 seconds (CPU)
3. **Download**: Get your colorized image

## ⚙️ Configuration

### Quality Settings

```python
# In app.py, line 67
colorizer.colorize(input_path, output_path, render_factor=40)
# Range: 10-40 (higher = better quality, slower)
```

### Mode Selection

```python
# In colorizer.py, line 24
self.colorizer = get_image_colorizer(artistic=True)  # Strong colors
# artistic=False for realistic/stable mode
```

## 🖥️ Tech Stack

- **Backend**: Flask, Python 3.10
- **AI Model**: DeOldify (GAN-based)
- **Deep Learning**: PyTorch, fastai
- **Frontend**: HTML5, CSS3, Vanilla JS
- **UI Design**: Glassmorphism, Modern gradients

## 📊 Performance

| Device | Processing Time |
|--------|----------------|
| CPU (i5/Ryzen 5) | 10-30 seconds |
| GPU (RTX 3060) | 1-3 seconds |

## 🐛 Troubleshooting

**Issue**: Python 3.13 compatibility error
- **Solution**: Use Python 3.10 (fastai requirement)

**Issue**: Model weights not found
- **Solution**: Weights auto-download on first run (~200MB)

**Issue**: Connection timeout
- **Solution**: Server timeout set to 5 minutes

## 📝 License

MIT License - feel free to use for personal or commercial projects

## 🤝 Contributing

Contributions welcome! Please open an issue or submit a PR.

## 🙏 Acknowledgments

- [DeOldify](https://github.com/jantic/DeOldify) - Colorization model
- [fastai](https://github.com/fastai/fastai) - Deep learning library
- [Flask](https://flask.palletsprojects.com/) - Web framework

## 📧 Contact

Created by [@DURGESH103](https://github.com/DURGESH103)

---

⭐ Star this repo if you find it useful!
