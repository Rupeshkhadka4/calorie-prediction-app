@echo off
echo Fixing numpy/pandas compatibility issue...
echo.

echo Step 1: Uninstalling conflicting packages...
pip uninstall -y numpy pandas scikit-learn

echo.
echo Step 2: Installing compatible versions...
pip install numpy==1.24.3
pip install pandas==2.0.3
pip install scikit-learn==1.3.0
pip install flask==2.3.3

echo.
echo Step 3: Testing installation...
python -c "import numpy; import pandas; import flask; print('All packages imported successfully!')"

echo.
echo Fix complete! Try running the app again with: python app.py
pause