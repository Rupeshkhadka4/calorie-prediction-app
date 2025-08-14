from flask import Flask, request, jsonify, render_template
import pickle
import os
import csv

# Try to import numpy and pandas with error handling
try:
    import numpy as np
    numpy_available = True
except ImportError:
    print("NumPy not available. Some features will be limited.")
    numpy_available = False

try:
    import pandas as pd
    pandas_available = True
except ImportError:
    print("Pandas not available. Using CSV reader instead.")
    pandas_available = False
except Exception as e:
    print(f"Pandas import error: {e}")
    print("This is likely a numpy/pandas compatibility issue.")
    print("Try: pip uninstall numpy pandas && pip install numpy pandas")
    pandas_available = False
import base64
from PIL import Image
import io

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Initialize model and scaler variables
model = None
scaler = None

# Try to load TensorFlow and the model
try:
    from tensorflow.keras.models import load_model
    if os.path.exists("./model/main.keras"):
        model = load_model("./model/main.keras")
        print("Model loaded successfully!")
    else:
        print("Model file not found at ./model/main.keras")
except ImportError:
    print("TensorFlow not installed. Please install with: pip install tensorflow")
except Exception as e:
    print(f"Error loading model: {e}")

# Try to load the scaler
try:
    if os.path.exists("./model/cnn.pkl"):
        with open("./model/cnn.pkl", "rb") as f:
            scaler = pickle.load(f)
        print("Scaler loaded successfully!")
    else:
        print("Scaler file not found at ./model/cnn.pkl")
except Exception as e:
    print(f"Error loading scaler: {e}")

# Load the dataset to get unique food labels
df = None
food_labels = []
dataset_data = []

