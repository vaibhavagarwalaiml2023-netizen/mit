import streamlit as st

st.title("kindly add city and age")
age=st.slider("Enter your age:",0,100,)
city=st.selection("Enter your city:",["delhi","mumbai","chennai","kolkata"])

if st.button("Submit"):
    st.write("Your age is", age)
    st.write("You live in", city)