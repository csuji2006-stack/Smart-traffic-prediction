from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import numpy as np

app = Flask(__name__)
CORS(app)

# Load model & encoder
model = joblib.load('models/traffic_model.pkl')
le = joblib.load('models/label_encoder.pkl')

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'OK', 'service': 'Traffic Prediction API'})

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        day_encoded = le.transform([data['day_of_week']])[0]
        X = pd.DataFrame([[
            data['vehicles_per_hour'], data['occupancy_pct'], 
            data['speed_kmh'], day_encoded, data['hour']
        ]], columns=['vehicles_per_hour', 'occupancy_pct', 'speed_kmh', 'day_encoded', 'hour'])
        
        pred = model.predict(X)[0]
        prob = model.predict_proba(X)[0][1]
        
        return jsonify({
            'congestion': int(pred),
            'probability': float(prob),
            'alert': '🚨 HIGH RISK' if pred else '✅ NORMAL',
            'recommendation': 'Divert traffic' if pred else 'Normal flow'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '_main_':
    app.run(debug=True, host='0.0.0.0', port=5000)