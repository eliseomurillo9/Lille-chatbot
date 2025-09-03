import streamlit as st
import pandas as pd
if "history" not in st.session_state:
    st.session_state["history"] = []
if st.session_state.history:
    df = pd.DataFrame([
        {
            "Question": h["question"],
            "Réponse": h["response"],
            "Feedback": "good" if h["feedback"] == 1 else "not good" if h["feedback"] == 0 else "-",
            "Date": h["date"]
        }
        for h in st.session_state.history
    ])
    st.dataframe(df)
else:
    st.info("No feedback yet.")