def load_dataset_csv():
    """Load dataset using basic CSV reader"""
    data = []
    labels = set()
    
    try:
        with open('./dataset/nutrition.csv', 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append(row)
                labels.add(row['label'])
        return data, sorted(list(labels))
    except Exception as e:
        print(f"Error loading CSV: {e}")
        return [], []

try:
    if os.path.exists('./dataset/nutrition.csv'):
        if pandas_available:
            df = pd.read_csv('./dataset/nutrition.csv')
            food_labels = sorted(df['label'].unique().tolist())
            print(f"Loaded {len(food_labels)} unique food labels using pandas")
        else:
            dataset_data, food_labels = load_dataset_csv()
            print(f"Loaded {len(food_labels)} unique food labels using CSV reader")
    else:
        print("Dataset not found at ./dataset/nutrition.csv")
        # Create some sample food labels for demo
        food_labels = ['apple_pie', 'baby_back_ribs', 'chicken_breast', 'salmon', 'broccoli']
except Exception as e:
    print(f"Error loading dataset: {e}")
    food_labels = ['apple_pie', 'baby_back_ribs', 'chicken_breast', 'salmon', 'broccoli']

@app.route('/')
def index():
    return render_template('index.html', food_labels=food_labels)

def simple_calorie_estimate(weight, protein, carbs, fats, fiber, sugars, sodium):
    """Simple calorie estimation formula as fallback"""
    # Basic calorie calculation: 4 cal/g protein, 4 cal/g carbs, 9 cal/g fats
    estimated_calories = (protein * 4) + (carbs * 4) + (fats * 9)
    return estimated_calories

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get data from request
        data = request.json
        
        # Extract features (excluding label and calories)
        features = [
            float(data.get('weight', 0)),
            float(data.get('protein', 0)),
            float(data.get('carbohydrates', 0)),
            float(data.get('fats', 0)),
            float(data.get('fiber', 0)),
            float(data.get('sugars', 0)),
            float(data.get('sodium', 0))
        ]
        
        # Try to use the trained model if available
        if model is not None and scaler is not None and numpy_available:
            try:
                # Convert to numpy array and reshape for the model
                features_array = np.array(features).reshape(1, -1)
                
                # Scale the features
                features_scaled = scaler.transform(features_array)
                
                # Reshape for CNN (samples, timesteps, features)
                features_cnn = features_scaled.reshape((features_scaled.shape[0], features_scaled.shape[1], 1))
                
                # Make prediction
                prediction = model.predict(features_cnn)
                predicted_calories = float(prediction[0][0])
                prediction_method = "CNN Model"
                
            except Exception as e:
                print(f"Model prediction failed: {e}")
                # Fallback to simple estimation
                predicted_calories = simple_calorie_estimate(
                    features[0], features[1], features[2], features[3], 
                    features[4], features[5], features[6]
                )
                prediction_method = "Simple Formula (Model Error)"
        else:
            # Use simple estimation if model not available
            predicted_calories = simple_calorie_estimate(
                features[0], features[1], features[2], features[3], 
                features[4], features[5], features[6]
            )
            prediction_method = "Simple Formula (Model Not Available)"
        
        return jsonify({
            'predicted_calories': round(predicted_calories, 2),
            'prediction_method': prediction_method,
            'input_features': {
                'weight': features[0],
                'protein': features[1],
                'carbohydrates': features[2],
                'fats': features[3],
                'fiber': features[4],
                'sugars': features[5],
                'sodium': features[6]
            }
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

def calculate_averages_csv(food_name):
    """Calculate averages from CSV data without pandas"""
    food_items = [item for item in dataset_data if item['label'] == food_name]
    
    if not food_items:
        return None
    
    # Calculate averages
    totals = {}
    numeric_fields = ['weight', 'calories', 'protein', 'carbohydrates', 'fats', 'fiber', 'sugars', 'sodium']
    
    for field in numeric_fields:
        totals[field] = sum(float(item[field]) for item in food_items)
    
    count = len(food_items)
    averages = {field: round(totals[field] / count, 2) for field in numeric_fields}
    
    return averages

@app.route('/food-info/<food_name>')
def get_food_info(food_name):
    try:
        # Sample data fallback
        sample_data = {
            'apple_pie': {'weight': 100, 'protein': 3, 'carbohydrates': 45, 'fats': 12, 'fiber': 2, 'sugars': 20, 'sodium': 150},
            'baby_back_ribs': {'weight': 200, 'protein': 50, 'carbohydrates': 20, 'fats': 44, 'fiber': 2, 'sugars': 16, 'sodium': 960},
            'chicken_breast': {'weight': 150, 'protein': 31, 'carbohydrates': 0, 'fats': 3.6, 'fiber': 0, 'sugars': 0, 'sodium': 74},
            'salmon': {'weight': 150, 'protein': 25, 'carbohydrates': 0, 'fats': 11, 'fiber': 0, 'sugars': 0, 'sodium': 59},
            'broccoli': {'weight': 100, 'protein': 3, 'carbohydrates': 7, 'fats': 0.4, 'fiber': 2.6, 'sugars': 1.5, 'sodium': 33}
        }
        
        # Try to get data from pandas dataframe first
        if df is not None and pandas_available:
            food_data = df[df['label'] == food_name]
            if not food_data.empty:
                avg_data = food_data.mean(numeric_only=True)
                return jsonify({
                    'label': food_name,
                    'avg_weight': round(avg_data['weight'], 2),
                    'avg_calories': round(avg_data['calories'], 2),
                    'avg_protein': round(avg_data['protein'], 2),
                    'avg_carbohydrates': round(avg_data['carbohydrates'], 2),
                    'avg_fats': round(avg_data['fats'], 2),
                    'avg_fiber': round(avg_data['fiber'], 2),
                    'avg_sugars': round(avg_data['sugars'], 2),
                    'avg_sodium': round(avg_data['sodium'], 2)
                })
        
        # Try to get data from CSV data
        elif dataset_data:
            avg_data = calculate_averages_csv(food_name)
            if avg_data:
                return jsonify({
                    'label': food_name,
                    'avg_weight': avg_data['weight'],
                    'avg_calories': avg_data['calories'],
                    'avg_protein': avg_data['protein'],
                    'avg_carbohydrates': avg_data['carbohydrates'],
                    'avg_fats': avg_data['fats'],
                    'avg_fiber': avg_data['fiber'],
                    'avg_sugars': avg_data['sugars'],
                    'avg_sodium': avg_data['sodium']
                })
        
        # Fallback to sample data
        if food_name in sample_data:
            data = sample_data[food_name]
            return jsonify({
                'label': food_name,
                'avg_weight': data['weight'],
                'avg_calories': simple_calorie_estimate(data['weight'], data['protein'], data['carbohydrates'], data['fats'], data['fiber'], data['sugars'], data['sodium']),
                'avg_protein': data['protein'],
                'avg_carbohydrates': data['carbohydrates'],
                'avg_fats': data['fats'],
                'avg_fiber': data['fiber'],
                'avg_sugars': data['sugars'],
                'avg_sodium': data['sodium']
            })
        
        return jsonify({'error': 'Food not found'}), 404
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/predict-image', methods=['POST'])
def predict_image():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No image selected'}), 400
        
        # Read and process the image
        image_data = file.read()
        image = Image.open(io.BytesIO(image_data))
        
        # Convert to RGB if necessary
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # For demo purposes, we'll use a simple food recognition based on filename or random selection
        # In a real application, you'd use a trained image classification model
        filename = file.filename.lower()
        
        # Simple keyword-based food detection (demo only)
        food_keywords = {
            'apple': 'apple_pie',
            'pie': 'apple_pie',
            'ribs': 'baby_back_ribs',
            'chicken': 'chicken_breast',
            'salmon': 'salmon',
            'fish': 'salmon',
            'broccoli': 'broccoli',
            'vegetable': 'broccoli'
        }
        
        detected_food = None
        for keyword, food_name in food_keywords.items():
            if keyword in filename:
                detected_food = food_name
                break
        
        # If no keyword match, randomly select a food for demo
        if not detected_food:
            import random
            detected_food = random.choice(food_labels) if food_labels else 'chicken_breast'
        
        # Get nutritional info for the detected food
        food_info_response = get_food_info(detected_food)
        if hasattr(food_info_response, 'get_json'):
            food_info = food_info_response.get_json()
        else:
            food_info = food_info_response[0].get_json()
        
        # Convert image to base64 for display
        buffered = io.BytesIO()
        image.thumbnail((300, 300))  # Resize for display
        image.save(buffered, format="JPEG")
        img_base64 = base64.b64encode(buffered.getvalue()).decode()
        
        return jsonify({
            'detected_food': detected_food.replace('_', ' ').title(),
            'food_info': food_info,
            'image_preview': f"data:image/jpeg;base64,{img_base64}",
            'confidence': 0.85  # Mock confidence score
        })
        
    except Exception as e:
        return jsonify({'error': f'Image processing failed: {str(e)}'}), 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)