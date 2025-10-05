@echo off
echo ========================================
echo ExoClassify - Starting Flask Server
echo ========================================
echo.

REM Check if model exists
if not exist "kepler_rf_planet_classifier.joblib" (
    echo ERROR: Model file not found!
    echo Please run app.py first to train the model.
    echo.
    echo Run: python app.py
    echo.
    pause
    exit /b 1
)

echo Model found! Starting server...
echo.
echo Open your browser to: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

python flask_app.py

pause
