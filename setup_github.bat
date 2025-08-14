@echo off
echo Setting up GitHub repository for Calorie Prediction App...
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo Git is not installed or not in PATH
    echo Please install Git from https://git-scm.com/
    pause
    exit /b 1
)

REM Initialize git repository if not already done
if not exist ".git" (
    echo Initializing Git repository...
    git init
)

REM Add all files
echo Adding files to Git...
git add .

REM Create initial commit
echo Creating initial commit...
git commit -m "Initial commit: AI Calorie Prediction Web App

Features:
- Flask web application with responsive UI
- CNN model for calorie prediction
- Nutritional database with 100+ foods
- Image processing capabilities
- Fallback estimation system
- Cross-platform compatibility"

echo.
echo Repository setup complete!
echo.
echo Next steps:
echo 1. Create a new repository on GitHub.com
echo 2. Copy the repository URL
echo 3. Run: git remote add origin YOUR_REPO_URL
echo 4. Run: git branch -M main
echo 5. Run: git push -u origin main
echo.
echo Example:
echo git remote add origin https://github.com/yourusername/calorie-prediction-app.git
echo git branch -M main
echo git push -u origin main
echo.
pause