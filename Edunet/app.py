import streamlit as st
import pickle
import numpy as np

# Load the model
with open("lrmodel_sustainable.pkl", "rb") as file:
    model = pickle.load(file)  # Title of your application
st.title("Sustainability Checker!!")

# User inputs for prediction
carbon_emission = st.number_input("Enter Carbon Emission (in tons):", min_value=0.0, format="%f")
energy_output = st.number_input("Enter Energy Output generated:", min_value=0.0, format="%f")
renewability_index = st.number_input("Enter Renewability Index value:", min_value=0.0, format="%f")
cost_efficiency = st.number_input("Enter Cost Efficiency value:", min_value=0.0, format="%f")

# Predict
if st.button("Predict"):

    # Prepare the inputs for prediction
    input_data = np.array([[carbon_emission, energy_output, renewability_index, cost_efficiency]])

    # Make prediction
    prediction = model.predict(input_data)

    # Display the prediction result
    if prediction[0] == 1:
        st.success("Congrats, it is sustainable!")
    else:
        st.info("It is not sustainable, Need to improve!")