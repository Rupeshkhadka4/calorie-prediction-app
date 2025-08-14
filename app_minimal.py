from flask import Flask, request, jsonify, render_template_string
import os
import csv

app = Flask(__name__)

# Sample food data (fallback when dataset is not available)
SAMPLE_FOODS = {
    'apple_pie': {'weight': 100, 'protein': 3, 'carbohydrates': 45, 'fats': 12, 'fiber': 2, 'sugars': 20, 'sodium': 150},
    'baby_back_ribs': {'weight': 200, 'protein': 50, 'carbohydrates': 20, 'fats': 44, 'fiber': 2, 'sugars': 16, 'sodium': 960},
    'chicken_breast': {'weight': 150, 'protein': 31, 'carbohydrates': 0, 'fats': 3.6, 'fiber': 0, 'sugars': 0, 'sodium': 74},
    'salmon': {'weight': 150, 'protein': 25, 'carbohydrates': 0, 'fats': 11, 'fiber': 0, 'sugars': 0, 'sodium': 59},
    'broccoli': {'weight': 100, 'protein': 3, 'carbohydrates': 7, 'fats': 0.4, 'fiber': 2.6, 'sugars': 1.5, 'sodium': 33},
    'banana': {'weight': 120, 'protein': 1.3, 'carbohydrates': 27, 'fats': 0.3, 'fiber': 3.1, 'sugars': 14, 'sodium': 1},
    'rice': {'weight': 150, 'protein': 4, 'carbohydrates': 45, 'fats': 0.4, 'fiber': 0.6, 'sugars': 0.1, 'sodium': 5}
}

# Load dataset if available
food_labels = []
dataset_data = []

