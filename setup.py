#!/usr/bin/env python3
"""
Setup script for Calorie Prediction App
This script helps install the required dependencies
"""

import subprocess
import sys
import os

def install_package(package):
    """Install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✅ Successfully installed {package}")
        return True
    except subprocess.CalledProcessError:
        print(f"❌ Failed to install {package}")
        return False

def main():
    print("🚀 Setting up Calorie Prediction App...")
    print("=" * 50)
    
    # Required packages
    packages = [
        "flask==2.3.3",
        "pandas==2.0.3",
        "numpy==1.24.3",
        "scikit-learn==1.3.0",
        "tensorflow==2.13.0"
    ]
    
    # Install packages
    failed_packages = []
    for package in packages:
        if not install_package(package):
            failed_packages.append(package)
    
    print("\n" + "=" * 50)
    
    if failed_packages:
        print("⚠️  Some packages failed to install:")
        for package in failed_packages:
            print(f"   - {package}")
        print("\nThe app will still work with basic functionality.")
    else:
        print("✅ All packages installed successfully!")
    
    # Check if model files exist
    print("\n📁 Checking for model files...")
    
    if not os.path.exists("./model"):
        print("📂 Creating model directory...")
        os.makedirs("./model", exist_ok=True)
    
    if not os.path.exists("./model/main.keras"):
        print("⚠️  Model file (main.keras) not found")
        print("   Run your Jupyter notebook to train and save the model")
    else:
        print("✅ Model file found")
    
    if not os.path.exists("./model/cnn.pkl"):
        print("⚠️  Scaler file (cnn.pkl) not found")
        print("   Run your Jupyter notebook to save the scaler")
    else:
        print("✅ Scaler file found")
    
    if not os.path.exists("./dataset/nutrition.csv"):
        print("⚠️  Dataset file not found")
        print("   Make sure nutrition.csv is in the ./dataset/ folder")
    else:
        print("✅ Dataset file found")
    
    print("\n🎉 Setup complete!")
    print("Run the app with: python app.py")
    print("Then open: http://localhost:5000")

if __name__ == "__main__":
    main()