import streamlit as st
import requests

st.title("Mobile Price Predictor")

ram = st.slider("RAM (GB)", 1, 16, 4)
storage = st.slider("Storage (GB)", 16, 512, 64)
battery = st.slider("Battery (mAh)", 2000, 7000, 4000)

if st.button("Predict"):
    url = "http://127.0.0.1:5000/predict"

    data = {
        "ram": ram,
        "storage": storage,
        "battery": battery
    }

    response = requests.post(url, json=data)
    result = response.json()

    if result['prediction'] == 0:
        st.success("Low Budget 📉")
    elif result['prediction'] == 1:
        st.success("Mid Range 💰")
    elif result['prediction'] == 2:
        st.success("High Range 📱")
    else:
        st.success("Premium 🔥")
