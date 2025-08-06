# app.py

import streamlit as st
import requests

st.set_page_config(page_title="QA Code Assistant", layout="centered")

st.title("🤖 QA Code Assistant (Free LLM)")
st.markdown("Paste your code below. This AI will analyze and suggest improvements.")

api_key = "045004b556dadfc6c1afe0a2244a6ac893fe043e8665921276c02ec274e8e1d1"

code_input = st.text_area("Your Code", height=300)

if st.button("Analyze Code") and code_input:
    with st.spinner("Analyzing..."):
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

        data = {
            "model": "mistralai/Mistral-7B-Instruct-v0.1",
            "prompt": f"You are a code quality assurance assistant. Review the following code and suggest improvements or debug:\n\n{code_input}\n\nReply in detail.",
            "max_tokens": 512,
            "temperature": 0.7,
            "top_p": 0.9,
        }

        response = requests.post(
            "https://api.together.xyz/v1/completions", headers=headers, json=data
        )

        if response.status_code == 200:
            result = response.json()
            st.subheader("🧠 AI Suggestions:")
            st.write(result["choices"][0]["text"].strip())
        else:
            st.error(f"Error: {response.status_code}")
            st.json(response.json())