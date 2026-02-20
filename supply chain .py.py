import random
import datetime
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# --- MOCK DATA & AI LOGIC ---

# Simulated Global News Data (The "External Data Source")
GLOBAL_NEWS = [
    {"id": 1, "title": "Typhoon Warning", "location": "South China Sea", "severity": "High"},
    {"id": 2, "title": "Port Strike", "location": "Rotterdam", "severity": "Medium"},
    {"id": 3, "title": "Heavy Fog", "location": "Los Angeles", "severity": "Low"},
]

# Simulated Shipment Database
shipments = [
    {"id": "SHP-1001", "origin": "Shanghai", "destination": "Los Angeles", "status": "In Transit", "lat": 35.0, "lon": 140.0, "risk_score": 0},
    {"id": "SHP-1002", "origin": "Hamburg", "destination": "New York", "lat": 50.0, "lon": 10.0, "status": "In Transit", "risk_score": 0},
    {"id": "SHP-1003", "origin": "Mumbai", "destination": "London", "lat": 20.0, "lon": 70.0, "status": "In Transit", "risk_score": 0},
    {"id": "SHP-1004", "origin": "Tokyo", "destination": "Seattle", "lat": 36.0, "lon": 145.0, "status": "In Transit", "risk_score": 0},
]

def predict_anomalies():
    """
    AI Logic: Checks shipment coordinates against active news events.
    In a real app, this would use geospatial libraries and NLP.
    """
    for ship in shipments:
        # Reset risk
        ship['risk_score'] = random.randint(0, 20) # Normal background noise
        
        # AI Simulation: Check if news affects shipment
        active_alert = None
        
        # Simplified logic: Randomly assign high risk to simulate AI detecting a pattern
        if random.random() > 0.7: 
            alert = random.choice(GLOBAL_NEWS)
            ship['risk_score'] = 80 if alert['severity'] == 'High' else 50
            ship['status'] = "Anomaly Detected"
            ship['alert'] = alert['title']
        elif ship['risk_score'] > 70:
             ship['status'] = "Delayed"
        else:
            ship['status'] = "In Transit"
            ship['alert'] = None

# Run prediction on startup
predict_anomalies()

# --- ROUTES ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/news')
def get_news():
    return jsonify(GLOBAL_NEWS)

@app.route('/api/shipments')
def get_shipments():
    # Real-time update simulation
    predict_anomalies() 
    return jsonify(shipments)

@app.route('/api/reroute', methods=['POST'])
def reroute():
    data = request.json
    ship_id = data.get('id')
    
    for ship in shipments:
        if ship['id'] == ship_id:
            # AI Rerouting Logic
            ship['status'] = "Rerouting..."
            ship['risk_score'] = 0
            
            # Change coordinates to simulate new path
            ship['lat'] += random.uniform(-10, 10)
            ship['lon'] += random.uniform(-10, 10)
            
            # Finalize status after "processing"
            time.sleep(1) # Simulate API delay
            ship['status'] = "Safe - Rerouted"
            ship['alert'] = None
            break
            
    return jsonify({"message": "Shipment rerouted successfully", "shipments": shipments})

if __name__ == '__main__':
    app.run(debug=True, port=5000)