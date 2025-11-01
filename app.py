import requests
import pandas as pd
import streamlit as st
from datetime import datetime
from dotenv import load_dotenv
import os
import plotly.express as px

load_dotenv()
API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

cities = ["Mumbai", "Delhi", "Bengaluru", "Chennai", "Kolkata"]

st.set_page_config(page_title="Real-Time Weather Dashboard", layout="wide")
st.title("🌦️ Real-Time Weather Dashboard")

refresh_rate = st.sidebar.number_input("⏱ Refresh every (seconds)", 30, 600, 60)

def get_weather(city):
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(BASE_URL, params=params)
    if response.status_code != 200:
        return None
    data = response.json()
    return {
        "City": city,
        "Temperature (°C)": data["main"]["temp"],
        "Humidity (%)": data["main"]["humidity"],
        "Condition": data["weather"][0]["description"].title(),
    }

weather_data = []
for city in cities:
    weather_info = get_weather(city)
    if weather_info:
        weather_data.append(weather_info)

df = pd.DataFrame(weather_data)

st.write(f"🕒 **Last Updated:** {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
st.dataframe(df, use_container_width=True)

if not df.empty:
    fig = px.bar(df, x="City", y="Temperature (°C)", title="City-wise Temperature", text="Temperature (°C)")
    st.plotly_chart(fig, use_container_width=True)
