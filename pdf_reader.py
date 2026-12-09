import io
import streamlit as st
from google import genai
from google.genai import types
from pypdf import PdfReader
from gemini_helper import MODEL

IMAGE_TYPES = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}


@st.cache_data(show_spinner="Tasveer se text nikala ja raha hai...")
def _image_to_text(data, mime):
    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    response = client.models.generate_content(
        model=MODEL,
        contents=[
            types.Part.from_bytes(data=data, mime_type=mime),
            "Extract all the text from this image exactly as written. "
            "Reply with the text only. If there is no readable text, reply with nothing.",
        ],
    )
    return (response.text or "").strip()


def read_file(file):
    """PDF, TXT ya tasveer (PNG/JPG) se text nikalta hai."""
    data = file.getvalue()
    ext = file.name.lower().rsplit(".", 1)[-1]
    if ext == "pdf":
        pages = [p.extract_text() or "" for p in PdfReader(io.BytesIO(data)).pages]
        return "\n".join(pages).strip()
    if ext in IMAGE_TYPES:
        return _image_to_text(data, IMAGE_TYPES[ext])
    return data.decode("utf-8", errors="ignore").strip()