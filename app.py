import streamlit as st

st.title("BACKBOOK")

fname = st.text_input("First Name")
lname = st.text_input("Last Name")
age = st.text_input("Age")
gender = st.text_input("Gender")
nation = st.text_input("Nation")
school = st.text_input("School Name")
student_id = st.text_input("Student ID")
grade = st.text_input("Grade")
address = st.text_input("Address")
tel = st.text_input("Tel")

if st.button("Submit"):

    with open(r"D:\BasicPython_Phupha\data.txt", "a") as file:

        file.write(f"First Name: {fname}\n")
        file.write(f"Last Name: {lname}\n")
        file.write(f"Age: {age}\n")
        file.write(f"Gender: {gender}\n")
        file.write(f"Nation: {nation}\n")
        file.write(f"School: {school}\n")
        file.write(f"Student ID: {student_id}\n")
        file.write(f"Grade: {grade}\n")
        file.write(f"Address: {address}\n")
        file.write(f"Tel: {tel}\n")
        file.write("---------------------\n")

    st.success("Complete!!!")