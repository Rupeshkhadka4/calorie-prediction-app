@echo off
echo Starting Calorie Prediction App...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

REM Install dependencies if needed
echo Installing dependencies...
pip install flask pandas numpy scikit-learn

REM Create directories if they don't exist
if not exist "model" mkdir model
if not exist "dataset" mkdir dataset
if not exist "templates" mkdir templates

REM Run the Flask app
echo.
echo Starting Flask server...
echo Open your browser and go to: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
python app.py

pause