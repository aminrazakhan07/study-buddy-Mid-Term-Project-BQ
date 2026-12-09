from rag import show_qa
import streamlit as st
from pdf_reader import read_file
from gemini_helper import make_summary
from study_tools import show_quiz_and_cards
from sidebar import render_sidebar


st.set_page_config(
    page_title="Study - Study Buddy",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .stApp {
        background-color: #FFF9F9;
        color: #160B0B;
    }
    [data-testid="stHeader"] {
        background: transparent;
    }
    [data-testid="stToolbar"] button,
    [data-testid="stToolbar"] a,
    [data-testid="stMainMenu"] button {
        color: #3B1E1E !important;
        font-weight: bold !important;
    }
    [data-testid="stDeployButton"] button {
        background-color: #050109 !important;
        color: #ffffff !important;
        border-radius: 8px !important;
    }
    [data-testid="stSidebar"],
    [data-testid="stSidebar"] > div:first-child {
        background-color: #1C0D0D !important;
        border-right: 1px solid #FFFFFF !important;
    }
    [data-testid="stSidebarNav"] {
        display: none;
    }
    [data-testid="stSidebar"] [data-testid="stPageLink"] a {
        padding: 0.55rem 0.75rem !important;
        border-radius: 8px !important;
    }
    [data-testid="stSidebar"] [data-testid="stPageLink"] a p {
        font-size: 1.2rem !important;
        font-weight: 700 !important;
        color: #ffffff !important;
    }
    [data-testid="stSidebar"] [data-testid="stPageLink"] a:hover {
        background-color: #2e1616 !important;
    }
    .top-nav {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.4rem 0 1.2rem 0;
    }
    .brand-logo {
        display: flex;
        align-items: center;
        gap: 0.55rem;
        font-size: 1.35rem;
        font-weight: 900;
        color: #8C31E2;
    }
    .brand-badge {
        background: #FFFFFF;
        color: #11A926;
        border: 1.5px solid #FEC4B4;
        border-radius: 8px;
        padding: 0.15rem 0.45rem;
        font-size: 1rem;
    }
    .hero-wrap {
        text-align: center;
        max-width: 720px;
        margin: 0.8rem auto 2rem auto;
    }
    .hero-title {
        font-size: 3.1rem;
        font-weight: 800;
        line-height: 1.15;
        color: #010000;
        letter-spacing: -0.02em;
    }
    .hero-ai {
        color: #9333ea;
        border-bottom: 4px solid #9333ea;
        display: inline-block;
        line-height: 1.02;
    }
    .hero-subtitle {
        font-size: 1.08rem;
        color: #2A0202;
        margin-top: 0.9rem;
        line-height: 1.6;
    }
    [data-testid="stFileUploader"] label p {
        font-size: 1.15rem !important;
        font-weight: 700 !important;
        color: #1e293b !important;
    }
    [data-testid="stFileUploader"] section {
        background-color: #9333EA !important;
        border: 1.5px dashed #FFFEFE !important;
        border-radius: 14px !important;
        padding: 1.8rem !important;
        box-shadow: 0 2px 10px rgba(16, 255, 68, 0.03);
    }
    [data-testid="stFileUploader"] section button,
    [data-testid="stFileUploader"] [data-testid="stBaseButton-secondary"] {
        background-color: #ffffff !important;
        color: #000000 !important;
        border: 1px solid #d1d5db !important;
        font-weight: 600 !important;
    }
    [data-testid="stFileUploader"] section button *,
    [data-testid="stFileUploader"] [data-testid="stBaseButton-secondary"] * {
        color: #000000 !important;
        fill: #000000 !important;
        stroke: #000000 !important;
    }
    [data-testid="stFileUploader"] section button:hover,
    [data-testid="stFileUploader"] [data-testid="stBaseButton-secondary"]:hover {
        background-color: #f3f4f6 !important;
        color: #000000 !important;
    }
    .stButton > button {
        background-color: #9333ea;
        color: #ffffff;
        border: none;
        border-radius: 8px;
        padding: 0.65rem 1.4rem;
        font-weight: 600;
        font-size: 1rem;
    }
    .stButton > button:hover {
        background-color: #7e22ce;
        color: #DADADA;
    }
    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #ffffff;
        border: 1px solid #e2e8f0 !important;
        border-radius: 14px !important;
        padding: 1.2rem 1.4rem;
        margin-top: 1.2rem;
        box-shadow: 0 4px 16px rgba(42, 15, 15, 0.04);
        color: #3B1E1E;
    }
    [data-testid="stVerticalBlockBorderWrapper"] h3,
    [data-testid="stVerticalBlockBorderWrapper"] p,
    [data-testid="stVerticalBlockBorderWrapper"] li {
        color: #3B1E1E !important;
    }


    [data-testid="stFileUploaderDeleteBtn"] * {
    stroke: none !important;
}
/* After visit button styles */
.stButton > button,
.stButton > button * {
    color: #ffffff !important;
}
.stButton > button:hover,
.stButton > button:focus,
.stButton > button:focus:not(:active),
.stButton > button:active {
    background-color: #7e22ce !important;
    border-color: #7e22ce !important;
    color: #ffffff !important;
}

    </style>
    """,
    unsafe_allow_html=True,
)

# Sidebar Navigation with Icons
render_sidebar()


st.markdown(
    """
    <div class="top-nav">
        <div class="brand-logo">
            <span class="brand-badge">📖</span>
            <span>Study Buddy</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-wrap">
        <div class="hero-title">
            Study Workspace powered by <span class="hero-ai">AI</span>
        </div>
        <div class="hero-subtitle">
            Upload your PDF or TXT notes below and generate clear, structured summaries in seconds.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

if "summary" not in st.session_state:
    st.session_state.summary = None
if "uploaded_name" not in st.session_state:
    st.session_state.uploaded_name = None

_, center_col, _ = st.columns([1, 2.4, 1])

extracted_text = None

with center_col:
    file = st.file_uploader("Upload your notes", type=["pdf", "txt", "png", "jpg", "jpeg"])

    if file:
        if st.session_state.uploaded_name != file.name:
            st.session_state.summary = None
            st.session_state.uploaded_name = file.name

        extracted_text = read_file(file)
        if not extracted_text:
            st.error("No text found. This may be a scanned PDF.")
        elif st.button("Make summary →", use_container_width=True):
            try:
                with st.spinner("Making summary..."):
                    st.session_state.summary = make_summary(extracted_text)
            except Exception as e:
                st.error(f"Gemini error: {e}")

    if st.session_state.summary:
        with st.container(border=True):
            st.subheader("📄 Summary")
            st.markdown(st.session_state.summary)

if extracted_text:
    show_quiz_and_cards(extracted_text)
    show_qa(file)