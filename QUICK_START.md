# 🚀 DermalScan AI - Quick Start Guide

## ⚡ 30-Second Setup

### Option 1: Automatic Setup (Recommended)
```bash
python run.py
```
This will:
1. ✅ Verify all files are present
2. ✅ Update model paths automatically
3. ✅ Start the Streamlit app
4. ✅ Open in your browser at http://localhost:8503

### Option 2: Manual Setup
```bash
# Navigate to the streamlit app folder
cd streamlit_app

# Run the Streamlit app
streamlit run model.py
```

## 📁 Project Contents

### 🧠 Models (`models/`)
- **final_efficientnet_model1.h5** - Your trained skin analysis model
  - 86.72% validation accuracy
  - 1,201 images training data
  - 4 skin condition classes

### 📊 Datasets (`datasets/`)
Organized by skin condition:
- `wrinkles/` - 300 images
- `dark spots/` - 301 images
- `puffy eyes/` - 300 images
- `clear skin/` - 300 images

### 📓 Notebooks (`notebooks/`)
- **Final_Milestone_2(Module_3).ipynb** - Complete training code
  - Data preprocessing
  - EfficientNetB0 training
  - Model evaluation
  - Confusion matrix analysis

### 🌐 Web App (`streamlit_app/`)
- **model.py** - Interactive web application
  - Upload and predict skin conditions
  - View confidence scores
  - Export predictions
  - See prediction history

### 📈 Outputs (`outputs/`)
Training results and visualizations:
- Preprocessed training data (.npy files)
- Training curves (accuracy/loss plots)
- Confusion matrix
- Class distribution chart

## 🎯 Using the App

### Upload Image
1. Click "Upload Image" or drag-and-drop
2. Select a clear face/skin photo
3. Wait for prediction

### View Results
- **Prediction**: Which skin condition detected
- **Confidence**: How confident (0-100%)
- **Details**: Per-class probability breakdown

### Export Results
- Download as CSV for records
- Generate prediction report
- View prediction history

## 🔍 Understanding Results

### Classes Explained

**Wrinkles** (81% precision)
- Fine lines and age-related creasing
- Preventable with proper skincare

**Dark Spots** (95% precision ⭐)
- Hyperpigmentation and age spots
- Common in sun-exposed areas

**Puffy Eyes** (83% precision)
- Under-eye swelling and puffiness
- Often related to sleep/hydration

**Clear Skin** (88% precision)
- Healthy skin without visible issues
- Best model performance on this class

## 💡 Tips for Best Results

✅ **Do:**
- Use well-lit photos
- Ensure face is clearly visible
- Clean lens/camera
- Use recent photos
- Multiple angles recommended

❌ **Don't:**
- Use low-quality/blurry images
- Take photos with harsh shadows
- Use filtered/edited images
- Cover face with hands
- Use images of others' skin tone only

## 📊 Model Details

- **Architecture**: EfficientNetB0 + Custom Head
- **Framework**: TensorFlow/Keras
- **Input**: 224×224 RGB images
- **Output**: Probability for 4 classes
- **Training**: 80 epochs total (40+40)
- **Dataset**: 1,201 real skin images

## 🆘 Troubleshooting

### App won't start
```bash
# Check Python installation
python --version

# Install missing packages
pip install streamlit tensorflow opencv-python pillow

# Try running again
python run.py
```

### Model not found error
1. Verify `models/final_efficientnet_model1.h5` exists
2. Check file path in `streamlit_app/model.py`
3. Update manually if needed

### Slow predictions
- Model loads at startup (~2-3 minutes first time)
- First prediction may take longer
- Subsequent predictions are faster

### Out of memory
- Reduce batch size in code
- Use lower resolution images
- Close other applications

## 📝 Next Steps

1. **Test the Model**
   - Run `python run.py`
   - Upload test images
   - Review predictions

2. **Retrain with New Data**
   - Add images to `datasets/` folders
   - Run notebook to retrain
   - Export new model

3. **Deploy**
   - Use Streamlit Cloud: https://streamlit.io/cloud
   - Docker containerization
   - Cloud API endpoints

## 📊 Training Your Own Data

To retrain with additional images:

1. Add images to `datasets/<class_name>/`
2. Open `notebooks/Final_Milestone_2(Module_3).ipynb`
3. Run cells in order (1-7 for training)
4. New model saved automatically

## 🔗 File Locations

```
C:\Users\Lenovo\Desktop\dermal scan ai\
├── run.py                          ← Run this!
├── README.md                       ← Full documentation
├── QUICK_START.md                  ← This file
├── models/
│   └── final_efficientnet_model1.h5
├── streamlit_app/
│   └── model.py
├── notebooks/
│   └── Final_Milestone_2(Module_3).ipynb
├── datasets/
│   ├── wrinkles/
│   ├── dark spots/
│   ├── puffy eyes/
│   └── clear skin/
└── outputs/
    ├── *.npy (data)
    └── *.png (plots)
```

## ✨ Features

- 🎨 Beautiful, intuitive interface
- 📊 Real-time predictions
- 📈 Confidence visualization
- 📁 Batch processing
- 💾 Result export
- 📝 Prediction logging
- 🎯 86.72% accuracy

## 📧 Support

For detailed technical information, see:
- `README.md` - Full documentation
- `notebooks/Final_Milestone_2(Module_3).ipynb` - Code & explanations

---

**Ready?** Run `python run.py` and start analyzing skin conditions! 🚀
