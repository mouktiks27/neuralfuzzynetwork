import streamlit as st
import numpy as np
from tensorflow.keras.models import load_model
from sklearn.preprocessing import LabelEncoder
import pandas as pd

# Load model
model = load_model("model.h5")

# Disease labels
labels = ["Cold", "Flu", "Viral Fever", "Dengue"]

st.set_page_config(page_title="Medical AI Assistant")

st.title("🩺 Intelligent Medical Diagnosis App")
st.write("Enter symptoms to predict disease")

# Symptoms input
fever = st.selectbox("Fever", [0, 1])
cough = st.selectbox("Cough", [0, 1])
headache = st.selectbox("Headache", [0, 1])
fatigue = st.selectbox("Fatigue", [0, 1])
bodypain = st.selectbox("Body Pain", [0, 1])

if st.button("Predict Disease"):

    symptoms = np.array([
        [fever, cough, headache, fatigue, bodypain]
    ])

    prediction = model.predict(symptoms)

    disease_index = np.argmax(prediction)
    confidence = np.max(prediction) * 100

    st.success(f"Predicted Disease: {labels[disease_index]}")
    st.info(f"Confidence: {confidence:.2f}%")

    if labels[disease_index] == "Flu":
        st.warning("Drink fluids and take proper rest")

    elif labels[disease_index] == "Dengue":
        st.warning("Consult doctor immediately")