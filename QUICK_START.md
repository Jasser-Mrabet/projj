# 🚀 Quick Start Guide - Maktoob

## ✅ Installation Complete!

All dependencies have been installed successfully in the virtual environment.

## 📝 To Run the Application

### Method 1: Use the virtual environment (Recommended)

Open a new PowerShell terminal:

```powershell
cd "C:\Users\jasse\OneDrive\Bureau\Tek-Up\Maktoob_3\Maktoob\Maktoob"
.\venv\Scripts\Activate.ps1
python main.py
```

### Method 2: Use Python 3.10 directly

```powershell
cd "C:\Users\jasse\OneDrive\Bureau\Tek-Up\Maktoob_3\Maktoob\Maktoob"
py -3.10 -m venv venv
.\venv\Scripts\Activate.ps1
python main.py
```

## ⏱️ First Run

The **first time** you run the application, it will:
1. Download 3 AI models (~2-3 GB total):
   - AraGPT2-Medium (345M parameters)
   - GPT2-Small (124M parameters)  
   - mT5-small (300M parameters)
2. Download the semantic model (~100 MB)
3. Launch the Gradio interface

This may take **10-20 minutes** depending on your internet speed.

## 🌐 Using the Interface

Once launched, you'll see:
- **Title**: مكتوب (Maktoob)
- **Three input boxes** for Arabic keywords
- **"توليد النص" button** to generate text
- **Output area** to display the generated paragraph

### Example Usage:
- الكلمة الأولى: الذكاء الاصطناعي
- الكلمة الثانية: التكنولوجيا  
- الكلمة الثالثة: المستقبل

Click "توليد النص" and wait for generation (30-60 seconds).

## 🔧 Troubleshooting

### "ModuleNotFoundError: No module named X"
**Solution**: Make sure virtual environment is activated:
```powershell
.\venv\Scripts\Activate.ps1
```

### Models not loading / Slow performance
**Solution**: 
- Close other applications
- First run downloads models (check `~/.cache/huggingface/`)
- Subsequent runs will be faster

### Port already in use
**Solution**: Change the port in `main.py`:
```python
app.launch(share=False, server_name="127.0.0.1", server_port=7861)
```

### Out of Memory Error
**Solution**: The models require 8GB+ RAM. Try:
- Restart your computer
- Close other applications
- Use CPU version (already configured)

## 📊 What's Next?

The app is loading models now. Once ready:
1. Open `http://127.0.0.1:7860` in your browser
2. Enter 3 Arabic keywords
3. Click "توليد النص"
4. View the semantically-merged output!

## 🎉 Enjoy!

Your Maktoob system is ready to generate intelligent Arabic text!