def load_csv_data():
    """Load data from CSV file"""
    global dataset_data, food_labels
    try:
        if os.path.exists('./dataset/nutrition.csv'):
            with open('./dataset/nutrition.csv', 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                dataset_data = list(reader)
                food_labels = sorted(list(set(row['label'] for row in dataset_data)))
                print(f"Loaded {len(food_labels)} unique food labels from CSV")
        else:
            food_labels = list(SAMPLE_FOODS.keys())
            print("Using sample food data")
    except Exception as e:
        print(f"Error loading CSV: {e}")
        food_labels = list(SAMPLE_FOODS.keys())

# Load data on startup
load_csv_data()

def simple_calorie_estimate(weight, protein, carbs, fats, fiber, sugars, sodium):
    """Simple calorie estimation: 4 cal/g protein, 4 cal/g carbs, 9 cal/g fats"""
    return (protein * 4) + (carbs * 4) + (fats * 9)

def calculate_food_averages(food_name):
    """Calculate average nutritional values for a food from dataset"""
    if not dataset_data:
        return SAMPLE_FOODS.get(food_name)
    
    food_items = [item for item in dataset_data if item['label'] == food_name]
    if not food_items:
        return SAMPLE_FOODS.get(food_name)
    
    # Calculate averages
    numeric_fields = ['weight', 'calories', 'protein', 'carbohydrates', 'fats', 'fiber', 'sugars', 'sodium']
    averages = {}
    
    for field in numeric_fields:
        values = [float(item[field]) for item in food_items if item[field]]
        averages[field] = round(sum(values) / len(values), 2) if values else 0
    
    return averages

# HTML template
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Calorie Predictor - Minimal Version</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; background: #f5f5f5; }
        .container { background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #333; text-align: center; margin-bottom: 30px; }
        .form-group { margin-bottom: 15px; }
        label { display: block; margin-bottom: 5px; font-weight: bold; color: #555; }
        input, select { width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 5px; font-size: 16px; }
        button { background: #007bff; color: white; padding: 12px 24px; border: none; border-radius: 5px; cursor: pointer; font-size: 16px; margin: 5px; }
        button:hover { background: #0056b3; }
        .btn-secondary { background: #6c757d; }
        .btn-secondary:hover { background: #545b62; }
        .result { margin-top: 20px; padding: 20px; background: #e7f3ff; border-radius: 5px; text-align: center; display: none; }
        .calories { font-size: 2em; font-weight: bold; color: #007bff; margin: 10px 0; }
        .error { background: #ffebee; color: #c62828; padding: 15px; border-radius: 5px; margin-top: 20px; display: none; }
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🍎 Calorie Predictor (Minimal Version)</h1>
        
        <div class="form-group">
            <label for="foodSelect">Choose a food item (optional):</label>
            <select id="foodSelect">
                <option value="">-- Select a food item --</option>
                {% for food in food_labels %}
                <option value="{{ food }}">{{ food.replace('_', ' ').title() }}</option>
                {% endfor %}
            </select>
            <button type="button" class="btn-secondary" onclick="loadFoodData()">Load Average Values</button>
        </div>

        <form id="predictionForm">
            <div class="grid">
                <div class="form-group">
                    <label for="weight">Weight (g):</label>
                    <input type="number" id="weight" step="0.1" required>
                </div>
                <div class="form-group">
                    <label for="protein">Protein (g):</label>
                    <input type="number" id="protein" step="0.1" required>
                </div>
                <div class="form-group">
                    <label for="carbohydrates">Carbohydrates (g):</label>
                    <input type="number" id="carbohydrates" step="0.1" required>
                </div>
                <div class="form-group">
                    <label for="fats">Fats (g):</label>
                    <input type="number" id="fats" step="0.1" required>
                </div>
                <div class="form-group">
                    <label for="fiber">Fiber (g):</label>
                    <input type="number" id="fiber" step="0.1" required>
                </div>
                <div class="form-group">
                    <label for="sugars">Sugars (g):</label>
                    <input type="number" id="sugars" step="0.1" required>
                </div>
                <div class="form-group">
                    <label for="sodium">Sodium (mg):</label>
                    <input type="number" id="sodium" step="0.1" required>
                </div>
            </div>
            
            <button type="submit">🔮 Predict Calories</button>
            <button type="button" class="btn-secondary" onclick="clearForm()">🗑️ Clear Form</button>
        </form>

        <div class="error" id="error"></div>
        <div class="result" id="result">
            <h3>Predicted Calories</h3>
            <div class="calories" id="caloriesDisplay">0</div>
            <p>calories per serving</p>
            <p id="method" style="font-size: 0.9em; color: #666;"></p>
        </div>
    </div>

    <script>
        async function loadFoodData() {
            const foodSelect = document.getElementById('foodSelect');
            const selectedFood = foodSelect.value;
            
            if (!selectedFood) {
                alert('Please select a food item first');
                return;
            }

            try {
                const response = await fetch(`/food-info/${selectedFood}`);
                const data = await response.json();
                
                if (response.ok) {
                    document.getElementById('weight').value = data.avg_weight;
                    document.getElementById('protein').value = data.avg_protein;
                    document.getElementById('carbohydrates').value = data.avg_carbohydrates;
                    document.getElementById('fats').value = data.avg_fats;
                    document.getElementById('fiber').value = data.avg_fiber;
                    document.getElementById('sugars').value = data.avg_sugars;
                    document.getElementById('sodium').value = data.avg_sodium;
                } else {
                    showError(data.error);
                }
            } catch (error) {
                showError('Failed to load food data');
            }
        }

        function showError(message) {
            document.getElementById('error').textContent = message;
            document.getElementById('error').style.display = 'block';
            document.getElementById('result').style.display = 'none';
        }

        function showResult(calories, method) {
            document.getElementById('caloriesDisplay').textContent = calories;
            document.getElementById('method').textContent = method;
            document.getElementById('result').style.display = 'block';
            document.getElementById('error').style.display = 'none';
        }

        function clearForm() {
            document.getElementById('predictionForm').reset();
            document.getElementById('foodSelect').value = '';
            document.getElementById('result').style.display = 'none';
            document.getElementById('error').style.display = 'none';
        }

        document.getElementById('predictionForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const formData = {
                weight: parseFloat(document.getElementById('weight').value),
                protein: parseFloat(document.getElementById('protein').value),
                carbohydrates: parseFloat(document.getElementById('carbohydrates').value),
                fats: parseFloat(document.getElementById('fats').value),
                fiber: parseFloat(document.getElementById('fiber').value),
                sugars: parseFloat(document.getElementById('sugars').value),
                sodium: parseFloat(document.getElementById('sodium').value)
            };

            try {
                const response = await fetch('/predict', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(formData)
                });
                
                const result = await response.json();
                
                if (result.error) {
                    showError(result.error);
                } else {
                    showResult(result.predicted_calories, result.prediction_method);
                }
            } catch (error) {
                showError('Failed to get prediction. Please try again.');
            }
        });
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE, food_labels=food_labels)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        
        # Extract features
        weight = float(data.get('weight', 0))
        protein = float(data.get('protein', 0))
        carbohydrates = float(data.get('carbohydrates', 0))
        fats = float(data.get('fats', 0))
        fiber = float(data.get('fiber', 0))
        sugars = float(data.get('sugars', 0))
        sodium = float(data.get('sodium', 0))
        
        # Simple calorie calculation
        predicted_calories = simple_calorie_estimate(weight, protein, carbohydrates, fats, fiber, sugars, sodium)
        
        return jsonify({
            'predicted_calories': round(predicted_calories, 2),
            'prediction_method': 'Simple Formula (4-4-9 rule)',
            'input_features': {
                'weight': weight,
                'protein': protein,
                'carbohydrates': carbohydrates,
                'fats': fats,
                'fiber': fiber,
                'sugars': sugars,
                'sodium': sodium
            }
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/food-info/<food_name>')
def get_food_info(food_name):
    try:
        food_data = calculate_food_averages(food_name)
        
        if not food_data:
            return jsonify({'error': 'Food not found'}), 404
        
        # Calculate calories if not present
        if 'calories' not in food_data:
            food_data['calories'] = simple_calorie_estimate(
                food_data.get('weight', 0),
                food_data.get('protein', 0),
                food_data.get('carbohydrates', 0),
                food_data.get('fats', 0),
                food_data.get('fiber', 0),
                food_data.get('sugars', 0),
                food_data.get('sodium', 0)
            )
        
        return jsonify({
            'label': food_name,
            'avg_weight': food_data.get('weight', 0),
            'avg_calories': food_data.get('calories', 0),
            'avg_protein': food_data.get('protein', 0),
            'avg_carbohydrates': food_data.get('carbohydrates', 0),
            'avg_fats': food_data.get('fats', 0),
            'avg_fiber': food_data.get('fiber', 0),
            'avg_sugars': food_data.get('sugars', 0),
            'avg_sodium': food_data.get('sodium', 0)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    print("🚀 Starting Calorie Predictor (Minimal Version)")
    print("📊 Using simple calorie estimation formula")
    print("🌐 Open your browser and go to: http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=5000)