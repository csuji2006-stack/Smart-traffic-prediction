# 🚦 Smart Traffic Prediction ML Dashboard

*PROJECT 4: Smart Traffic Prediction (Dashboard Only)* - Complete ML pipeline with real-time MQTT integration

## 🎯 Features
- Traffic flow analysis (vehicles/hour, occupancy, speed)
- Logistic Regression ML Engine
- Real-time dashboard (Streamlit)
- MQTT broker integration
- Flask/FastAPI prediction APIs
- Day-based congestion prediction

## 🚀 Quick Start

### Local Development
```bash
# Clone the repository
git clone https://github.com/yourusername/smart-traffic-prediction.git
cd smart-traffic-prediction

# Install dependencies
pip install -r requirements.txt

# Train the model
python train_model.py

# Run the Flask API
python flask_app.py

# Run the Streamlit dashboard (in another terminal)
streamlit run app.py

# For full stack with MQTT
docker-compose up --build
```

### 🐳 Docker Deployment
```bash
# Build and run with Docker Compose
docker-compose up --build

# Access:
# - Dashboard: http://localhost:8501
# - API: http://localhost:5000
# - MQTT: localhost:1883
```

## 🌐 GitHub + Cloud Deployment

### 1. Create GitHub Repository
```bash
# Initialize git (if not already done)
git init
git add .
git commit -m "Initial commit: Smart Traffic Prediction Dashboard"
git branch -M main

# Create repository on GitHub, then:
git remote add origin https://github.com/yourusername/smart-traffic-prediction.git
git push -u origin main
```

### 2. Set Up GitHub Secrets
Go to your GitHub repository → Settings → Secrets and variables → Actions

Add these secrets:
- `DOCKER_USERNAME`: Your Docker Hub username
- `DOCKER_PASSWORD`: Your Docker Hub password/token
- `RAILWAY_TOKEN`: Your Railway CLI token (for Railway deployment)

### 3. Deploy to Railway (Recommended)

#### Option A: Using Railway CLI
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login
railway login

# Link to project
railway link

# Deploy
railway up
```

#### Option B: Connect GitHub to Railway
1. Go to [Railway.app](https://railway.app)
2. Create new project → Deploy from GitHub
3. Connect your repository
4. Railway will auto-detect docker-compose.yml and deploy

### 4. Deploy to Heroku

Create `heroku.yml`:
```yaml
build:
  docker:
    web: Dockerfile
```

```bash
# Install Heroku CLI
# Create Heroku app
heroku create your-app-name

# Deploy
git push heroku main
```

### 5. Deploy to AWS/GCP/Azure

#### AWS Fargate/ECS:
```bash
# Using AWS CLI
aws ecs create-cluster --cluster-name traffic-cluster
aws ecs create-service --cluster traffic-cluster --service-name traffic-service --task-definition traffic-task
```

#### Google Cloud Run:
```bash
# Build and deploy
gcloud run deploy traffic-api --source . --platform managed --region us-central1
```

## 🔧 Configuration

### Environment Variables
Create `.env` file:
```
MQTT_BROKER=localhost
MQTT_PORT=1883
API_PORT=5000
DASHBOARD_PORT=8501
```

### Model Training
```bash
# Retrain model with new data
python train_model.py

# Model files saved to ./models/
# - traffic_model.pkl
# - label_encoder.pkl
```

## 📊 API Endpoints

### Flask API (`/predict`)
```bash
POST /predict
Content-Type: application/json

{
  "vehicles_per_hour": 1200,
  "occupancy_pct": 45,
  "speed_kmh": 55,
  "day_of_week": "Mon",
  "hour": 18
}
```

Response:
```json
{
  "congestion": 0,
  "probability": 0.15,
  "alert": "✅ NORMAL",
  "recommendation": "Normal flow"
}
```

## 🧪 Testing

```bash
# Run tests
python -m pytest

# Test API health
curl http://localhost:5000/health

# Test prediction
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"vehicles_per_hour": 2000, "occupancy_pct": 80, "speed_kmh": 30, "day_of_week": "Fri", "hour": 18}'
```

## 📈 Monitoring

- **Dashboard**: Real-time metrics and predictions
- **Logs**: Check Railway/Heroku/AWS logs
- **Health Check**: `GET /health` endpoint

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.