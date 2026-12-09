import json
import streamlit as st
from gemini_helper import ask_gemini


def ask_json(prompt, text):
    reply = ask_gemini(prompt + " Reply with only a JSON array. Use only the notes.\n\n" + text)
    start, end = reply.find("["), reply.rfind("]")
    return json.loads(reply[start:end + 1])


def new_quiz(text):
    try:
        st.session_state.quiz = ask_json(
            'Make 5 multiple choice questions. Each item: {"question": "", '
            '"options": ["", "", "", ""], "answer": "exact text of correct option"}.',
            text,
        )
        st.session_state.submitted = False
        st.session_state.quiz_id += 1  # purane jawab saaf
    except Exception as e:
        st.error(f"Quiz error: {e}")


def show_quiz_and_cards(text):
    # nayi file aaye to purana quiz aur cards hata do
    if st.session_state.get("source") != text:
        st.session_state.source = text
        st.session_state.quiz = []
        st.session_state.cards = []
        st.session_state.submitted = False
        st.session_state.quiz_id = 0

    quiz_tab, card_tab = st.tabs(["Quiz", "Flashcards"])

    with quiz_tab:
        if st.button("Make quiz"):
            new_quiz(text)

        quiz = st.session_state.quiz
        submitted = st.session_state.submitted
        qid = st.session_state.quiz_id

        for i, q in enumerate(quiz):
            choice = st.radio(
                f"{i + 1}. {q['question']}", q["options"], index=None,
                key=f"q{qid}_{i}", disabled=submitted)
            if submitted:
                if choice == q["answer"]:
                    st.success("Correct")
                elif choice:
                    st.error(f"Wrong. Correct answer: {q['answer']}")
                else:
                    st.warning(f"Not answered. Correct answer: {q['answer']}")

        if quiz and not submitted:
            if st.button("Submit quiz"):
                st.session_state.submitted = True
                st.rerun()

        if quiz and submitted:
            score = sum(
                st.session_state.get(f"q{qid}_{i}") == q["answer"]
                for i, q in enumerate(quiz)
            )
            percent = round(score * 100 / len(quiz))
            color = "#22c55e" if percent >= 70 else "#f59e0b" if percent >= 40 else "#ef4444"
            # card ki bulandi = 7.2rem; do button: 3.4 + 0.4 (faasla) + 3.4 = 7.2rem
            st.markdown(
                """
                <style>
                .st-key-retry_btn button, .st-key-next_btn button {
                    height: 3.4rem;
                    min-height: 3.4rem;
                    padding: 0;
                    font-size: 2.15rem;
                    border-radius: 16px;
                }
                .st-key-next_btn { margin-top: -0.6rem; }
                </style>
                """,
                unsafe_allow_html=True,
            )
            card_col, btn_col = st.columns(2, gap="medium", vertical_alignment="top")
            with card_col:
                st.markdown(
                    f"""
                    <div style="background:{color}; border-radius:20px; padding:0.5rem;
                                text-align:center; color:#ffffff; height:7.2rem;
                                box-sizing:border-box; display:flex;
                                flex-direction:column; justify-content:center;
                                text-shadow:0 1px 3px rgba(0,0,0,0.25);">
                        <div style="font-size:1.3rem; font-weight:700;">Result</div>
                        <div style="font-size:2.2rem; font-weight:800; line-height:1.2;">
                            {score} / {len(quiz)}
                        </div>
                        <div style="font-size:1rem;">Grade: {percent}%</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with btn_col:
                if st.button("Retry same Qz", key="retry_btn", use_container_width=True):
                    st.session_state.submitted = False
                    st.session_state.quiz_id += 1
                    st.rerun()
                if st.button("Next Qz", key="next_btn", use_container_width=True):
                    new_quiz(text)
                    st.rerun()

    with card_tab:
        if st.button("Make flashcards"):
            try:
                st.session_state.cards = ask_json(
                    'Make 8 flashcards. Each item: {"front": "", "back": ""}.', text)
            except Exception as e:
                st.error(f"Flashcard error: {e}")
        for card in st.session_state.cards:
            with st.expander(card["front"]):
                st.write(card["back"])