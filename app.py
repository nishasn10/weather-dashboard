import requests
import pandas as pd
import streamlit as st
import plotly.express as px

API_KEY = "a69a625a59562ed96315c80494627653"   # 👉 paste your key

# Page setup
st.set_page_config(page_title="Weather Dashboard", layout="wide")

st.title("🌦️ Advanced Weather Dashboard")
st.caption("Real-time weather dashboard using OpenWeather API")

# Sidebar
city = st.sidebar.text_input("Enter City", "Chennai,IN")
search = st.sidebar.button("Get Weather")

# When button clicked
if search:

    # 🔹 Current weather API
    url = "http://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    with st.spinner("Fetching weather data..."):
        data = requests.get(url, params=params).json()

    if data.get("main"):

        temp = data["main"]["temp"]
        feels = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        wind = data["wind"]["speed"]

        # 🔹 Metrics
        col1, col2, col3, col4, col5 = st.columns(5)

        col1.metric("🌡️ Temp", f"{temp}°C")
        col2.metric("🤔 Feels", f"{feels}°C")
        col3.metric("💧 Humidity", f"{humidity}%")
        col4.metric("Pressure", f"{pressure} hPa")
        col5.metric("🌬️ Wind", f"{wind} m/s")

        st.divider()

        # 🔹 DataFrame
        df = pd.DataFrame({
            "Parameter": ["Temp", "Feels", "Humidity", "Pressure", "Wind"],
            "Value": [temp, feels, humidity, pressure, wind]
        })

        # 🔹 Charts
        colA, colB = st.columns(2)

        with colA:
            fig = px.bar(df, x="Parameter", y="Value", color="Parameter")
            st.plotly_chart(fig, use_container_width=True)

        with colB:
            fig2 = px.pie(df, names="Parameter", values="Value")
            st.plotly_chart(fig2, use_container_width=True)

        # 🔹 Weather Summary
        st.subheader("🌤 Weather Summary")

        col1, col2 = st.columns(2)

        with col1:
            st.success(f"🌤 {data['weather'][0]['description'].title()}")

        with col2:
            st.info(f"📍 {city}")

        # =========================
        # 🌦️ 5-DAY FORECAST PART
        # =========================

        forecast_url = "http://api.openweathermap.org/data/2.5/forecast"

        forecast_data = requests.get(forecast_url, params=params).json()

        dates = []
        temps = []

        for item in forecast_data["list"]:
            dates.append(item["dt_txt"])
            temps.append(item["main"]["temp"])

        forecast_df = pd.DataFrame({
            "Date": dates,
            "Temperature": temps
        })

        st.divider()
        st.subheader("📅 5-Day Forecast")

        fig3 = px.line(forecast_df, x="Date", y="Temperature", title="Temperature Over Time")
        st.plotly_chart(fig3, use_container_width=True)

    else:
        st.error("❌ City not found")