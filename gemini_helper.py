import streamlit as st
from google import genai

MODEL = "gemini-3.5-flash-lite"


def ask_gemini(prompt):
    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    response = client.models.generate_content(model=MODEL, contents=prompt)
    return response.text


def make_summary(text):
    prompt = (
        "Summarize these study notes in simple English, using short bullet points. "
        "Use only the information in the notes.\n\n" + text
    )
    return ask_gemini(prompt)