# 🍎 AI Calorie Prediction Web App

A modern web application that predicts calories from nutritional information using machine learning. Built with Flask backend and responsive HTML/CSS/JS frontend.

![Calorie Predictor](https://img.shields.io/badge/Status-Active-brightgreen)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Flask](https://img.shields.io/badge/Flask-2.3.3-lightgrey)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.13.0-orange)

## ✨ Features

- **🤖 AI-Powered Predictions**: Uses a trained CNN model for accurate calorie estimation
- **📊 Nutritional Analysis**: Input weight, protein, carbs, fats, fiber, sugars, and sodium
- **🍽️ Food Database**: Pre-loaded with 100+ food items with average nutritional values
- **📱 Responsive Design**: Beautiful, mobile-friendly interface
- **🔄 Fallback System**: Works even without the ML model using nutritional formulas
- **🖼️ Image Processing**: Upload food images for automatic recognition (demo)
- **⚡ Real-time Predictions**: Instant calorie calculations via AJAX

## 🚀 Quick Start

### Option 1: Minimal Version (Flask only)
```bash
python app_minimal.py
```

### Option 2: Full Version (with ML)
```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

### Option 3: Windows Batch File
```bash
run_app.bat
```

Then open your browser and go to `http://localhost:5000`

## 📋 Requirements

### Core Dependencies
- Flask 2.3.3
- Python 3.8+

### Optional (for full ML functionality)
- TensorFlow 2.13.0
- NumPy 1.24.3
- Pandas 2.0.3
- Scikit-learn 1.3.0
- Pillow (for image processing)

## 🏗️ Project Structure

```
calorie-prediction-app/
├── app.py                 # Main Flask application
├── app_minimal.py         # Minimal version (Flask only)
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── run_app.bat           # Windows batch file
├── fix_dependencies.bat  # Dependency fix script
├── templates/
│   └── index.html        # Frontend HTML template
├── model/
│   ├── main.keras        # Trained CNN model (generated)
│   └── cnn.pkl          # Scaler object (generated)
├── dataset/
│   └── nutrition.csv     # Nutritional dataset
└── Untitled.ipynb       # Jupyter notebook for model training
```

## 🔧 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/calorie-prediction-app.git
cd calorie-prediction-app
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Fix Compatibility Issues (if needed)
```bash
# Windows
fix_dependencies.bat

# Linux/Mac
pip uninstall -y numpy pandas scikit-learn
pip install numpy==1.24.3 pandas==2.0.3 scikit-learn==1.3.0
```

### 4. Train the Model (Optional)
Run the Jupyter notebook `Untitled.ipynb` to:
- Train the CNN model
- Generate `model/main.keras`
- Generate `model/cnn.pkl`

### 5. Run the Application
```bash
python app.py
```

## 🎯 Usage

1. **Select a Food Item**: Choose from the dropdown to auto-fill average values
2. **Manual Input**: Enter custom nutritional information
3. **Get Prediction**: Click "Predict Calories" for instant results
4. **Image Upload**: Upload food images for automatic recognition (demo feature)

## 🧠 How It Works

### Prediction Methods
1. **CNN Model**: Uses a trained Convolutional Neural Network for accurate predictions
2. **Simple Formula**: Fallback using the 4-4-9 rule (4 cal/g protein & carbs, 9 cal/g fats)

### Architecture
- **Backend**: Flask REST API with TensorFlow integration
- **Frontend**: Responsive HTML5/CSS3/JavaScript
- **Data Processing**: Pandas for dataset handling, NumPy for numerical operations
- **Model**: 1D CNN with preprocessing pipeline

## 📊 Dataset

The app uses a comprehensive nutrition dataset with:
- 100+ unique food items
- 8 nutritional features per food item
- Multiple serving sizes per food type

## 🔄 API Endpoints

- `GET /` - Main application interface
- `POST /predict` - Calorie prediction endpoint
- `GET /food-info/<food_name>` - Get average nutritional data
- `POST /predict-image` - Image-based food recognition

## 🛠️ Development

### Running in Development Mode
```bash
export FLASK_ENV=development  # Linux/Mac
set FLASK_ENV=development     # Windows
python app.py
```

### Adding New Foods
1. Update the `dataset/nutrition.csv` file
2. Restart the application
3. New foods will appear in the dropdown

## 🚨 Troubleshooting

### Common Issues

**NumPy/Pandas Compatibility Error**
```bash
pip uninstall numpy pandas
pip install numpy==1.24.3 pandas==2.0.3
```

**TensorFlow Not Found**
```bash
pip install tensorflow==2.13.0
```

**Model Files Missing**
- Run the Jupyter notebook to generate model files
- Or use the minimal version: `python app_minimal.py`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Dataset sourced from nutritional databases
- UI inspired by modern web design principles
- Built with Flask and TensorFlow

## 📞 Support

If you encounter any issues or have questions:
1. Check the troubleshooting section
2. Open an issue on GitHub
3. Run the minimal version as a fallback

---

**Made with ❤️ and Python**