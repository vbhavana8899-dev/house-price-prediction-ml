
import streamlit as st
import pandas as pd
import joblib

# Load saved files
model = joblib.load('house_price_model.pkl')
preprocessor = joblib.load('preprocessor.pkl')
selected_features = joblib.load('selected_features.pkl')

# Page title
st.title("House Price Prediction")
st.write("Enter the house details to predict its selling price.")

# User inputs
OverallQual = st.number_input("Overall Quality", min_value=1, max_value=10, value=5)
GrLivArea = st.number_input("Living Area (sq ft)", min_value=100, value=1500)
GarageCars = st.number_input("Garage Capacity", min_value=0, max_value=5, value=2)
TotalBsmtSF = st.number_input("Basement Area (sq ft)", min_value=0, value=800)
YearBuilt = st.number_input("Year Built", min_value=1800, max_value=2026, value=2000)
FullBath = st.number_input("Full Bathrooms", min_value=0, max_value=5, value=2)
BedroomAbvGr = st.number_input("Bedrooms", min_value=0, max_value=10, value=3)
LotArea = st.number_input("Lot Area (sq ft)", min_value=100, value=8000)

# Prediction button
if st.button("Predict House Price"):

    input_data = pd.DataFrame([{
        'OverallQual': OverallQual,
        'GrLivArea': GrLivArea,
        'GarageCars': GarageCars,
        'TotalBsmtSF': TotalBsmtSF,
        'YearBuilt': YearBuilt,
        'FullBath': FullBath,
        'BedroomAbvGr': BedroomAbvGr,
        'LotArea': LotArea
    }])

    input_data = input_data[selected_features]

    processed_data = preprocessor.transform(input_data)

    prediction = model.predict(processed_data)

    st.success(f"Estimated House Price: ${prediction[0]:,.2f}")
