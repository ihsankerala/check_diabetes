import streamlit as st
from PIL import Image
import pickle


model=pickle.load(open("diabetes_model.save","rb"))
scaler=pickle.load(open("diabetes_scaler.save","rb"))
encoder=pickle.load(open("diabetics_encoder.save","rb"))
encode1=pickle.load(open("diabetics_encoder1.save","rb"))

def navigate_to(page):
    st.session_state.current_page=page
    
if 'current_page' not in st.session_state:
    st.session_state.current_page="Home"

with st.sidebar:
    st.title("navigation")
    
    if st.button("Home"):
        navigate_to("Home")

    if st.button("symtoms"):
        navigate_to("symtoms")

    if st.button("complications"):
        navigate_to("complications")

    if st.button("management and treatment"):
        navigate_to("management and treatment")

    if st.button("prevention"):
        navigate_to("prevention")

    if st.button("check diabetes"):
        navigate_to("check diabetes")

    ##########################

if st.session_state.current_page=="Home":
    st.title("Diabetes Prediction")
    img=Image.open(r"cardiologist-with-heart.png")
    st.image(img,width=500)
    st.write()
    st.write(":point_right: **Diabetes** is a chronic medical condition that occurs when the body either cannot produce enough insulin or cannot effectively use the insulin it produces. Insulin is a hormone that regulates blood sugar levels, and when it is not functioning properly, it can lead to high blood sugar levels, which can cause a range of health problems over time.")
    st.write(":point_right: Glucose is a type of sugar that is the primary source of energy for the body's cells. When we eat food, our body breaks down carbohydrates into glucose, which then enters the bloodstream. Insulin helps to regulate the amount of glucose in the blood by allowing it to enter the cells, where it can be used for energy or stored for later use.")
    st.write(":point_right: Diabetes can lead to a range of complications, including heart disease, kidney disease, nerve damage, and vision loss. It is important for individuals with diabetes to manage their condition through lifestyle changes, medication, and regular monitoring of blood sugar levels.")
    st.write(":point_right: Insulin is a hormone produced by the pancreas that helps regulate blood sugar levels. In people with diabetes, the body either does not produce enough insulin (Type 1 diabetes) or cannot effectively use the insulin it produces (Type 2 diabetes). This can lead to high blood sugar levels, which can cause a range of health problems over time.")
    #################################################################






    ###################################################################





    ########################################################################


elif st.session_state.current_page=="check diabetes":
    st.title("check prediction ")
    
    Gender=st.radio('gender',['Female','Male'])
    gen=encoder.transform([Gender])[0]
    age=st.text_input('Age','text here')

    hypertension=st.radio('hypertension',['yes','no'])
    if hypertension=='yes':
        hypertension=1
    else:
        hypertension=0

    heart_disease=st.radio('heart disease',['yes','no'])
    if heart_disease=='yes':
        heart_disease=1
    else:
        heart_disease=0

    smoking_history=st.selectbox('smoking history',['not current','former','no info','current','ever'])

    smoke_enco=encode1.transform([smoking_history])[0]

    bmi=st.text_input('bmi','text here')
    HbA1c_level=st.text_input('HbA1c level','text here')
    bgl=st.text_input('blood glucose level','text here')

    features=[gen,age,hypertension,heart_disease,smoke_enco,bmi,HbA1c_level,bgl]

    predict=st.button("click")
    if predict:
        pred=model.predict(scaler.transform([features]))

        if pred==1:
            st.header("indicaring the presense of diabetes")

        else:
            st.header(" No diabetes ")