import io
import numpy as np
import streamlit as st
from google import genai
from pypdf import PdfReader
from gemini_helper import ask_gemini
from pdf_reader import read_file


def embed(texts):
    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    vectors = []
    for i in range(0, len(texts), 100):
        result = client.models.embed_content(
            model="gemini-embedding-001", contents=texts[i:i + 100])
        vectors += [e.values for e in result.embeddings]
    v = np.array(vectors)
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def make_chunks(file):
    if file.name.lower().endswith(".pdf"):
        pages = [p.extract_text() or ""
                 for p in PdfReader(io.BytesIO(file.getvalue())).pages]
    else:
        pages = [read_file(file)]  # TXT ya tasveer: ek hi "safha"
    # har chunk 1000 huroof ka, 200 huroof pichhle se mushtarak
    return [(n, page[i:i + 1000])
            for n, page in enumerate(pages, 1)
            for i in range(0, len(page), 800)
            if page[i:i + 1000].strip()]


def show_qa(file):
    st.subheader("Ask your notes")
    if st.session_state.get("rag_file") != file.file_id:
        st.session_state.pop("index", None)
        st.session_state.rag_file = file.file_id

    question = st.text_input("Your question")
    if st.button("Ask") and question:
        try:
            if "index" not in st.session_state:
                chunks = make_chunks(file)
                st.session_state.index = (chunks, embed([c[1] for c in chunks]))
            chunks, vectors = st.session_state.index
            scores = vectors @ embed([question])[0]
            top = [chunks[i] for i in scores.argsort()[::-1][:3]]
            context = "\n\n".join(f"[Page {n}] {t}" for n, t in top)
            answer = ask_gemini(
                "Answer only from the context and mention the page number. "
                "If the answer is not there, say: Not found in the notes.\n\n"
                f"Context:\n{context}\n\nQuestion: {question}")
            st.write(answer)
            if "Not found" not in answer:
                with st.expander("Sources"):
                    for n, t in top:
                        st.caption(f"Page {n}: {t[:300]}")
        except Exception as e:
            st.error(f"Q&A error: {e}")