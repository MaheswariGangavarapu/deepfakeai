# 🛡️ Deepfake Shield - Deepfake Detection System

A complete deep learning-based deepfake detection system using Streamlit with advanced video analysis capabilities.

## Features

✅ **Video Upload** - Upload videos in multiple formats (MP4, MOV, AVI, MKV, FLV, WMV)
✅ **Frame Extraction** - Automatically extracts 1 frame per second from videos
✅ **Face Detection** - Detects and extracts the largest face from each frame with padding
✅ **Deepfake Prediction** - Uses CNN model optimized for 128x128 RGB images
✅ **Median Scoring** - Uses median instead of mean for robust final score calculation
✅ **Progress Visualization** - Real-time progress bars during processing
✅ **Classification System** - Three-tier classification (Real, Fake, Uncertain)
✅ **Top 5 Suspicious Frames** - Displays the 5 frames with highest fake probability
✅ **Comprehensive Results** - Shows all predictions in a detailed table
✅ **Error Handling** - Robust error handling that prevents crashes

## Project Structure

```
deepfake-shield/
├── app.py                 # Main Streamlit application
├── predict.py             # CNN model prediction module
├── face_crop.py           # Face detection and extraction module
├── requirements.txt       # Python dependencies
├── models/
│   └── cnn_model.h5      # Pre-trained CNN model (must be present)
├── uploads/              # Uploaded video files (auto-created)
├── frames/               # Extracted frames from videos (auto-created)
├── faces/                # Extracted face images (auto-created)
└── README.md             # This file
```

## Installation & Setup

### Step 1: Install Python Dependencies

Open PowerShell/Command Prompt and run:

```bash
cd e:\softwares\deepfake-shield
python -m pip install -r requirements.txt
```

**Required packages:**
- `streamlit` - Web interface framework
- `tensorflow` - Deep learning framework
- `opencv-python` - Computer vision library
- `numpy` - Numerical computing
- `Pillow` - Image processing
- `scipy`, `scikit-learn`, `matplotlib` - Supporting libraries

### Step 2: Ensure Model File

Make sure you have the pre-trained CNN model:
- Place `cnn_model.h5` in the `models/` folder
- The model should expect 128×128 RGB images

### Step 3: Create Folders (Auto-created on first run)

The application automatically creates these folders:
- `uploads/` - Stores uploaded videos
- `frames/` - Stores extracted frames
- `faces/` - Stores extracted faces

## How to Run

### Option A: Using Command Line (Recommended)

```bash
cd e:\softwares\deepfake-shield
python -m streamlit run app.py
```

This will:
1. Start the Streamlit development server
2. Automatically open your default browser to `http://localhost:8501`
3. Display the application interface

### Option B: Using Windows Terminal

```powershell
Set-Location e:\softwares\deepfake-shield
streamlit run app.py
```

### Option C: Using Python Directly

```bash
cd e:\softwares\deepfake-shield
python -m streamlit run app.py --logger.level=error
```

## Usage Guide

### Step 1: Upload Video
- Click the **"Select a video file"** uploader
- Choose a video file (MP4, MOV, AVI, MKV, FLV, or WMV)
- Click **"Preview uploaded video"** to verify the video

### Step 2: Run Detection
- Click the **"🚀 Run Deepfake Detection"** button
- The system will process in stages:
  1. **Clear previous data** - Removes old frames and faces
  2. **Extract frames** - Pulls 1 frame per second from video
  3. **Extract faces** - Detects and crops the largest face from each frame
  4. **Predict** - Runs deepfake AI model on each face

### Step 3: Review Results

The results include:

**📊 Detection Results:**
- Fake Probability (0-100%)
- Real Probability (0-100%)

**🏷️ Classification:**
- **LIKELY FAKE/DEEPFAKE** if Fake Score ≥ 80%
- **LIKELY REAL** if Fake Score ≤ 50%
- **UNCERTAIN** if Fake Score is between 50-80%

**🔍 Top 5 Suspicious Frames:**
- Displays 5 face images with highest fake scores
- Shows individual fake probabilities for each

**📋 All Face Predictions:**
- Complete table of all detected faces
- Sorted by fake probability (highest to lowest)

## How It Works

### 1. Frame Extraction
- Reads video at its native FPS
- Extracts exactly 1 frame per second
- Saves frames as JPEG images

### 2. Face Detection
- Uses Haar Cascade Classifier (OpenCV)
- Detects frontal faces in each frame
- Selects the **largest** face by area
- Adds 40-pixel padding around face
- Ignores faces smaller than 100×100 pixels

