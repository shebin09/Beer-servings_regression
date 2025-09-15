import streamlit as st
import pickle
import pandas as pd
st.title('Beer Servings Regression')

import joblib
model_pipeline = joblib.load("beer_model_pipeline.pkl")


spirit_servings = st.number_input("Spirit Servings", min_value=0, max_value=500, value=50)
wine_servings = st.number_input("Wine Servings", min_value=0, max_value=500, value=50)
alcohol_litres = st.number_input("Total Litres of Pure Alcohol", min_value=0.0, max_value=20.0, value=5.0)

# For simplicity, let user type or pick country/continent
country = st.text_input("Country", "Unknown")
continent = st.selectbox("Continent", ["Africa", "Asia", "Europe", "North America",  "Oceania", "South America", "Unknown"])

input_data = pd.DataFrame([{
    "spirit_servings": spirit_servings,
    "wine_servings": wine_servings,
    "total_litres_of_pure_alcohol": alcohol_litres,
    "country": country,
    "continent": continent
}])

# Prediction
if st.button("Predict Beer Servings"):
    prediction = model_pipeline.predict(input_data)[0]
    st.success(f"🍻 Predicted Beer Servings: **{prediction:.2f}**")