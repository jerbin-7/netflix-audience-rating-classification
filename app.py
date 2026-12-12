
import streamlit as st
import pandas as pd
import joblib

# Load the trained model
model = joblib.load("audience_rating_model.pkl")

# Page configuration
st.set_page_config(
    page_title="Netflix Audience Rating Predictor",
    page_icon="🎬",
    layout="centered"
)

# Application title
st.title("🎬 Netflix Audience Rating Predictor")
st.write(
    "Predict the audience rating category of Netflix content "
    "using its details."
)

st.divider()

# User inputs
content_type = st.selectbox(
    "Content Type",
    ["Movie", "TV Show"]
)

director = st.text_input(
    "Director",
    placeholder="Enter director name"
)

country = st.text_input(
    "Country",
    placeholder="Enter country"
)

listed_in = st.text_input(
    "Genre / Category",
    placeholder="Example: Action, Drama, Comedy"
)

release_year = st.number_input(
    "Release Year",
    min_value=1920,
    max_value=2026,
    value=2020,
    step=1
)

# Prediction button
if st.button("Predict Audience Rating"):
    combined_text = f"{director} {country} {listed_in}"

    input_data = pd.DataFrame({
        "combined_text": [combined_text],
        "type": [content_type],
        "release_year": [release_year]
    })

    prediction = model.predict(input_data)[0]

    st.success(f"Predicted Audience Rating: {prediction}")

st.divider()

st.caption(
    "Note: Predictions are estimates. The model achieved "
    "50.68% test accuracy, so results may not always be correct."
)
