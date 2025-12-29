import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder
import joblib

# Generate realistic traffic data
np.random.seed(42)
n_samples = 5000
data = pd.DataFrame({
    'vehicles_per_hour': np.random.randint(400, 2500, n_samples),
    'occupancy_pct': np.clip(np.random.normal(45, 20, n_samples), 5, 95),
    'speed_kmh': np.clip(np.random.normal(55, 15, n_samples), 15, 90),
    'day_of_week': np.random.choice(['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], n_samples),
    'hour': np.random.randint(6, 22, n_samples)
})

# Create congestion label (business logic)
data['congestion'] = (
    (data['vehicles_per_hour'] > 1800) & 
    (data['occupancy_pct'] > 60) & 
    (data['speed_kmh'] < 40)
).astype(int)

data.to_csv('data/traffic_data.csv', index=False)

# Train model
le = LabelEncoder()
data['day_encoded'] = le.fit_transform(data['day_of_week'])
X = data[['vehicles_per_hour', 'occupancy_pct', 'speed_kmh', 'day_encoded', 'hour']]
y = data['congestion']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LogisticRegression(random_state=42)
model.fit(X_train, y_train)

# Save artifacts
joblib.dump(model, 'models/traffic_model.pkl')
joblib.dump(le, 'models/label_encoder.pkl')

print(f"✅ Model trained! Accuracy: {model.score(X_test, y_test):.2%}")
print("📁 Files saved: traffic_model.pkl, label_encoder.pkl, traffic_data.csv")