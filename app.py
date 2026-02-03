import streamlit as st
from src.predict import predict_price


st.set_page_config(page_title="House Price Predictor")

st.title("🏠 House Price Prediction System")


property_type = st.number_input("Property Type (Encoded)", 0, 20, 1)
society = st.number_input("Society (Encoded)", 0, 5000, 1)

bedroom = st.slider("Bedrooms", 1, 10, 2)
bathroom = st.slider("Bathrooms", 1, 10, 2)
balcony = st.slider("Balcony", 0, 5, 1)

additional = st.slider("Additional Room", 0, 3, 0)

floor = st.slider("Floor Number", 0, 50, 1)

facing = st.number_input("Facing (Encoded)", 0, 10, 1)

age = st.number_input("Age Possession (Encoded)", 0, 20, 1)

area = st.number_input("Area (sqft)", 200, 10000, 1000)

rating = st.slider("Rating", 0.0, 5.0, 3.0)

price_sqft = st.number_input("Price per Sqft", 1000, 50000, 5000)


if st.button("Predict Price"):

    features = [
        property_type,
        society,
        bedroom,
        bathroom,
        balcony,
        additional,
        floor,
        facing,
        age,
        area,
        rating,
        price_sqft
    ]

    price = predict_price(features)

    st.success(f"💰 Estimated Price: ₹{round(price,2)} Lakhs")
