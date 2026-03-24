import streamlit as st
import sqlite3
import pandas as pd
import time
from datetime import datetime
import os

# Page configuration
st.set_page_config(page_title="AIoT Sensor Dashboard", page_icon="📡", layout="wide")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, '..', 'backend', 'aiotdb.db')

def load_data():
    try:
        conn = sqlite3.connect(DB_FILE)
        # We fetch the latest 100 rows
        df = pd.read_sql_query("SELECT * FROM sensors ORDER BY timestamp DESC LIMIT 100", conn)
        conn.close()
        
        if not df.empty:
            df['timestamp'] = pd.to_datetime(df['timestamp'])
        return df
    except sqlite3.OperationalError:
        # Table might not exist yet
        return pd.DataFrame()

# Streamlit UI
st.title("📡 AIoT Real-Time Dashboard")

# Refresh the application state
# st.empty() allows replacing elements dynamically, but using st.rerun() is easier for repeating auto-refresh.
st.markdown("This dashboard auto-refreshes every 5 seconds.")

df = load_data()

if df.empty:
    st.warning("⚠️ No Data Found. Waiting for sensor connection...")
else:
    # KPI Metrics
    total_readings = len(df)
    avg_temp = df['temperature'].mean()
    avg_humid = df['humidity'].mean()
    last_device = df.iloc[0]['device_id']
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Readings", f"{total_readings}")
    col2.metric("Avg Temp", f"{avg_temp:.2f} °C")
    col3.metric("Avg Humid", f"{avg_humid:.2f} %")
    col4.metric("Last Active Device", f"{last_device}")
    
    st.markdown("---")
    
    # Line charts
    st.subheader("Sensor Trends (Latest 100 Readings)")
    
    # Sort values for plotting chronological order
    df_chart = df.sort_values(by='timestamp')
    df_chart.set_index('timestamp', inplace=True)
    
    chart_col1, chart_col2 = st.columns(2)
    with chart_col1:
        st.line_chart(df_chart['temperature'], height=300)
    with chart_col2:
        st.line_chart(df_chart['humidity'], height=300)
        
    st.markdown("---")
    
    # Raw Data Table
    st.subheader("Raw Data (Last 20 Rows)")
    st.dataframe(df.head(20), use_container_width=True)

# Auto-refresh logic
time.sleep(5)
try:
    st.rerun()
except AttributeError:
    # Fallback to experimental_rerun for older streamlit versions
    st.experimental_rerun()
