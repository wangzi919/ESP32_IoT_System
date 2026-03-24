import time
import random
import requests
import json

FLASK_URL = 'http://127.0.0.1:5000/sensor'
DEVICE_ID = 'ESP32_SIM_01'
SSID = 'MyHomeNetwork'
IP_ADDRESS = '192.168.1.100'

print(f"Starting ESP32 Simulator for device {DEVICE_ID}...")

def simulate_data():
    while True:
        temperature = round(random.uniform(20.0, 35.0), 2)
        humidity = round(random.uniform(30.0, 80.0), 2)
        
        payload = {
            'device_id': DEVICE_ID,
            'ssid': SSID,
            'ip_address': IP_ADDRESS,
            'temperature': temperature,
            'humidity': humidity
        }
        
        try:
            response = requests.post(FLASK_URL, json=payload, timeout=5)
            if response.status_code == 201:
                print(f"Successfully sent data: Temp={temperature}C, Hum={humidity}%")
            else:
                print(f"Failed to send data. Status code: {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"Connection error: {e}")
        
        # Wait 5 seconds before next reading
        time.sleep(5)

if __name__ == '__main__':
    simulate_data()
