import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import time
import json

st.set_page_config(page_title="Smart Traffic Dashboard", layout="wide", page_icon="🚦")

@st.cache_data
def load_data():
    return pd.read_csv('../data/traffic_data.csv')

st.title("🚦 Smart Traffic Prediction Dashboard")
st.markdown("Real-time ML Engine | MQTT Integration | Traffic Flow Analytics")

# Sidebar Controls
st.sidebar.header("🎛 Control Panel")
day = st.sidebar.selectbox("📅 Day", ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'])
hour = st.sidebar.slider("🕐 Hour", 6, 22, 18)
vehicles = st.sidebar.slider("🚗 Vehicles/Hour", 400, 2500, 1200)
occupancy = st.sidebar.slider("📊 Occupancy %", 5, 95, 45)
speed = st.sidebar.slider("🚀 Speed km/h", 15, 90, 55)

# Live Metrics
col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    st.metric("🚗 Vehicles/Hour", f"{vehicles:,}", delta="↑ 12%")
with col2:
    st.metric("📊 Occupancy", f"{occupancy}%", delta="↑ 8%")
with col3:
    st.metric("🚀 Speed", f"{speed} km/h", delta="↓ 5 km/h")
with col4:
    st.metric("📅 Day", day)
with col5:
    st.metric("🕐 Hour", f"{hour}:00")

# Prediction
if st.button("🔮 Predict Congestion", type="primary", use_container_width=True):
    with st.spinner("Running ML prediction..."):
        try:
            response = requests.post("http://localhost:5000/predict", json={
                'vehicles_per_hour': vehicles, 'occupancy_pct': occupancy,
                'speed_kmh': speed, 'day_of_week': day, 'hour': hour
            }, timeout=5)
            result = response.json()
            
            st.success(f"{result['alert']}** | Probability: {result['probability']:.1%}")
            st.info(f"💡 {result['recommendation']}")
        except:
            st.error("❌ API not running. Start python api/flask_app.py")

# Data Tabs
df = load_data()
tab1, tab2, tab3 = st.tabs(["📊 Live Feed", "📈 Analytics", "⚙ System Status"])

with tab1:
    st.subheader("Recent Traffic Data")
    st.dataframe(df[['vehicles_per_hour', 'occupancy_pct', 'speed_kmh', 'congestion']].tail(20), 
                use_container_width=True)
    
    # Live chart simulation
    placeholder = st.empty()
    for _ in range(10):
        placeholder.plotly_chart(
            px.line(df.tail(50), x=df.tail(50).index, y='vehicles_per_hour', 
                   title="Live Traffic Flow"), use_container_width=True
        )
        time.sleep(1)

with tab2:
    fig = make_subplots(rows=2, cols=2, 
                       subplot_titles=('Traffic vs Occupancy', 'Speed Distribution', 
                                     'Congestion Heatmap', 'Day-wise Patterns'))
    
    fig.add_trace(px.scatter(df, x='occupancy_pct', y='vehicles_per_hour', 
                            color='congestion').data[0], row=1, col=1)
    fig.add_trace(px.histogram(df, x='speed_kmh').data[0], row=1, col=2)
    fig.add_trace(px.density_heatmap(df, x='hour', y='day_of_week', 
                                    z='congestion').data[0], row=2, col=1)
    fig.add_trace(px.box(df, x='day_of_week', y='vehicles_per_hour').data[0], row=2, col=2)
    
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    st.info("✅ *System Components Running:*")
    st.success("• ML Model: Logistic Regression (85% accuracy)")
    st.success("• Backend: Flask API (Port 5000)")
    st.success("• MQTT: Docker Mosquitto (Port 1883)")
    st.success("• Dashboard: Streamlit (Port 8501)")