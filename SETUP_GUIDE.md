# ExoClassify Setup Guide

Complete step-by-step guide to get the ExoClassify web application running.

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Web browser (Chrome, Firefox, Edge, etc.)

## Installation Steps

### Step 1: Install Python Dependencies

Open a terminal/command prompt in the `another` folder and run:

```bash
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- Flask-CORS (cross-origin support)
- pandas (data manipulation)
- numpy (numerical computing)
- scikit-learn (machine learning)
- joblib (model serialization)
- seaborn & matplotlib (visualization)

### Step 2: Train the Machine Learning Model

The model needs to be trained before the web app can make predictions.

```bash
python app.py
```

**What this does:**
1. Loads the Kepler exoplanet dataset (CSV file)
2. Engineers 6 features from raw data
3. Trains a Random Forest classifier with 600 trees
4. Evaluates performance on test set
5. Saves the trained model as `kepler_rf_planet_classifier.joblib`

**Expected output:**
- Training/test split information
- Accuracy and F1-score metrics
- Classification report
- Confusion matrix plot
- ROC curve plot
- Sample prediction on test data

**Time:** ~30-60 seconds depending on your computer

### Step 3: Start the Flask Web Server

Once the model is trained, start the server:

```bash
python flask_app.py
```

**Or on Windows, double-click:**
```
start_server.bat
```

**Expected output:**
```
============================================================
ExoClassify - Exoplanet Classification System
============================================================

Model loaded successfully from kepler_rf_planet_classifier.joblib
Server starting...
Open your browser to: http://localhost:5000

Press Ctrl+C to stop the server
```

### Step 4: Open the Web Application

Open your web browser and navigate to:

```
http://localhost:5000
```

You should see the ExoClassify interface with:
- Header with logo and navigation
- Classification form with input fields
- Results panel (initially empty)
- About section with project information

## Using the Application

### Making a Classification

1. **Enter Parameters:**
   - **Transit Depth (ppm)**: How much the star's brightness dims (100-50000)
     - Example: 1000 ppm = 0.1% brightness drop
   
   - **Transit Duration (hours)**: How long the transit lasts (0.1-20)
     - Example: 3.0 hours for an Earth-like planet
   
   - **Signal-to-Noise Ratio**: Quality of the detection signal (5-1000)
     - Example: 35 = strong, clear signal

2. **Click "Classify Candidate"**

3. **View Results:**
   - Predicted disposition (CONFIRMED or FALSE POSITIVE)
   - Confidence score (0-100%)
   - Most important features
   - Recommendation for follow-up

### Example Test Cases

**Strong Planet Candidate:**
- Transit Depth: 1000 ppm
- Duration: 3.0 hours
- SNR: 35
- Expected: CONFIRMED with high confidence

**Weak Signal (Likely False Positive):**
- Transit Depth: 100 ppm
- Duration: 1.0 hours
- SNR: 8
- Expected: FALSE POSITIVE with lower confidence

**Large Planet:**
- Transit Depth: 5000 ppm
- Duration: 5.0 hours
- SNR: 50
- Expected: CONFIRMED with very high confidence

## Testing the API

To verify the API is working correctly, run the test script:

```bash
python test_api.py
```

This will:
- Test the homepage endpoint
- Test classification with multiple examples
- Test the stats endpoint
- Display results summary

## Troubleshooting

### Problem: "Model file not found"
**Solution:** Run `python app.py` first to train and save the model

### Problem: "Port 5000 already in use"
**Solution:** 
1. Stop any other Flask apps running
2. Or change the port in `flask_app.py`:
   ```python
   app.run(debug=True, host='0.0.0.0', port=5001)
   ```
   Then access at `http://localhost:5001`

### Problem: "Module not found" errors
**Solution:** Install dependencies:
```bash
pip install -r requirements.txt
```

### Problem: Page loads but classification doesn't work
**Solution:**
1. Check browser console for JavaScript errors (F12)
2. Verify Flask server is running and showing no errors
3. Try the test script: `python test_api.py`

### Problem: Plots don't show in app.py
**Solution:** This is normal if running without a display. The model still trains and saves correctly.

## File Structure

```
another/
├── app.py                              # Model training script
├── flask_app.py                        # Flask web server
├── index.html                          # Frontend interface
├── requirements.txt                    # Python dependencies
├── README.md                           # Project documentation
├── SETUP_GUIDE.md                      # This file
├── test_api.py                         # API testing script
├── start_server.bat                    # Windows startup script
├── kepler_rf_planet_classifier.joblib  # Trained model (generated)
└── cumulative_2025.10.03_09.19.15_with_flux.csv  # Dataset
```

## Next Steps

Once everything is working:

1. **Experiment with different parameters** to see how the model responds
2. **Check the feature importance** to understand what drives predictions
3. **Review the About section** to learn about the methodology
4. **Modify the model** in `app.py` to try different algorithms or features
5. **Customize the interface** in `index.html` to add new features

## API Documentation

### POST /api/classify

Classify an exoplanet candidate.

**Request:**
```json
{
  "koi_depth": 1000,
  "koi_duration": 3.0,
  "koi_model_snr": 35
}
```

**Response:**
```json
{
  "disposition": "CONFIRMED",
  "confidence": 85.3,
  "recommendation": "This candidate shows strong characteristics of a confirmed exoplanet...",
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

Get dataset statistics.

**Response:**
```json
{
  "total_candidates": 5000,
  "confirmed_planets": 718,
  "false_positives": 398,
  "avg_period": 30.1
}
```

## Support

For issues or questions:
1. Check this guide first
2. Review the README.md
3. Check the Flask server console for error messages
4. Run the test script to diagnose API issues

## Credits

- **Data Source**: NASA Kepler Mission
- **ML Framework**: scikit-learn
- **Web Framework**: Flask
- **Frontend**: HTML5, CSS3, JavaScript

Happy exoplanet hunting! 🚀🪐
