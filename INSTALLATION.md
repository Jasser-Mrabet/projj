# Maktoob Installation Guide

## ⚠️ Important: Python Version Requirement

**PyTorch requires 64-bit Python**. If you have 32-bit Python installed, you need to upgrade to 64-bit Python.

### Check Your Python Version

```bash
python --version
python -c "import struct; print(struct.calcsize('P') * 8)"
```

If the second command outputs `32`, you have 32-bit Python.

### Install 64-bit Python

1. Download Python 64-bit from [python.org](https://www.python.org/downloads/)
2. During installation, select "Add Python to PATH"
3. Create a new virtual environment with the 64-bit Python

## 📦 Installation Steps

### 1. Create Virtual Environment

```bash
# Using 64-bit Python
python -m venv venv
```

### 2. Activate Virtual Environment

**On Windows:**
```bash
.\venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

#### Option A: CPU-only (faster install, slower inference)

```bash
pip install -r requirements.txt
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

#### Option B: GPU (if you have NVIDIA GPU, faster inference)

```bash
pip install -r requirements.txt
pip install torch --index-url https://download.pytorch.org/whl/cu121
```

#### Option C: System has PyTorch already

If you already have PyTorch installed, you can install just the additional packages:

```bash
pip install sentence-transformers==2.7.0
pip install gradio==4.36.1
pip install transformers==4.46.3
pip install sentencepiece==0.2.0
pip install numpy>=1.20.0
pip install scikit-learn>=1.0.0
```

### 4. Run the Application

```bash
python main.py
```

## 🐛 Troubleshooting

### Error: "Could not find a version that satisfies the requirement torch"

**Solution**: Install 64-bit Python and create a new virtual environment.

### Error: "No module named 'torch'"

**Solution**: 
```bash
pip install torch
```

### Error: "CUDA out of memory"

**Solution**: The models are quite large. Try:
- Use CPU version: `pip install torch --index-url https://download.pytorch.org/whl/cpu`
- Close other applications
- Reduce batch size in generation code

### Error: "Transformers version conflict"

**Solution**: Update transformers:
```bash
pip install --upgrade transformers
```

## 📊 System Requirements

- **Python**: 3.8+ (64-bit)
- **RAM**: 8GB minimum (16GB recommended)
- **Disk Space**: ~5GB for all models
- **OS**: Windows, macOS, or Linux

## 🔧 Alternative: Use Pre-installed Models

If you already have the Hugging Face models cached, the first run will be faster. Models will be downloaded from:
- `aubmindlab/aragpt2-medium`
- `gpt2`
- `google/mt5-small`
- `paraphrase-multilingual-MiniLM-L12-v2`


