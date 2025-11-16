# Streamlit App - Face Recognition Showcase

## 🚀 Quick Start

### 1. Install Dependencies

Make sure you have all dependencies installed:

```bash
source venv/bin/activate
pip install -r requirements.txt
```

This will install Streamlit and Seaborn in addition to the existing dependencies.

### 2. Run the App

**Option 1: Using the run script**
```bash
source venv/bin/activate
bash run_app.sh
```

**Option 2: Direct command**
```bash
source venv/bin/activate
streamlit run app.py
```

### 3. Access the App

The app will automatically open in your browser at:
- **Local URL**: http://localhost:8501
- **Network URL**: http://[your-ip]:8501

## 📱 App Features

### 🏠 Home Page
- Project overview
- Performance metrics
- Technology stack information
- Quick start guide

### 🧪 Test Your Photo
- Upload any image with a face
- Real-time face detection and recognition
- Visual distance scores comparison
- Recognition results with confidence metrics

### 📊 Evaluation Results
- Confusion matrix visualization
- Detailed performance metrics
- Metrics explanation

### 📖 About
- Project documentation
- Technical details
- Code structure
- Getting started guide

## 🎯 How to Use

1. **Navigate to "🧪 Test Your Photo"** in the sidebar
2. **Upload an image** (JPG, JPEG, or PNG format)
3. **Wait for processing** - the system will:
   - Detect the face in your image
   - Compute face embedding
   - Compare with known faces in the database
   - Show recognition results
4. **View results**:
   - Recognition status (recognized/not recognized)
   - Distance scores for all known faces
   - Visual bar chart of distances
   - Detailed distance table

## 📋 Requirements

- Python 3.11+
- All packages from `requirements.txt`
- Sample data in `4CelebritiesPreset/` folder

## 🐛 Troubleshooting

**App won't start:**
- Make sure virtual environment is activated
- Check that all dependencies are installed: `pip install -r requirements.txt`

**No face detected:**
- Ensure the uploaded image contains a clear, visible face
- Try a different image with better lighting/angle

**Known faces not loading:**
- Verify `4CelebritiesPreset/` folder exists
- Check that it contains subfolders with person names
- Each subfolder should contain face images

**Port already in use:**
- Streamlit will try to use port 8501 by default
- If busy, it will try 8502, 8503, etc.
- Or specify a port: `streamlit run app.py --server.port 8502`

## 📸 Tips for Best Results

1. **Clear face images**: Use photos with clear, front-facing faces
2. **Good lighting**: Well-lit images work better
3. **Single face**: Images with one clear face work best
4. **Known faces**: The system recognizes faces from `4CelebritiesPreset/` folder

## 🔧 Customization

### Change the Preset Folder

Edit `app.py` and change:
```python
preset_folder = "4CelebritiesPreset"
```

### Adjust Recognition Threshold

Edit `config.py`:
```python
THRESHOLD = 0.9  # Lower = stricter, Higher = more lenient
```

### Add More Known Faces

Add folders to `4CelebritiesPreset/`:
```
4CelebritiesPreset/
  ├── person1/
  │   ├── image1.jpg
  │   └── image2.jpg
  ├── person2/
  │   └── ...
```

## 📊 Performance

The app uses caching to speed up:
- Known faces are loaded once and cached
- Face detection models are cached
- Results update in real-time

## 🌐 Deployment

To deploy this app:

1. **Streamlit Cloud**: Push to GitHub and deploy via streamlit.io
2. **Heroku**: Use the Streamlit buildpack
3. **Docker**: Create a Dockerfile with dependencies
4. **Local Network**: Share the network URL with others

## 📝 Notes

- The app processes images in real-time
- Large images may take longer to process
- Face detection requires a clear, visible face
- Recognition accuracy depends on image quality and known face database

