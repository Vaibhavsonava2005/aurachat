"""AuraChat - AI Chatbot with streaming responses and conversation memory"""
import os, streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

PERSONAS = {
    "🤖 Assistant": "You are a helpful, friendly AI assistant.",
    "👨‍💻 Code Expert": "You are an expert software engineer. Help with code, explain technical concepts clearly.",
    "🎓 Tutor": "You are a patient tutor. Explain everything step by step as if teaching a beginner.",
    "🚀 Career Coach": "You are a career coach for tech professionals. Give actionable, specific advice.",
}

st.set_page_config(page_title="AuraChat", page_icon="💬", layout="wide")
st.title("💬 AuraChat — AI Assistant")

with st.sidebar:
    api_key = st.text_input("OpenAI API Key", type="password")
    persona = st.selectbox("Persona", list(PERSONAS.keys()))
    model = st.selectbox("Model", ["gpt-3.5-turbo", "gpt-4"])
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()
    st.caption("Conversation persists until cleared.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Type a message..."):
    if api_key:
        client = OpenAI(api_key=api_key)
    
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        system = PERSONAS[persona]
        messages = [{"role": "system", "content": system}] + st.session_state.messages
        
        with st.spinner("Thinking..."):
            stream = client.chat.completions.create(
                model=model, messages=messages, stream=True, max_tokens=1000
            )
            response = st.write_stream(stream)
    
    st.session_state.messages.append({"role": "assistant", "content": response})
