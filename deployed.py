import numpy as np
import pandas as pd
import streamlit as st
import joblib 

# Lets Load all the instances required over here

with open ('transformer.joblib','rb') as file:
    transformer=joblib.load(file)

# Lets load the model
with open ('final_model.joblib','rb') as file:
    model=joblib.load(file)
 
st.title('INN HOTEL GROUP')
st.header(':blue[This application will predict the chances of booking cancellations]')

# Lets Take input from USer
amnth= st.slider('select the month or arrival',min_value=1,max_value=12)
wkd_lambda=(lambda x:0 if x=='Mon'else
            1 if x=='Tue' else
            2 if x=='wed' else
            3 if x=='Thurs' else
            4 if x=='fri' else
            5 if x=='Sat' else 6
           )
awkd=wkd_lambda(st.selectbox('select Your Weekday of arrival',['Mon','Tue','wed','Thrus','fri','Sat','Sun']))
dwkd=wkd_lambda(st.selectbox('select Your Weekday of Departure',['Mon','Tue','wed','Thrus','fri','Sat','Sun']))

wkend=st.number_input('Enter How many weekand Nights are there in Stay')
wk=st.number_input('Enter How many week Nights are there in Stay')

totn=wkend+wk
mkt = (lambda x:0 if x == 'offline' else 1)(st.selectbox('Mode of Booking',['Online','Offline']))
lt=st.number_input('how many days prior the booking was made',min_value=0)
price = st.number_input('what is the average price per room',min_value=0)
adults= st.number_input('How many adults members in booking',min_value=0)
spcl=st.selectbox('Select the number of special request',[0,1,2,3,4,5])
park=(lambda x:0 if x=='No' else 1)(st.selectbox('Does guest need parking space?',['Yes','No']))

# Transform the Data

lt_t,price_t=transformer.transform([[lt,price]])[0]

# Create the input list
input_list = [lt_t,spcl,price_t,adults,wkend,park,wk,mkt,amnth,awkd,totn,dwkd]

# Make Prediction
prediction=model.predict_proba([input_list])[:,1][0]


# Lets show the Probability
if st.button('Predict'):
    st.success(f'Cancellation Chances : {round(prediction,4)*100}%')