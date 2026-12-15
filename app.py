import datetime as dt

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Bike Rental Demand Predictor", page_icon="🚲", layout="centered")


@st.cache_resource
def load_model():
    return joblib.load("bike_rental_model.joblib")


saved = load_model()


def season_of(d):
    md = (d.month, d.day)
    if md >= (12, 21) or md < (3, 21):
        return 1
    if md < (6, 21):
        return 2
    if md < (9, 21):
        return 3
    return 4


def predict_bikes(d, holiday, weathersit, temp_c, humidity_pct, wind_kmh):
    row = pd.DataFrame(0.0, index=[0], columns=saved["columns"])
    weekday = (d.weekday() + 1) % 7
    workingday = int(weekday not in (0, 6) and not holiday)
    t = (temp_c + 8) / 47
    row["yr"] = d.year - 2011
    row["holiday"] = int(holiday)
    row["workingday"] = workingday
    row["temp"] = t
    row["temp_sq"] = t ** 2
    row["hum"] = humidity_pct / 100
    row["windspeed"] = wind_kmh / 67
    for col, val in [("season", season_of(d)), ("mnth", d.month),
                     ("weekday", weekday), ("weathersit", weathersit)]:
        name = f"{col}_{val}"
        if name in row.columns:
            row[name] = 1.0
    return max(0, round(float(saved["model"].predict(row)[0])))


st.title("🚲 Bike Rental Demand Predictor")
st.write("Enter the day's details and the model predicts total bike rentals for that day.")

col1, col2 = st.columns(2)
with col1:
    d = st.date_input("Date", value=dt.date(2012, 9, 14),
                      min_value=dt.date(2011, 1, 1), max_value=dt.date(2012, 12, 31))
    holiday = st.checkbox("Public holiday")
    weather_label = st.selectbox("Weather", ["Clear / partly cloudy", "Mist / cloudy", "Light rain / snow"])
with col2:
    temp_c = st.slider("Temperature (°C)", -8, 39, 24)
    humidity = st.slider("Humidity (%)", 10, 100, 55)
    wind = st.slider("Wind speed (km/h)", 0, 50, 10)

weathersit = {"Clear / partly cloudy": 1, "Mist / cloudy": 2, "Light rain / snow": 3}[weather_label]

if st.button("Predict rentals", type="primary"):
    result = predict_bikes(d, holiday, weathersit, temp_c, humidity, wind)
    st.metric("Predicted rentals for the day", f"{result:,}")
    st.caption("The dataset average is about 4,500 rentals per day.")