### 3. Image Preprocessing
- **Resize**: Converts all faces to exactly 128×128 pixels
- **Color**: Converts BGR (OpenCV) to RGB (model requirement)
- **Normalization**: Divides pixel values by 255.0 → Range [0, 1]
- **Batching**: Adds batch dimension for model input

### 4. Prediction
- CNN model processes normalized 128×128 RGB image
- Returns probability score (0.0 to 1.0)
- 0.0 = Real, 1.0 = Fake

### 5. Final Score Calculation
- Collects all face prediction scores
- **Uses MEDIAN** (not mean) for robustness
- Converts to percentage (0-100%)
- Applies classification thresholds

## Classification Thresholds

| Threshold | Classification | Fake Probability |
|-----------|-----------------|-----------------|
| ≥ 80% | ⚠️ LIKELY FAKE/DEEPFAKE | Very High Confidence |
| 50% - 80% | ❓ UNCERTAIN | Borderline Case |
| ≤ 50% | ✅ LIKELY REAL | Very High Confidence |

*These thresholds can be modified in `app.py` (lines 18-19)*

## Error Handling

The application handles these scenarios gracefully:

- **Invalid Video Format** → Error message shown
- **No Faces Detected** → Error message shown
- **Problematic Frames** → Skipped automatically
- **Model Not Found** → Clear error with instructions
- **Corrupted Images** → Skipped with warning message

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'streamlit'"

**Solution**: Install dependencies
```bash
python -m pip install -r requirements.txt
```

### Issue: "Cannot open video file" Error

**Solution**: 
- Check video format (use MP4 if unsure)
- Ensure video file is not corrupted
- Try converting video to MP4 using ffmpeg

### Issue: "No faces detected"

**Solution**:
- Video must have clear frontal faces
- Ensure good lighting in videos
- Try a different video with more visible faces

### Issue: "Model not found at models/cnn_model.h5"

**Solution**:
- Ensure `cnn_model.h5` is in the `models/` folder
- Check file path is correct
- Verify file is not corrupted

### Issue: Streamlit Not Starting

**Solution**: Try running with explicit Python interpreter
```bash
python -m streamlit run app.py --logger.level=error
```

## Performance Tips

1. **Use shorter videos** - 10-30 seconds for faster processing
2. **Clear faces help** - Videos with clear frontal faces work best
3. **Check RAM** - TensorFlow models require 4+ GB RAM
4. **GPU Optional** - CPU works fine, GPU speeds up predictions
5. **Batch Processing** - Adjust settings if processing many videos

## File Size Considerations

- **Model**: cnn_model.h5 (~50-200 MB)
- **Video Upload Limit**: Typically 500 MB (adjustable in Streamlit config)
- **Extracted Frames**: ~500 KB per frame
- **Extracted Faces**: ~20-50 KB per face

## Configuration for Production

Create `.streamlit/config.toml` in project directory:

```toml
[server]
maxUploadSize = 800
enableXsrfProtection = false

[client]
showErrorDetails = false

[logger]
level = "error"
```

## Model Information

- **Input**: 128×128 RGB image (normalized to [0, 1])
- **Output**: Probability score (0.0 = Real, 1.0 = Fake)
- **Architecture**: CNN trained on deepfake datasets
- **Framework**: Keras/TensorFlow

## Important Notes

⚠️ **Accuracy**: Model accuracy depends on training data quality
⚠️ **False Positives**: Heavily edited or compressed videos may be flagged as fake
⚠️ **Privacy**: All uploaded videos are processed locally and not stored
⚠️ **Testing**: Always test with sample videos first

## Common Parameters

Edit these lines in `app.py` to customize behavior:

```python
THRESHOLD_FAKE = 80          # Mark as Fake if score >= this (%)
THRESHOLD_REAL = 50          # Mark as Real if score <= this (%)
MIN_FACE_SIZE = 100          # Minimum face width/height (pixels)
PADDING = 40                 # Padding around detected face (pixels)
```

## License & Attribution

This project uses:
- **Streamlit** - Open-source web framework
- **TensorFlow/Keras** - Deep learning framework
- **OpenCV** - Computer vision library
- **Haar Cascade** - OpenCV's face detection classifier

## Support

For issues or questions:
1. Check the Troubleshooting section above
2. Verify all files are in correct locations
3. Ensure Python version is 3.8 or higher
4. Check TensorFlow compatibility with your system

---
**Project Type**: B.Tech Project (R23)  
**Student**: Maheswari Gangavarapu  
**College**: Lakireddy Balireddy College of Engineering
**Created**: February 2026
**Status**: Fully Working ✅


