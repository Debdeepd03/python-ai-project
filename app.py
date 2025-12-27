from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-pro")
chat = model.start_chat(history=[])

def get_gemini_response(question):
    response = chat.send_message(question, stream=True)
    return response

st.set_page_config(page_title="Conversational Chatbot")
st.header("💬 Gemini Conversational Chatbot")

if 'chat_history' not in st.session_state:
    st.session_state['chat_history'] = []

user_input = st.text_input("Ask something:")
submit = st.button("Send")

if submit and user_input:
    response = get_gemini_response(user_input)
    st.session_state['chat_history'].append(("You", user_input))

    st.subheader("Response:")
    for chunk in response:
        st.write(chunk.text)
        st.session_state['chat_history'].append(("Bot", chunk.text))

st.subheader("Chat History")
for role, message in st.session_state['chat_history']:
    st.write(f"**{role}:** {message}")
