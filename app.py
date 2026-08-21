import streamlit as st

st.title("Calculator Application")
st.write("Hello")

number1 = st.number_input("Insert a number",placeholder="Enter your first number")
number2 = st.number_input("Insert a number", placeholder="Enter your second number")
operation = st.selectbox("Select the operation",("Addition", "Subtraction"))

res=st.button("Calculate")
if res:
    if operation == "Addition":
        st.write(number1+number2)
    elif operation == "Subtraction":
        st.write(number1-number2)
    elif operation == "Multiplication":
        st.write(number1*number2)
    elif operation == "Division":
        st.write(number1/number2)