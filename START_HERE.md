# 🚀 START HERE - ExoClassify

Welcome to **ExoClassify** - an AI-powered exoplanet classification system!

## ⚡ Quick Start (5 minutes)

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Generate Visualizations (First Time Only)
```bash
python generate_visualizations.py
```
Or on Windows: `generate_viz.bat`

### 3️⃣ Start the Server
```bash
python flask_app.py
```

### 4️⃣ Open Your Browser
Navigate to: **http://localhost:5000**

### 5️⃣ Explore!
- **Dashboard** - View 10 interactive visualizations
- **Classify** - Enter test values:
  - Transit Depth: 1000 ppm
  - Duration: 3.0 hours
  - SNR: 35
- **Advanced Analysis** - Explore 3D parameter space
- **Flux Patterns** - Compare confirmed vs false positive patterns
- **Even-Odd**: 0 (no mismatch)
- **SNR**: 35
- **Stellar Radius**: 1.0

Click **"Classify Candidate"** and see the results!

---

## 📚 What to Read Next

### If you want to...

**Get running fast** → Read [QUICK_START.txt](QUICK_START.txt)

**Learn how to install** → Read [SETUP_GUIDE.md](SETUP_GUIDE.md)

**Understand the project** → Read [README.md](README.md)

**See all documentation** → Read [INDEX.md](INDEX.md)

**Verify installation** → Read [CHECKLIST.md](CHECKLIST.md)

**Understand architecture** → Read [ARCHITECTURE.txt](ARCHITECTURE.txt)

**Deep dive** → Read [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

---

## ❓ Common Questions

### Q: The model file is missing!
**A:** Run `python app.py` first to train the model.

### Q: Port 5000 is already in use!
**A:** Change the port in `flask_app.py` (line 95) to 5001 or another port.

### Q: I get import errors!
**A:** Make sure you ran `pip install -r requirements.txt`

### Q: How do I test if it's working?
**A:** Run `python test_api.py` to test all endpoints.

---

## 🎯 What is ExoClassify?

ExoClassify uses machine learning to classify exoplanet candidates from NASA's Kepler mission. 

**Input:** Transit depth, duration, and signal-to-noise ratio

**Output:** Classification (CONFIRMED or FALSE POSITIVE) with confidence score

**Technology:** Random Forest classifier trained on 5000+ candidates

---

## 📁 Key Files

- **flask_app.py** - Web server (run this!)
- **index.html** - Web interface
- **app.py** - Model training script
- **test_api.py** - API testing
- **requirements.txt** - Dependencies

---

## 🎓 Example Usage

### Strong Planet Candidate (Earth-like)
```
Flux Drop: 1000 ppm
Duration: 3.0 hours
Impact: 0.2 (central transit)
Even-Odd: 0 (no mismatch)
SNR: 35
Stellar Radius: 1.0
→ Result: CONFIRMED (high confidence)
```

### Weak Signal (False Positive)
```
Flux Drop: 100 ppm
Duration: 1.0 hours
Impact: 0.8 (grazing transit)
Even-Odd: 1 (mismatch detected!)
SNR: 8
Stellar Radius: 1.0
→ Result: FALSE POSITIVE (low confidence)
```

### Large Planet (Jupiter-like)
```
Flux Drop: 5000 ppm
Duration: 5.0 hours
Impact: 0.1 (central transit)
Even-Odd: 0 (no mismatch)
SNR: 50
Stellar Radius: 1.0
→ Result: CONFIRMED (very high confidence)
```

---

## 🔧 Troubleshooting

**Problem:** Server won't start
- Check if Python is installed: `python --version`
- Check if dependencies are installed: `pip list`

**Problem:** Page loads but classification doesn't work
- Check Flask console for errors
- Open browser console (F12) for JavaScript errors
- Run `python test_api.py` to diagnose

**Problem:** Incorrect predictions
- Verify model file exists: `kepler_rf_planet_classifier.joblib`
- Retrain if needed: `python app.py`

---

## 🎉 You're Ready!

1. ✅ Install dependencies: `pip install -r requirements.txt`
2. ✅ Start server: `python flask_app.py`
3. ✅ Open browser: http://localhost:5000
4. ✅ Make predictions!

**Need more help?** Check [INDEX.md](INDEX.md) for complete documentation guide.

---

**Happy exoplanet hunting!** 🪐✨

*Built with NASA Kepler data and machine learning*
