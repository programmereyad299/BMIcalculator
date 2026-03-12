import numpy as np
import streamlit as st
import joblib
from PIL import Image

st.set_page_config(page_title = "BMI Calculator" , page_icon="📟")
st.title("BMI Calculator 📟📊")
st.header("Know Your BMI")
st.title("")

image = Image.open('Screenshot 2026-03-12 143442.png')
st.sidebar.image(image,width=300)
st.sidebar.title("")
st.sidebar.title("")
btn = st.sidebar.button("Calculate")


model = joblib.load('bmimodel.pkl')
sc = joblib.load('bmisc.pkl')
le0 = joblib.load('bmile0.pkl')


bmi0  = st.radio("Gender",["Male","Female"])
st.text("")

bmi1 = st.slider("Height in cm" , 140 , 199)
st.text("")

bmi2 = st.slider("Weight in kg" , 50 , 160)
st.text("")

bmi0 = le0.transform([bmi0])[0]


if btn :
    st.sidebar.title("Calculating 📱🔢 ...")
    input_data = np.array([[bmi0,bmi1,bmi2]])
    input_data = sc.transform(input_data)
    pred = model.predict(input_data)
    if pred == 0:
        pred = "Extremely Weak"
    elif pred == 1:
        pred = "Weak"    
    elif pred == 2:
        pred = "Normal"
    elif pred == 3:
        pred = "Overweight"
    elif pred == 4:
        pred = "Obesity"
    elif pred == 5:
        pred = "Extreme Obesity"
    st.sidebar.info(pred)