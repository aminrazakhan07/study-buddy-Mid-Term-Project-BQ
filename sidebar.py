import streamlit as st


def render_sidebar():
    st.markdown(
        """
        <style>
        [data-testid="stSidebarNav"] { display: none; }
        [data-testid="stSidebar"],
        [data-testid="stSidebar"] > div:first-child {
            background-color: #1C0D0D !important;
        }
        [data-testid="stSidebar"] [data-testid="stPageLink"] a {
            padding: 0.55rem 0.75rem !important;
            border-radius: 8px !important;
        }
        [data-testid="stSidebar"] [data-testid="stPageLink"] a:hover {
            background-color: #2e1616 !important;
        }
        [data-testid="stSidebar"] [data-testid="stPageLink"] a p {
            font-size: 1.2rem !important;
            font-weight: 700 !important;
            color: #ffffff !important;
        }
        /* band sidebar ko kholne wala teer: kala */
        [data-testid="stExpandSidebarButton"],
        [data-testid="stExpandSidebarButton"] *,
        [data-testid="stSidebarCollapsedControl"] *,
        [data-testid="collapsedControl"] * {
            color: #000000 !important;
        }
        /* khule sidebar ke andar wala teer: safed */
        [data-testid="stSidebarCollapseButton"] * {
            color: #ffffff !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    with st.sidebar:
        st.page_link("app.py", label="Home", icon="🏠")
        st.page_link("pages/1_Study.py", label="Study", icon="📚")