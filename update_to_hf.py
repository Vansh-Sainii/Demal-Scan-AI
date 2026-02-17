import os
import re

# Read original file
with open('streamlit_app/model.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find and replace the MODEL_PATH line and load_model_auto function
pattern = r"CLASSES = \['wrinkles', 'dark spots', 'puffy eyes', 'clear skin'\]\nIMG_SIZE = 224\nMODEL_PATH = r'[^']+'\nLOG_CSV = \"dermalscan_prediction_log\.csv\"\n\n@st\.cache_resource\(show_spinner=False\)\ndef load_model_auto\(path\):\n    try:\n        m = load_model\(path, compile=False\)\n        return m\n    except Exception as e:\n        return None"

replacement = """CLASSES = ['wrinkles', 'dark spots', 'puffy eyes', 'clear skin']
IMG_SIZE = 224
LOG_CSV = "dermalscan_prediction_log.csv"

# Model URL from Hugging Face
HF_MODEL_URL = "https://huggingface.co/vansh1404/dermal-scan-ai/resolve/main/final_efficientnet_model1.h5"
MODEL_CACHE_DIR = os.path.expanduser("~/.dermalscan_cache")
MODEL_PATH = os.path.join(MODEL_CACHE_DIR, "final_efficientnet_model1.h5")

@st.cache_resource(show_spinner=False)
def download_model_from_hf():
    \"\"\"Download model from Hugging Face and cache locally\"\"\"
    os.makedirs(MODEL_CACHE_DIR, exist_ok=True)
    
    if os.path.exists(MODEL_PATH):
        return MODEL_PATH
    
    try:
        st.info("📥 Downloading AI model from Hugging Face (first run only)...")
        response = requests.get(HF_MODEL_URL, timeout=300, stream=True)
        response.raise_for_status()
        
        total_size = int(response.headers.get('content-length', 0))
        downloaded = 0
        progress_bar = st.progress(0)
        
        with open(MODEL_PATH, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
                    downloaded += len(chunk)
                    if total_size > 0:
                        progress_bar.progress(min(downloaded / total_size, 1.0))
        
        st.success("✅ Model downloaded successfully!")
        return MODEL_PATH
    except Exception as e:
        st.error(f"Failed to download model: {e}")
        return None

@st.cache_resource(show_spinner=False)
def load_model_auto(path=None):
    \"\"\"Load model from cache or download if needed\"\"\"
    try:
        if path is None:
            path = download_model_from_hf()
            if path is None:
                return None
        
        if not os.path.exists(path):
            path = download_model_from_hf()
            if path is None:
                return None
        
        m = load_model(path, compile=False)
        return m
    except Exception as e:
        return None"""

if re.search(pattern, content, re.MULTILINE):
    content = re.sub(pattern, replacement, content, flags=re.MULTILINE)
    print("✅ Pattern matched and replaced!")
else:
    print("⚠️  Pattern not found, trying alternative approach...")
    # Fallback: simple text replacement
    old_text = "MODEL_PATH = r'C:\\Users\\Lenovo\\Desktop\\dermal scan ai\\models\\final_efficientnet_model1.h5'"
    if old_text in content:
        content = content.replace(old_text, "# Model will be downloaded from Hugging Face\nHF_MODEL_URL = 'https://huggingface.co/vansh1404/dermal-scan-ai/resolve/main/final_efficientnet_model1.h5'\nMODEL_CACHE_DIR = os.path.expanduser('~/.dermalscan_cache')\nMODEL_PATH = os.path.join(MODEL_CACHE_DIR, 'final_efficientnet_model1.h5')")
        print("✅ Fallback replacement successful!")

# Write back
with open('streamlit_app/model.py', 'w', encoding='utf-8') as f:
    f.write(content)

print('✅ model.py has been updated!')
