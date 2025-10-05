# ExoClassify - Exoplanet Classification System

AI-powered web application for classifying exoplanet candidates using NASA Kepler mission data.

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate Visualizations (First Time Only)
```bash
python generate_visualizations.py
```
Or on Windows: `generate_viz.bat`

This creates 10 interactive visualizations in the `visualizations/` folder.

### 3. Train the Model (if not already done)
```bash
python app.py
```
This will:
- Load the Kepler dataset
- Engineer features
- Train a Random Forest classifier
- Save the model as `kepler_rf_planet_classifier.joblib`

### 4. Start the Flask Server
```bash
python flask_app.py
```
Or on Windows, double-click:
```
start_server.bat
```

### 5. Open Your Browser
Navigate to: **http://localhost:5000**

## Features

### Classification Interface
- Enter all 6 model parameters:
  1. **Flux Drop (ppm)** - Transit depth in parts per million
  2. **Transit Duration (hours)** - How long the transit lasts
  3. **Impact Parameter (0-1)** - Transit geometry (0=central, 1=grazing)
  4. **Even-Odd Flag (0/1)** - Depth mismatch indicator
  5. **Signal-to-Noise Ratio** - Detection quality
  6. **Stellar Radius (solar radii)** - Star size
- Get instant predictions:
  - CONFIRMED or FALSE POSITIVE
  - Confidence score
  - Feature importance
  - Recommendations

### Machine Learning Model
- **Algorithm**: Random Forest Classifier (600 trees)
- **Features**: 6 engineered parameters
  - log_flux_drop
  - depth_per_dur (depth/duration ratio)
  - impact parameter
  - even-odd flag
  - signal-to-noise ratio
  - stellar radius
- **Preprocessing**: StandardScaler normalization
- **Class Balancing**: Weighted classes for imbalanced data

## API Endpoints

### POST /api/classify
Classify an exoplanet candidate.

**Request Body:**
```json
{
  "flux_drop_ppm": 1000,
  "koi_depth": 1000,
  "koi_duration": 3.0,
  "koi_impact": 0.2,
  "koi_fpflag_co": 0,
  "koi_model_snr": 35,
  "koi_srad": 1.0
}
```

**Response:**
```json
{
  "disposition": "CONFIRMED",
  "confidence": 85.3,
  "recommendation": "This candidate shows strong characteristics...",
  "important_features": [
    "snr: 0.342",
    "log_flux_drop: 0.289",
    "depth_per_dur: 0.187"
  ],
  "prediction_probability": {
    "false_positive": 14.7,
    "confirmed": 85.3
  }
}
```

### GET /api/stats
Get summary statistics about the dataset.

## Project Structure

```
another/
├── app.py                              # Model training script
├── flask_app.py                        # Flask web server
├── index.html                          # Frontend interface
├── requirements.txt                    # Python dependencies
├── start_server.bat                    # Windows startup script
├── kepler_rf_planet_classifier.joblib  # Trained model (generated)
└── cumulative_2025.10.03_09.19.15_with_flux.csv  # Dataset
```

## Technology Stack

- **Backend**: Flask, Python 3.x
- **ML**: scikit-learn, pandas, numpy
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with gradient themes
- **Icons**: Font Awesome 6.0

## Model Performance

The Random Forest classifier achieves:
- High accuracy on test set
- Balanced precision/recall for both classes
- Robust feature importance rankings
- Cross-validated performance metrics

## Tips for Best Results

1. **Flux Drop**: Typical values 100-10000 ppm (Earth-like ~84 ppm, Jupiter-like ~10000 ppm)
2. **Duration**: Most transits last 1-10 hours
3. **Impact Parameter**: 0.0-0.3 = central transit (good), 0.7-1.0 = grazing (suspicious)
4. **Even-Odd Flag**: 0 = no mismatch (good), 1 = mismatch detected (likely false positive)
5. **SNR**: Higher values (>20) indicate stronger, more trustworthy detections
6. **Stellar Radius**: 1.0 = Sun-like star, 0.5 = small star, 2.0 = large star
7. **Confidence Interpretation**:
   - >80%: High confidence
   - 60-80%: Moderate confidence
   - <60%: Low confidence, needs review

## Troubleshooting

**Model not found error:**
- Run `python app.py` first to train and save the model

**Port already in use:**
- Change the port in `flask_app.py`: `app.run(port=5001)`

**Import errors:**
- Install dependencies: `pip install -r requirements.txt`

## Credits

Built with NASA Kepler mission data and powered by machine learning.

© 2025 ExoClassify
