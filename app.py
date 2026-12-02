import streamlit as st
import pandas as pd
import joblib


# Load model
model = joblib.load("model.pkl")


# Page configuration
st.set_page_config(
    page_title="Ford Car Price Prediction",
    page_icon="🚗",
    layout="wide"
)


# Title
st.title("🚗 Ford Car Price Prediction")
st.write("Enter the car details below to predict its estimated price.")


# Create two columns
col1, col2 = st.columns(2)


with col1:

    model_name = st.selectbox(
        "Car Model",
        [
            "Fiesta",
            "Focus",
            "Kuga",
            "EcoSport",
            "Mondeo",
            "Ka+",
            "C-MAX",
            "B-MAX",
            "Galaxy",
            "S-MAX"
        ]
    )

    year = st.number_input(
        "Year",
        min_value=1990,
        max_value=2025,
        value=2019
    )

    transmission = st.selectbox(
        "Transmission",
        ["Manual", "Automatic", "Semi-Auto"]
    )

    mileage = st.number_input(
        "Mileage",
        min_value=0,
        max_value=300000,
        value=10000
    )


with col2:

    fuel_type = st.selectbox(
        "Fuel Type",
        ["Petrol", "Diesel", "Hybrid", "Electric", "Other"]
    )

    tax = st.number_input(
        "Tax",
        min_value=0,
        max_value=1000,
        value=145
    )

    mpg = st.number_input(
        "MPG",
        min_value=0.0,
        max_value=200.0,
        value=48.7
    )

    engine_size = st.number_input(
        "Engine Size",
        min_value=0.5,
        max_value=10.0,
        value=1.0,
        step=0.1
    )


# Prediction button
if st.button("🔮 Predict Car Price", use_container_width=True):

    new_car = pd.DataFrame({
        "model": [model_name],
        "year": [year],
        "transmission": [transmission],
        "mileage": [mileage],
        "fuelType": [fuel_type],
        "tax": [tax],
        "mpg": [mpg],
        "engineSize": [engine_size]
    })

    prediction = model.predict(new_car)

    price = prediction[0]

    st.success(
        f"### Estimated Car Price: £{price:,.2f}"
    )