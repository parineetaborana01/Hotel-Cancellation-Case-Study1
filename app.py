import streamlit as st
st.title('Calculate Your BMI')

wt=st.number_input('Enter Your Weight in Kgs:')
h=st.number_input('Enter your height in M:')
if h==0:
    bmi=0
else:        
  bmi=wt/h**2
st.success(f'Your BMI is {bmi} KG/cm^2')