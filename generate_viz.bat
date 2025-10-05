@echo off
echo ========================================
echo ExoClassify - Generate Visualizations
echo ========================================
echo.

echo Generating all visualizations...
echo This may take 30-60 seconds...
echo.

python generate_visualizations.py

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ========================================
    echo ✅ Success!
    echo ========================================
    echo.
    echo Visualizations have been generated in the 'visualizations' folder.
    echo You can now start the Flask server to view them.
    echo.
    echo Run: python flask_app.py
    echo.
) else (
    echo.
    echo ========================================
    echo ❌ Error!
    echo ========================================
    echo.
    echo Failed to generate visualizations.
    echo Please check that:
    echo   1. Python is installed
    echo   2. Dependencies are installed: pip install -r requirements.txt
    echo   3. The CSV file exists in this folder
    echo.
)

pause
