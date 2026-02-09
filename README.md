# DermalScan AI

This repository contains a Streamlit app for DermalScan AI.

## Quick local run

```powershell
cd 'C:\Users\Lenovo\Desktop\dermal scan ai'
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
python run.py
```

The app will be available locally (e.g. http://localhost:8503).

## Deploy options

### Streamlit Community Cloud (fast)
1. Push this repo to GitHub.
2. In Streamlit Cloud, select "New app" and connect the repo and branch.
3. Set the main file to `streamlit_app/model.py` (or leave as-is if `run.py` launches it).
4. Add any required secrets (if model stored externally) in the app settings.

Notes: If your `models/final_efficientnet_model1.h5` is large (>100MB) don't push it to Git — upload it to cloud storage (S3/Drive) and modify the app to download it on first run.

### Render (recommended for production)
1. Push repo to GitHub.
2. Create a new Web Service on Render and connect to the repo.
3. Use Docker (provided) or the build command `pip install -r requirements.txt` and start command:

```
streamlit run streamlit_app/model.py --server.port $PORT --server.headless true
```

## Docker (optional)
A `Dockerfile` is included for containerized deployments.

## Files added for deployment
- `requirements.txt`
- `.gitignore`
- `Dockerfile`
- `.streamlit/config.toml`

If you want, I can push these changes to a GitHub repo for you and complete the Streamlit Cloud deployment. Tell me which GitHub repo (or grant access) and whether you want the model uploaded to storage instead of Git.# 🔬 DermalScan AI - Skin Analysis Platform

A comprehensive deep learning application for skin condition analysis and classification using EfficientNetB0 transfer learning.

## 📋 Project Structure

```
dermal scan ai/
├── models/                          # Trained models
│   └── final_efficientnet_model1.h5 # Fine-tuned EfficientNetB0 model (86.72% accuracy)
│
├── datasets/                        # Training datasets
│   ├── wrinkles/                   # 300 images
│   ├── dark spots/                 # 301 images
│   ├── puffy eyes/                 # 300 images
│   └── clear skin/                 # 300 images
│
├── notebooks/                       # Jupyter notebooks
│   └── Final_Milestone_2(Module_3).ipynb  # Complete training pipeline
│
├── streamlit_app/                   # Web application
│   └── model.py                    # Streamlit web interface
│
├── outputs/                         # Training outputs
│   ├── X1_data_224_rgb.npy         # Preprocessed training images
│   ├── y1_labels_one_hot.npy       # One-hot encoded labels
│   ├── class_distribution_plot.png # Class distribution chart
│   ├── training_curves.png         # Accuracy and loss plots
│   └── confusion_matrix.png        # Model predictions confusion matrix
│
└── README.md                        # This file
```

## 🎯 Model Performance

- **Validation Accuracy**: 86.72%
- **Validation Loss**: 0.4156

### Classification Metrics:
| Class | Precision | Recall | F1-Score | Support |
|-------|-----------|--------|----------|---------|
| Wrinkles | 0.81 | 0.87 | 0.84 | 60 |
| Dark Spots | 0.95 | 0.89 | 0.92 | 61 |
| Puffy Eyes | 0.83 | 0.73 | 0.78 | 60 |
| Clear Skin | 0.88 | 0.98 | 0.93 | 60 |
| **Overall** | **0.87** | **0.87** | **0.87** | **241** |

## 🚀 Quick Start

### Running the Streamlit App

```bash
# Navigate to the streamlit_app folder
cd streamlit_app

# Run the application
streamlit run model.py
```

The app will start at `http://localhost:8503`

### Running the Notebook

```bash
# Open Jupyter notebook
jupyter notebook notebooks/Final_Milestone_2(Module_3).ipynb
```

## 📊 Training Details

### Dataset
- **Total Images**: 1,201 (across 4 skin condition categories)
- **Train/Validation Split**: 80/20 (960/241)
- **Image Size**: 224×224×3 (RGB)
- **Preprocessing**: Normalization with EfficientNet preprocessing

### Model Architecture
- **Base Model**: EfficientNetB0 (ImageNet pretrained)
- **Total Parameters**: 4,054,695 (15.47 MB)
- **Trainable Parameters**: 5,124 (20.02 KB)
- **Framework**: TensorFlow/Keras

### Training Strategy

**Stage 1: Classification Head Training**
- Epochs: 40
- Frozen base model (transfer learning)
- Learning rate: 1e-3
- Best validation accuracy: 87.50%

**Stage 2: Fine-tuning**
- Epochs: 40 (stopped at epoch 11 with early stopping)
- Unfroze top 30 EfficientNet layers
- Learning rate: 1e-5 → 1e-6 (with ReduceLROnPlateau)
- Final validation accuracy: 86.72%

## 🔧 Features

### Streamlit App Features
- ✅ Image upload and real-time prediction
- ✅ Confidence scores for each prediction
- ✅ Visual annotation of predictions
- ✅ Batch processing support
- ✅ Prediction history and logging
- ✅ Export results as CSV/ZIP
- ✅ Animated UI with custom styling

### Supported Predictions
1. **Wrinkles** - Fine lines and age-related skin creasing
2. **Dark Spots** - Hyperpigmentation and age spots
3. **Puffy Eyes** - Eye puffiness and under-eye swelling
4. **Clear Skin** - Healthy, clear skin without visible issues

## 📦 Requirements

```
tensorflow==2.19.0
streamlit==1.51.0
opencv-python==4.12.0.88
pillow==12.0.0
numpy==2.1.3
pandas==2.2.3
scikit-learn==1.8.0
matplotlib==3.10.7
seaborn==0.13.2
```

## 🎓 How It Works

1. **Data Preprocessing**
   - Load images from dataset folders
   - Resize to 224×224 pixels
   - Convert BGR → RGB color space
   - Apply EfficientNet preprocessing

2. **Transfer Learning**
   - Load EfficientNetB0 pretrained on ImageNet
   - Add custom classification head (Dense layer with softmax)
   - Train on skin condition dataset

3. **Two-Stage Training**
   - Stage 1: Freeze base model, train only classification head
   - Stage 2: Fine-tune frozen layers for improved accuracy

4. **Inference**
   - Preprocess input image
   - Pass through trained model
   - Output probability distribution across 4 classes
   - Display prediction with confidence score

## 📝 Model Files

- **final_efficientnet_model1.h5** (36.2 MB)
  - Complete trained model with all layers
  - Ready for inference
  - Compatible with TensorFlow/Keras

## 🔄 Retraining

To retrain the model with new images:

1. Add images to respective folders in `datasets/`
2. Run the Jupyter notebook
3. The model will preprocess, train, and save the new version

## 📊 Outputs Generated

After training:
- `X1_data_224_rgb.npy` - Preprocessed image data
- `y1_labels_one_hot.npy` - One-hot encoded labels
- `class_distribution_plot.png` - Data distribution chart
- `training_curves.png` - Accuracy/loss over epochs
- `confusion_matrix.png` - Model performance matrix
- `final_efficientnet_model1.h5` - Trained model

## 🎨 Streamlit Interface

The web app provides:
- Drag-and-drop image upload
- Real-time classification
- Confidence visualization
- Batch prediction capability
- Results export
- Prediction logging with timestamps

## ⚠️ Important Notes

- Model is trained on 1,201 skin images across 4 categories
- Best used as a screening tool, not a diagnostic tool
- Always consult healthcare professionals for medical advice
- Image quality affects prediction accuracy
- Works best with well-lit, clear face images

## 📧 Contact & Support

For questions or improvements, refer to the notebook for detailed implementation steps.

## 📄 License

This project is created for educational and demonstration purposes.

---

**Last Updated**: February 9, 2026
**Model Accuracy**: 86.72%
**Dataset Size**: 1,201 images
