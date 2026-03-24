from flask import Flask, request, jsonify
import sqlite3
import datetime
import os

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, 'aiotdb.db')

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS sensors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            device_id TEXT,
            ssid TEXT,
            ip_address TEXT,
            temperature REAL,
            humidity REAL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# Initialize DB when the app starts
init_db()

@app.route('/sensor', methods=['POST'])
def receive_sensor_data():
    data = request.json
    if not data:
        return jsonify({'error': 'No JSON data provided'}), 400
    
    device_id = data.get('device_id', 'unknown')
    ssid = data.get('ssid', 'unknown')
    ip_address = data.get('ip_address', '0.0.0.0')
    temperature = data.get('temperature')
    humidity = data.get('humidity')

    if temperature is None or humidity is None:
        return jsonify({'error': 'Missing temperature or humidity data'}), 400

    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        INSERT INTO sensors (device_id, ssid, ip_address, temperature, humidity)
        VALUES (?, ?, ?, ?, ?)
    ''', (device_id, ssid, ip_address, temperature, humidity))
    conn.commit()
    conn.close()

    return jsonify({'status': 'success', 'message': 'Data inserted correctly'}), 201

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok'}), 200

@app.route('/sensors', methods=['GET'])
def get_sensors():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('SELECT id, device_id, ssid, ip_address, temperature, humidity, timestamp FROM sensors ORDER BY timestamp DESC LIMIT 100')
    rows = c.fetchall()
    conn.close()

    data = []
    for row in rows:
        data.append({
            'id': row[0],
            'device_id': row[1],
            'ssid': row[2],
            'ip_address': row[3],
            'temperature': row[4],
            'humidity': row[5],
            'timestamp': row[6]
        })

    return jsonify(data), 200

if __name__ == '__main__':
    # host='0.0.0.0' 是讓區網內其他設備（如 ESP32）連進來的關鍵
    app.run(host='0.0.0.0', debug=True, port=5000)
