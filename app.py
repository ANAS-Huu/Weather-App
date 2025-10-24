import streamlit as st
import requests
import os
from dotenv import load_dotenv

# Load API key from environment
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

st.set_page_config(page_title="🌤 Weather App", page_icon="☀️")

st.title("🌦 Weather Forecast")
st.write("Enter a city 🌆 name to check the current weather conditions.")

city = st.text_input("🏙 Enter city name:")

if st.button("Check Weather"):
    if not city:
        st.warning("⚠️ Please enter a city name.")
    else:
        try:
            params = {'q': city, 'appid': API_KEY, 'units': 'metric'}
            response = requests.get(BASE_URL, params=params)
            data = response.json()

            if data.get('cod') == 200:
                st.success(f"✅ Weather in {data['name']}")
                st.metric("🌡 Temperature (°C)", f"{data['main']['temp']} °C")
                st.metric("💧 Humidity", f"{data['main']['humidity']}%")
                st.metric("💨 Wind Speed", f"{data['wind']['speed']} m/s")
                st.write(f"☁ Condition: {data['weather'][0]['description'].title()}")
            else:
                st.error(f"❌ {data.get('message', 'Unable to fetch weather data.')}")
        except Exception as e:
            st.error(f"🚨 Error: {e}")
