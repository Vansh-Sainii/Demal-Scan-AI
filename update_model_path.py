#!/usr/bin/env python
"""
DermalScan AI - Model Path Updater
Updates the Streamlit app to use the local model path
"""

import os
from pathlib import Path

def update_streamlit_model_path():
    """Update model path in Streamlit app"""
    
    # Get the project root
    project_root = Path(__file__).parent
    streamlit_file = project_root / "streamlit_app" / "model.py"
    model_file = project_root / "models" / "final_efficientnet_model1.h5"
    
    print("=" * 70)
    print("🔬 DermalScan AI - Model Path Updater")
    print("=" * 70)
    
    # Check if files exist
    if not streamlit_file.exists():
        print(f"❌ Streamlit file not found: {streamlit_file}")
        return False
    
    if not model_file.exists():
        print(f"⚠️  Warning: Model file not found at: {model_file}")
        print("   The file might exist but Streamlit path update will proceed.")
    else:
        print(f"✅ Model file found: {model_file}")
    
    print(f"\n📝 Updating Streamlit app configuration...")
    
    try:
        # Read the file
        with open(streamlit_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # List of possible old paths to replace
        old_paths = [
            r"MODEL_PATH = r'C:\Users\tanni\Downloads\final_efficientnet_model1.h5'",
            r"MODEL_PATH = r'C:\Users\Lenovo\Downloads\final dermalscan dataset output\final_efficientnet_model1.h5'",
            r"MODEL_PATH = '/content/drive/MyDrive/final dermalscan dataset output/final_efficientnet_model1.h5'",
        ]
        
        # New path
        new_path = f"MODEL_PATH = r'{model_file}'"
        
        # Replace old paths with new one
        updated = False
        for old_path in old_paths:
            if old_path in content:
                content = content.replace(old_path, new_path)
                print(f"✅ Updated from old path")
                updated = True
                break
        
        if not updated:
            # If old path not found, try to find the line containing MODEL_PATH
            lines = content.split('\n')
            for i, line in enumerate(lines):
                if 'MODEL_PATH = ' in line and 'download' in line.lower():
                    old_line = lines[i]
                    lines[i] = new_path
                    content = '\n'.join(lines)
                    print(f"✅ Updated MODEL_PATH in streamlit_app/model.py")
                    updated = True
                    break
        
        if not updated:
            print("⚠️  Could not find MODEL_PATH line to update")
            print("   Manual update may be required")
        
        # Write the file back
        with open(streamlit_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"\n📝 New model path set to:")
        print(f"   {model_file}")
        print(f"\n✅ Update complete!")
        return True
        
    except Exception as e:
        print(f"❌ Error updating file: {e}")
        return False

if __name__ == "__main__":
    success = update_streamlit_model_path()
    if success:
        print("\n" + "=" * 70)
        print("✅ All set! You can now run: python run.py")
        print("=" * 70)
    else:
        print("\n" + "=" * 70)
        print("⚠️  Please update MODEL_PATH manually in streamlit_app/model.py")
        print("=" * 70)
