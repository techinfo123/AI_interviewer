import streamlit as st

def coding_panel(problem):
    st.subheader("💻 Coding Round")

    st.markdown("### 🧠 Problem Statement")
    st.info(problem)

    code = st.text_area(
        "Write your solution here:",
        height=250,
        placeholder="Write your code here..."
    )

    col1, col2 = st.columns(2)
    run = col1.button("▶ Run Code")
    submit = col2.button("📤 Submit Solution")

    return code, run, submit
