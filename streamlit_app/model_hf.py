"""
DermalScan AI - Advanced Skin Analysis Platform
With Hugging Face Model Integration
"""
import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import pandas as pd
import io
import os
import time
import base64
import zipfile
import requests
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.ioff()
import cv2
import tensorflow as tf
from tensorflow.keras.models import load_model
from datetime import datetime

CLASSES = ['wrinkles', 'dark spots', 'puffy eyes', 'clear skin']
IMG_SIZE = 224
LOG_CSV = "dermalscan_prediction_log.csv"

# Hugging Face Model Configuration
HF_MODEL_URL = "https://huggingface.co/vansh1404/dermal-scan-ai/resolve/main/final_efficientnet_model1.h5"
MODEL_CACHE_DIR = os.path.expanduser("~/.dermalscan_cache")
MODEL_PATH = os.path.join(MODEL_CACHE_DIR, "final_efficientnet_model1.h5")

def download_model_from_hf():
    """Download model from Hugging Face and cache locally"""
    os.makedirs(MODEL_CACHE_DIR, exist_ok=True)
    
    if os.path.exists(MODEL_PATH):
        return MODEL_PATH
    
    try:
        st.info("📥 Downloading AI model from Hugging Face (first run only, ~200MB)...")
        response = requests.get(HF_MODEL_URL, timeout=300, stream=True)
        response.raise_for_status()
        
        total_size = int(response.headers.get('content-length', 0))
        downloaded = 0
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        with open(MODEL_PATH, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
                    downloaded += len(chunk)
                    if total_size > 0:
                        percent = min(int((downloaded / total_size) * 100), 100)
                        progress_bar.progress(percent / 100.0)
                        mb_downloaded = downloaded / (1024 * 1024)
                        mb_total = total_size / (1024 * 1024)
                        status_text.text(f"Downloaded: {mb_downloaded:.1f}MB / {mb_total:.1f}MB")
        
        st.success("✅ Model downloaded successfully! App will reload in a moment...")
        time.sleep(1)
        st.rerun()
        return MODEL_PATH
    except Exception as e:
        st.error(f"❌ Failed to download model: {e}")
        return None

@st.cache_resource(show_spinner=False)
def load_model_auto():
    """Load model from cache or download if needed"""
    try:
        if not os.path.exists(MODEL_PATH):
            # Model doesn't exist, trigger download
            path = download_model_from_hf()
            if path is None:
                return None
        
        m = load_model(MODEL_PATH, compile=False)
        return m
    except Exception as e:
        st.warning(f"Could not load model: {e}")
        return None

# Rest of the app code remains the same
# Import the rest of model.py functionality from the original file
# This is a wrapper that handles model downloading
