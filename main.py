import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression
st.title("🏠 Simple House Price Prediction")
st.write("Enter the house details below to predict the price.")
data = pd.read_csv("Housing.csv")
data["guestroom"] = data["guestroom"].map({
    "yes": 1,
    "no": 0
})
X = data[["area", "bedrooms", "bathrooms", "guestroom"]]
y = data["price"]
model = LinearRegression()
model.fit(X, y)

area = st.number_input(
    "Enter House Area (sq ft)",
    min_value=500,
    max_value=100000,
    value=500
)
bedrooms = st.number_input(
    "Enter Number of Bedrooms",
    min_value=1,
    max_value=20,
    value=2,
    step=1
)
bathrooms = st.number_input(
    "Enter Number of Bathrooms",
    min_value=1,
    max_value=10,
    value=1,
    step=1
)
guestroom = st.selectbox(
    "Guest Room Available?",
    ["No", "Yes"]
)
guestroom_value = 1 if guestroom == "Yes" else 0
if st.button("Predict Price"):
    prediction = model.predict(
        [[area, bedrooms, bathrooms, guestroom_value]]
    )

    st.success(
        f"Estimated House Price: ₹ {prediction[0]:,.2f}"
    )