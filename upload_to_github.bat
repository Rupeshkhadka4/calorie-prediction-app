@echo off
echo Uploading Calorie Prediction App to GitHub...
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed!
    echo.
    echo Please install Git first:
    echo 1. Go to https://git-scm.com/download/windows
    echo 2. Download and install Git
    echo 3. Restart this script
    echo.
    pause
    exit /b 1
)

echo Git is installed. Proceeding with setup...
echo.

REM Initialize repository if not already done
if not exist ".git" (
    echo Initializing Git repository...
    git init
    echo.
)

REM Configure git if not already done
git config user.name >nul 2>&1
if errorlevel 1 (
    set /p username="Enter your GitHub username: "
    set /p email="Enter your GitHub email: "
    git config --global user.name "%username%"
    git config --global user.email "%email%"
    echo Git configured successfully!
    echo.
)

REM Add all files
echo Adding files to repository...
git add .
echo.

REM Create commit
echo Creating initial commit...
git commit -m "Initial commit: AI Calorie Prediction Web App

Features:
- Flask web application with responsive UI
- CNN model for calorie prediction with TensorFlow
- Nutritional database with 100+ food items
- Image processing and food recognition
- Fallback estimation system
- Cross-platform compatibility
- Modern responsive design
- Real-time AJAX predictions
- Comprehensive error handling"

echo.
echo Repository initialized successfully!
echo.
echo NEXT STEPS:
echo 1. Go to https://github.com/new
echo 2. Create a new repository named: calorie-prediction-app
echo 3. Copy the repository URL
echo 4. Run these commands:
echo.
echo    git remote add origin YOUR_REPO_URL
echo    git branch -M main
echo    git push -u origin main
echo.
echo Example:
echo    git remote add origin https://github.com/yourusername/calorie-prediction-app.git
echo    git branch -M main
echo    git push -u origin main
echo.
pause