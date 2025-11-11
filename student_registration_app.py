import streamlit as st
import pandas as pd
from datetime import datetime
import os

# File to store student data
FILE_NAME = "student_data.csv"

# Initialize CSV file if not exists
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=["Timestamp", "Name", "Age", "Gender", "Email", "Course", "Contact"])
    df.to_csv(FILE_NAME, index=False)

# App Title
st.title("🎓 Student Registration Form")

st.markdown("Please fill in the details below to register as a student.")

# Form input fields
with st.form("registration_form", clear_on_submit=True):
    name = st.text_input("Full Name")
    age = st.number_input("Age", min_value=15, max_value=60)
    gender = st.radio("Gender", ["Male", "Female", "Other"])
    email = st.text_input("Email")
    course = st.selectbox("Select Course", ["B.Sc Computer Science", "B.Com", "B.A", "MBA", "MCA"])
    contact = st.text_input("Contact Number")

    submit_button = st.form_submit_button(label="Submit")

# Process form submission
if submit_button:
    # Read existing data
    df = pd.read_csv(FILE_NAME)
    
    # Check for duplicate (by email)
    if email in df["Email"].values:
        st.warning("⚠️ This email is already registered. Please check your details.")
    else:
        new_data = {
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Name": name,
            "Age": age,
            "Gender": gender,
            "Email": email,
            "Course": course,
            "Contact": contact
        }
        df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
        df.to_csv(FILE_NAME, index=False)
        st.success(f"✅ Registration successful! Welcome, {name}.")
        st.balloons()

# Display Registered Students (optional)
st.subheader("📋 Registered Students")
data = pd.read_csv(FILE_NAME)
st.dataframe(data)
