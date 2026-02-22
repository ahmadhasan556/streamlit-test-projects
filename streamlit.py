from google import genai
from google.genai import types
import streamlit as st

client = genai.Client(api_key='AIzaSyAToLTleWsuyZZ8S0umVpKI-_mD_pAmNoE')


st.title("Streamlit First App")
st.write("This app demonstrates a conversational agent.")

user_input = st.text_input("Ask anything")
if st.button("Submit"):
    with st.spinner("Agent is thinking..."):
        response = client.models.generate_content(
            model='gemini-2.5-flash', contents=user_input, 
            config=types.GenerateContentConfig(
    system_instruction="You are a P2PClouds ai agent. Who answers related question about our company. We are an softwatre house with 7+ yr exp and 15+ products.."),
        )
    st.write(response.text)

#streamlit run 05-b-Streamlit.py