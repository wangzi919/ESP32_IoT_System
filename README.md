# ESP32 Real-time Humidity & Temperature Monitoring System

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Arduino](https://img.shields.io/badge/Arduino-00979D?style=for-the-badge&logo=Arduino&logoColor=white)

## 📌 Project Overview
This project is a **full-stack IoT solution** integrating hardware sensing, network transmission, data persistence, and web visualization. It dynamically captures temperature and humidity parameters using an ESP32 microcontroller, transmits the payload via HTTP POST to a Flask backend, stores the data inside a SQLite database, and provides real-time analytics through a responsive Streamlit dashboard. 

The architecture supports both real hardware telemetry and a synthetic ESP32 simulator out of the box.

## 🏗️ Architecture Data Flow

```mermaid
graph LR
    A[DHT11 Sensor] -->|Reads Temp/Humid| B(ESP32 DevKit)
    B -->|WiFi HTTP POST| C[Flask Backend API]
    C -->|Inserts Data| D[(SQLite3 Database)]
    D -->|Queries Data| E[Streamlit Dashboard]
```

## 🔌 Hardware Configuration

This implementation defaults to leveraging an **ESP32 DevKit** reading from a **DHT11 Temperature & Humidity Sensor**.

### Pinout Guide
| DHT11 Pin | Component | ESP32 Pin |
| :---: | :---: | :---: |
| **VCC** | Power Supply | `5V` (or `3.3V`) |
| **GND** | Ground | `GND` |
| **Data** | Digital Out | `GPIO 13` |

## 🚀 Setup Instructions

### 1. Python Environment Initialization
Clone this repository and verify your Python 3 installation. Secure your environment by installing the required packages:

```bash
pip install -r requirements.txt
```

### 2. Launch the Application Stack
The backend and frontend services must be executed concurrently in separate terminal sessions.

**Terminal 1: Start the REST API Backend**
```bash
python backend/flask_app.py
```
*Note: The Flask application runs on `0.0.0.0:5000` to allow inbound connections from the ESP32 on the local network.*

**Terminal 2: Start the Streamlit Dashboard**
```bash
streamlit run frontend/streamlit_app.py
```

### 3. Generate Sensor Data (Hardware or Simulation)
If you have an ESP32 prepared, flash the `hardware/esp32_dht11.ino` to the Arduino device to begin emitting data. If you are developing without hardware, run the software simulator:

**Terminal 3: Start the Simulator (Optional)**
```bash
python hardware/esp32_sim.py
```

## 📸 Dashboard Screenshots

### 🖥️ Real ESP32 Hardware Data
![Real ESP32 Hardware Data](screenshots/hardware_screenshot.png)

### 🤖 ESP32 Simulator Data
![ESP32 Simulator Data](screenshots/sim_screenshot.png)
