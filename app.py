import streamlit as st
from sidebar import render_sidebar

st.set_page_config(page_title="Study Buddy", page_icon="📖", layout="wide")

st.markdown(
    """
    <style>
    .stApp {
        background-color: #FCF6F6;
        color: #3B251E;
    }
    [data-testid="stHeader"] {
        background: transparent;
    }

    /* Top bar */
    .top-nav {
        display: flex;
        align-items: center;
        padding: 0.4rem 0 1.5rem 0;
    }
    .brand-logo {
        display: flex;
        align-items: center;
        gap: 0.55rem;
        font-size: 1.35rem;
        font-weight: 800;
        color: #3B1E1E;
    }
    .brand-badge {
        background: #f3e8ff;
        color: #9333ea;
        border: 1.5px solid #d8b4fe;
        border-radius: 8px;
        padding: 0.15rem 0.45rem;
        font-size: 1rem;
    }

    /* Hero */
    .hero-wrap {
        text-align: center;
        max-width: 780px;
        margin: 1.5rem auto 2.5rem auto;
    }
    .hero-title {
        font-size: 3.6rem;
        font-weight: 800;
        line-height: 1.15;
        color: #1e293b;
        letter-spacing: -0.02em;
    }
    .hero-ai {
        color: #9333ea;
        border-bottom: 4px solid #9333ea;
        display: inline-block;
        line-height: 1.02;
    }
    .hero-subtitle {
        font-size: 1.15rem;
        color: #64748b;
        margin-top: 1.1rem;
        line-height: 1.6;
    }

    /* Button */
    .stButton > button {
        white-space: nowrap !important;
        background-color: #9333ea;
        border: none;
        border-radius: 8px;
        padding: 0.65rem 1.35rem;
        font-weight: 600;
    }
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

    /* Feature cards */
    .feature-card {
        background-color: #ffffff;
        border: 1px solid #eef2f6;
        border-radius: 14px;
        padding: 1.5rem;
        margin-bottom: 1.2rem;
        box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03);
        min-height: 165px;
    }
    .feature-icon {
        width: 38px;
        height: 38px;
        border-radius: 9px;
        background-color: #f3e8ff;
        color: #9333ea;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.15rem;
        margin-bottom: 1rem;
    }
    .feature-title {
        font-size: 1.15rem;
        font-weight: 700;
        color: #1e293b;
        margin-bottom: 0.4rem;
    }
    .feature-desc {
        font-size: 0.95rem;
        color: #64748b;
        line-height: 1.5;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

render_sidebar()

# 1. Top bar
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

# 2. Hero
st.markdown(
    """
    <div class="hero-wrap">
        <div class="hero-title">
            Study smarter, not harder with<br>
            <span class="hero-ai">AI</span>
        </div>
        <div class="hero-subtitle">
            Turn your PDFs, notes, and images into summaries, flashcards,
            quizzes, and answers grounded in your own material.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# 3. Ek hi button
_, btn_col, _ = st.columns([1.8, 2.0, 1.8])
with btn_col:
    if st.button("Start Studying for Free →", use_container_width=True):
        st.switch_page("pages/1_Study.py")

st.markdown("<br>", unsafe_allow_html=True)

# 4. Feature cards (sirf wo jo waqai bane hue hain)
features = [
    ("📄", "Summaries", "Short, clear key points from your notes in seconds."),
    ("🧠", "Flashcards", "AI-generated study cards from your material."),
    ("⚡", "Quizzes", "Multiple-choice quizzes with instant scoring."),
    ("💬", "Ask Your Notes", "Questions answered from your notes, with page numbers."),
]

cols = st.columns(len(features), gap="medium")
for col, (icon, title, desc) in zip(cols, features):
    with col:
        st.markdown(
            f"""
            <div class="feature-card">
                <div class="feature-icon">{icon}</div>
                <div class="feature-title">{title}</div>
                <div class="feature-desc">{desc}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )