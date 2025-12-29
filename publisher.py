import paho.mqtt.client as mqtt
import json
import time
import random
import pandas as pd

client = mqtt.Client()
client.connect("localhost", 1883, 60)

df = pd.read_csv('../data/traffic_data.csv')
print("🚀 MQTT Publisher Started - Publishing every 3s")

while True:
    row = df.sample(1).iloc[0].to_dict()
    payload = json.dumps({
        'vehicles_per_hour': int(row['vehicles_per_hour']),
        'occupancy_pct': float(row['occupancy_pct']),
        'speed_kmh': float(row['speed_kmh']),
        'day_of_week': row['day_of_week'],
        'timestamp': time.time()
    })
    
    client.publish("traffic/live", payload)
    print(f"📤 Published: {payload[:100]}...")
    time.sleep(3)