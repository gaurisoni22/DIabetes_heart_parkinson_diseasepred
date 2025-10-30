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
if not st.session_state['user_details']:
    st.title("👋 Welcome to Multiple Disease Prediction System")
    st.subheader("Please fill in your details before proceeding")

    with st.form("user_details_form"):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Patient Name")
            gender = st.selectbox("Gender", ["Select", "Male", "Female", "Other"])
            age = st.number_input("Age", min_value=0, max_value=120, step=1)
        with col2:
            doctor = st.text_input("Doctor's Name")
            contact = st.text_input("Contact Number", max_chars=10)
            time_now = st.text_input("Date", datetime.now().strftime("%Y-%m-%d"))
        
        description = st.text_area("Describe your Symptoms or Condition", height=120)
        submit_btn = st.form_submit_button("💾 Save and Continue")

    if submit_btn:
        if name and gender != "Select" and doctor and contact:
            st.session_state['user_details'] = {
                "name": name,
                "gender": gender,
                "age": age,
                "doctor": doctor,
                "contact": contact,
                "description": description,
                "time": time_now
            }
            st.success("✅ Details saved! Use the sidebar to select a disease.")
            st.rerun()  # Refresh UI to show sidebar content
        else:
            st.warning("⚠️ Please fill in all mandatory fields (Name, Gender, Doctor, Contact).")
    st.stop()  # stop execution until user enters details

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    selected = option_menu(
        '🏥 Multiple Disease Prediction System',
        ['Diabetes Prediction', 'Heart Disease Prediction', 'Parkinsons Prediction'],
        icons=['activity', 'heart', 'person'],
        default_index=0
    )

    # --- Display saved user info ---
    if st.session_state['user_details']:
        user = st.session_state['user_details']
        st.markdown(f"**👤 Name:** {user['name']}")
        st.markdown(f"**🚻 Gender:** {user['gender']}")
        st.markdown(f"**🎂 Age:** {user['age']}")
        st.markdown(f"**🧾 Doctor:** {user['doctor']}")
        st.markdown(f"**📞 Contact:** {user['contact']}")
        st.markdown(f"**🕒 Date:** {user['time']}")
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