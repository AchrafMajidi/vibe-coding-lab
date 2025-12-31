import streamlit as st
import requests
from typing import Dict, Any, List

API_URL = "http://localhost:8000"  # Adjust if backend runs elsewhere

# --- Utility functions ---
def fetch_latest_sensor() -> Dict[str, Any]:
    """Fetch the latest sensor reading from the backend."""
    try:
        resp = requests.get(f"{API_URL}/sensors?limit=1", timeout=5)
        resp.raise_for_status()
        data = resp.json()
        return data[0] if data else {}
    except Exception as e:
        st.error(f"Error fetching sensor data: {e}")
        return {}

def fetch_recommendations() -> Dict[str, Any]:
    """Fetch the latest recommendations from the backend."""
    try:
        resp = requests.get(f"{API_URL}/recommendation", timeout=5)
        if resp.status_code == 200:
            data = resp.json()
            # Defensive: ensure recommendations is a list
            recs = data.get("recommendations", [])
            if not isinstance(recs, list):
                recs = []
            return {"latest": data.get("latest", {}), "recommendations": recs}
        else:
            # If 404 or other error, show message and return empty recs
            st.warning(f"No recommendations available: {resp.text}")
            return {"latest": {}, "recommendations": []}
    except Exception as e:
        st.error(f"Error fetching recommendations: {e}")
        return {"latest": {}, "recommendations": []}

# --- UI rendering functions ---
def show_sensor_readings(sensor: Dict[str, Any]):
    """Display current sensor readings with clear labels."""
    st.subheader("Current Sensor Readings")
    if not sensor:
        st.info("No sensor data available.")
        return
    cols = st.columns(3)
    with cols[0]:
        st.metric("Temperature (°C)", sensor.get("temperature", "N/A"))
    with cols[1]:
        st.metric("Humidity (%)", sensor.get("humidity", "N/A"))
    with cols[2]:
        st.metric("Soil Moisture (%)", sensor.get("soil_moisture", "N/A"))
    # Optionally show nutrients if present
    if any(sensor.get(x) is not None for x in ("nitrogen", "phosphorus", "potassium")):
        st.markdown("**Nutrients (ppm):**")
        ncols = st.columns(3)
        with ncols[0]:
            st.metric("Nitrogen", sensor.get("nitrogen", "N/A"))
        with ncols[1]:
            st.metric("Phosphorus", sensor.get("phosphorus", "N/A"))
        with ncols[2]:
            st.metric("Potassium", sensor.get("potassium", "N/A"))

def show_recommendations(recs: List[Dict[str, Any]]):
    """Display recommendations with color cues for priority."""
    st.subheader("Recommendations")
    if not recs:
        st.info("No recommendations available.")
        return
    for rec in recs:
        color = {
            "high": "red",
            "medium": "orange",
            "low": "green"
        }.get(rec.get("priority", "low"), "blue")
        st.markdown(
            f"<div style='border-left: 6px solid {color}; padding: 0.5em 1em; "
            f"margin-bottom: 0.5em; background: #f9f9f9;'>"
            f"<b>{rec['action']}</b><br><span style='color: #555;'>{rec['reason']}</span>"
            f"</div>",
            unsafe_allow_html=True
        )

def show_alerts(sensor: Dict[str, Any], recs: List[Dict[str, Any]]):
    """Show alerts for critical conditions (high priority recommendations)."""
    criticals = [r for r in recs if r.get("priority") == "high"]
    if criticals:
        for alert in criticals:
            st.error(f"ALERT: {alert['action']} — {alert['reason']}")

# --- Main dashboard layout ---
st.set_page_config(page_title="Smart Ag Dashboard", layout="centered")
st.title("🌱 Smart Agriculture Dashboard")


# --- Auto-refresh workaround: manual button and timer-based rerun ---

# Manual refresh button only (for Streamlit compatibility)
st.button('Refresh now')
st.caption("Click 'Refresh now' to update live data.")

# Fetch data
rec_data = fetch_recommendations()
sensor = rec_data.get("latest", {})
recs = rec_data.get("recommendations", [])

# Show alerts, sensor readings, and recommendations
show_alerts(sensor, recs)
show_sensor_readings(sensor)
show_recommendations(recs)
