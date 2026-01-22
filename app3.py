import streamlit as st

st.title("Calculator")

num1 = st.number_input("Enter first number:")
num2 = st.number_input("Enter second number:")

operations = st.selectbox("choose operation", ["Addition", "Subtraction", "Multiplication", "Division"])

if st.button("Calculator"):
    if operations == "Addition":
        result = num1 + num2
    elif operations == "Subtraction":
        result = num1 - num2
    elif operations == "Multiplication":
        result = num1 * num2
    elif operations == "Division":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Division by zero"
    st.write("The result is:", result)