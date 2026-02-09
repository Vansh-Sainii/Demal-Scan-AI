#!/usr/bin/env python
"""
DermalScan AI - Setup & Run Script
Updates paths and starts the Streamlit app
"""

import os
import sys
import subprocess
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent
MODEL_PATH = PROJECT_ROOT / "models" / "final_efficientnet_model1.h5"
STREAMLIT_APP = PROJECT_ROOT / "streamlit_app" / "model.py"

def update_model_path():
    """Update the MODEL_PATH in model.py to use local path"""
    try:
        with open(STREAMLIT_APP, 'r') as f:
            content = f.read()
        
        # Replace the model path
        new_content = content.replace(
            r"MODEL_PATH = r'C:\Users\Lenovo\Downloads\final dermalscan dataset output\final_efficientnet_model1.h5'",
            f"MODEL_PATH = r'{MODEL_PATH}'"
        )
        
        with open(STREAMLIT_APP, 'w') as f:
            f.write(new_content)
        
        print(f"✅ Updated model path to: {MODEL_PATH}")
        return True
    except Exception as e:
        print(f"❌ Error updating path: {e}")
        return False

def verify_files():
    """Verify all required files exist"""
    required_files = [
        MODEL_PATH,
        STREAMLIT_APP,
    ]
    
    print("\n📋 Checking required files...")
    all_exist = True
    for file_path in required_files:
        if file_path.exists():
            print(f"✅ {file_path.name}")
        else:
            print(f"❌ {file_path.name} - NOT FOUND")
            all_exist = False
    
    return all_exist

def run_streamlit():
    """Start the Streamlit application"""
    try:
        print(f"\n🚀 Starting DermalScan AI Streamlit app...")
        print(f"📍 Model: {MODEL_PATH}")
        print(f"\n📱 The app will open at: http://localhost:8503")
        
        os.chdir(str(STREAMLIT_APP.parent))
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", 
            str(STREAMLIT_APP), "--logger.level=error"
        ])
    except Exception as e:
        print(f"❌ Error starting Streamlit: {e}")

if __name__ == "__main__":
    print("=" * 60)
    print("🔬 DermalScan AI - Setup & Run")
    print("=" * 60)
    
    # Verify files
    if not verify_files():
        print("\n⚠️  Some required files are missing!")
        sys.exit(1)
    
    # Update paths
    if not update_model_path():
        print("\n⚠️  Could not update model path automatically")
        print("Please update the MODEL_PATH in streamlit_app/model.py manually")
    
    # Run app
    run_streamlit()
