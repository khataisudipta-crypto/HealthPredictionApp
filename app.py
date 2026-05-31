import sqlite3
import pandas as pd
import streamlit as st
from prediction import predict
import re
from datetime import date

st.title("Health Prediction Application")

name = st.text_input("Full Name")

dob = st.date_input("Date of Birth")

email = st.text_input("Email Address")

glucose = st.number_input("Glucose")

haemoglobin = st.number_input("Haemoglobin")

cholesterol = st.number_input("Cholesterol")
patient_id = st.number_input(
    "Patient ID",
    min_value=1,
    step=1
)

if email and not re.match(r"[^@]+@[^@]+\.[^@]+", email):
    st.error("Invalid Email Address")

st.write("Selected DOB:", dob)
st.write("Today's Date:", date.today())

#if dob > date.today():
    #st.error("Date of Birth cannot be in the future")

if st.button("Save"):

    remarks = predict(
        glucose,
        haemoglobin,
        cholesterol
    )

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO patients
    (name,dob,email,glucose,haemoglobin,cholesterol,remarks)
    VALUES (?,?,?,?,?,?,?)
   """,
   (
     name,
     str(dob),
     email,
     glucose,
     haemoglobin,
     cholesterol,
     remarks
  ))
    conn.commit()
    conn.close()

    st.success("Record Saved Successfully")

    st.write("Prediction:", remarks)
    
if st.button("View Records"):

    conn = sqlite3.connect("database.db")

    df = pd.read_sql(
        "SELECT * FROM patients",
        conn
    )

    st.dataframe(df)

    conn.close()

if st.button("Update Record"):

    remarks = predict(
        glucose,
        haemoglobin,
        cholesterol
    )

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    cursor.execute("""
    UPDATE patients
    SET
        name=?,
        dob=?,
        email=?,
        glucose=?,
        haemoglobin=?,
        cholesterol=?,
        remarks=?
    WHERE id=?
    """,
    (
        name,
        str(dob),
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks,
        patient_id
    ))

    conn.commit()
    conn.close()

    st.success("Record Updated Successfully")

if st.button("Delete Record"):

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM patients WHERE id=?",
        (patient_id,)
    )

    conn.commit()

    conn.close()

    st.success("Record Deleted Successfully")