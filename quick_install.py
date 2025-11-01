"""
Quick install script for Maktoob
Handles PyTorch installation based on Python version
"""

import sys
import subprocess
import struct

def install_pytorch():
    """Install PyTorch based on Python version and system."""
    bitness = struct.calcsize('P') * 8
    version = sys.version_info
    
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    print(f"System architecture: {bitness}-bit")
    
    if bitness == 32:
        print("\n⚠️  WARNING: 32-bit Python detected!")
        print("PyTorch does not support 32-bit Python.")
        print("\nPlease install 64-bit Python from https://www.python.org/downloads/")
        print("\nAlternatively, try installing an older PyTorch version:")
        print("pip install torch==1.13.1+cpu torchvision==0.14.1+cpu -f https://download.pytorch.org/whl/torch_stable.html")
        return False
    
    try:
        print("\nInstalling PyTorch CPU version...")
        subprocess.run([
            sys.executable, "-m", "pip", "install", 
            "torch", "torchvision", "--index-url", 
            "https://download.pytorch.org/whl/cpu"
        ], check=True)
        print("✅ PyTorch installed successfully!")
        return True
    except Exception as e:
        print(f"\n❌ Error installing PyTorch: {e}")
        return False

def install_other_packages():
    """Install other required packages."""
    packages = [
        "sentence-transformers==2.7.0",
        "gradio==4.36.1",
        "transformers==4.46.3",
        "numpy>=1.20.0",
        "scikit-learn>=1.0.0",
        "sentencepiece==0.2.0"
    ]
    
    print("\nInstalling other dependencies...")
    subprocess.run([
        sys.executable, "-m", "pip", "install"
    ] + packages, check=True)
    print("✅ All packages installed!")

if __name__ == "__main__":
    print("=" * 50)
    print("Maktoob Installation Helper")
    print("=" * 50)
    
    success = install_pytorch()
    if success:
        install_other_packages()
        print("\n" + "=" * 50)
        print("✅ Installation complete!")
        print("=" * 50)
        print("\nRun: python main.py")
    else:
        print("\n" + "=" * 50)
        print("❌ Installation incomplete")
        print("=" * 50)

