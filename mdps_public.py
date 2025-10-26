# -*- coding: utf-8 -*-
"""
Created on Fri Jul 11 10:15:25 2025

@author: gauri
"""

import pickle
import streamlit as st
from streamlit_option_menu import option_menu

# for seesion thing
from datetime import datetime

# loading the saved models
# loading the saved models

diabetes_model = pickle.load(open('diabetes_model.sav', 'rb'))

heart_disease_model = pickle.load(open('heart_disease_model.sav','rb'))

parkinsons_model = pickle.load(open('parkinsons_model.sav', 'rb'))

# --- SESSION STATE FOR USER DETAILS ---
if 'user_details' not in st.session_state:
    st.session_state['user_details'] = {}

# --- LANDING PAGE FORM ---
# CORRECTION: REMOVE THE STATIC TITLE THAT IS NOT CLICKABLE
# st.sidebar.title("🏥 Multiple Disease Prediction System") 

if not st.session_state['user_details']:
    st.title("👋 Welcome to Multiple Disease Prediction System")
    st.subheader("Please provide your details before proceeding")

    with st.form("user_details_form"):
        name = st.text_input("Patient Name")
        doctor = st.text_input("Doctor's Name or Prescription ID")
        description = st.text_area("Brief Description or Symptoms")
        time_now = st.text_input("Time", datetime.now().strftime("%Y-%m-%d"))
        submit_btn = st.form_submit_button("Save and Continue")

    if submit_btn:
        if name and doctor:
            st.session_state['user_details'] = {
                "name": name,
                "doctor": doctor,
                "description": description,
                "time": time_now
            }
            # Add a rerun to immediately show the menu after saving details
            st.rerun()
            st.success("✅ Details saved! Use the sidebar to select a disease.")
        else:
            st.warning("⚠️ Please enter at least Name and Doctor's details.")
    st.stop()  # stop execution until user enters details

# sidebar for navigation
with st.sidebar:
    # This is the actual clickable menu, and its title is now the main heading.
    selected = option_menu(
        '🏥 Multiple Disease Prediction System', # This title is now the top of your clickable menu
        ['Diabetes Prediction', 'Heart Disease Prediction', 'Parkinsons Prediction'],
        icons=['activity', 'heart', 'person'],
        default_index=0
    )
    # --- Display saved user info in sidebar (only if available) ---
    if 'user_details' in st.session_state and st.session_state['user_details']:
        st.markdown(f"**👤 Name:** {st.session_state['user_details'].get('name', '—')}")
        st.markdown(f"**🧾 Doctor:** {st.session_state['user_details'].get('doctor', '—')}")
        st.markdown(f"**🕒 Time:** {st.session_state['user_details'].get('time', '—')}")
        st.markdown("---")
    else:
        st.info("ℹ️ Please enter your details on the home page to begin.")



# Diabetes Prediction Page
if selected == 'Diabetes Prediction':

    # page title
    st.title('Diabetes Prediction using ML')

    # getting the input data from the user
    col1, col2, col3 = st.columns(3)

    with col1:
        Pregnancies = st.text_input('Number of Pregnancies')

    with col2:
        Glucose = st.text_input('Glucose Level')

    with col3:
        BloodPressure = st.text_input('Blood Pressure value')

    with col1:
        SkinThickness = st.text_input('Skin Thickness value')

    with col2:
        Insulin = st.text_input('Insulin Level')

    with col3:
        BMI = st.text_input('BMI value')

    with col1:
        DiabetesPedigreeFunction = st.text_input('Diabetes Pedigree Function value')

    with col2:
        Age = st.text_input('Age of the Person')

    # code for prediction
    diab_diagnosis = ''

    # creating the button for prediction
    if st.button('diabetes test result'):
        # NOTE: You will get a ValueError here if all inputs are not filled, as text_input returns a string.
        # You would typically convert inputs to float() before passing them to the model.
        # However, per your request, I will not change the data conversion logic.
        diab_prediction = diabetes_model.predict(
            [[Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]]
        )

        if diab_prediction[0] == 1:
            diab_diagnosis = 'The person is diabetic'
        else:
            diab_diagnosis = 'The person is not diabetic'

        st.success(diab_diagnosis)

        # --- 🩺 Prescription / Advice Section for Diabetes ---
        if diab_diagnosis:
            st.markdown("### 🧾 Doctor's Prescription / Advice")
            if 'not diabetic' in diab_diagnosis.lower():
                st.info("✅ Maintain a balanced diet, regular exercise, and routine health checkups.")
            else:
                st.warning("""
                **Prescription:**
                - Follow a low-sugar, high-fiber diet.
                - Take prescribed medication or insulin on time.
                - Monitor blood glucose levels daily.
                - Stay hydrated and avoid processed foods.
                - Exercise at least 30 minutes daily.
                - Schedule follow-up visits with your doctor.
                """)


# Heart Disease Prediction Page
if selected == 'Heart Disease Prediction':

    # page title
    st.title('Heart Disease Prediction using ML')