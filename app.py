import streamlit as st
import joblib 
import numpy as np


st.title("Salary Prediction APP")

st.divider()

st.write("with this app you can get an estimation about the salary of the company employees ")

Years = st.number_input("Enter the years at company",value =1, step=1, min_value=0)
JobRate = st.number_input("enter the jobrate",value=3 , step=1, min_value=0)


x = [Years , JobRate]

model = joblib.load("linearmodel.pkl")
st.divider()

predict = st.button("Press the button for the salary Prediction")

st.divider()


if predict :
    st.balloons()

    x1= np.array([x])
    prediction = model.predict(x1)[0]

    st.write(f"Salary prediction is {prediction:,.2f}")



else:
    "Please Press the button for making presctions"