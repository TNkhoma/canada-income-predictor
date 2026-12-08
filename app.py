import streamlit as st
import joblib
import numpy as np
model = joblib.load("canada_income_model.pkl")
st.write(
    "select a year to estimate canada's per capita income"
    )
year = st.number_input(
    "Enter year",
    min_value=2017,
    max_value=2030,
    value=2024,
    step=1
)

if st.button("Prediction Income"):
    prediction = model.predict(
        np.array([[year]])
    )
    st.success(
        f"predicted per capita for {year}: "
            f"${prediction[0]:,.2f}"
    )

    st.caption(
        "This model-generated estimate, not an observed income figure"
    )
