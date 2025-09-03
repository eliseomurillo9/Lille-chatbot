# app.py (Landing page)
import streamlit as st
import os

# Page config
st.set_page_config(
    page_title="LillIA - Lille City Assistant",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Lille red color
VILLE_RED = "#E30613"

# Path to the logo
logo_path = os.path.join(os.path.dirname(__file__), "static", "Logo_ville_de_Lille.svg")

# Show logo centered

st.image(logo_path, width=180, use_container_width=False)

st.markdown(
    f"""
    <div style="text-align:center; margin-bottom: 30px;">
        <h1 style="color:{VILLE_RED}; font-family:sans-serif;">Welcome to LillIA 🤖</h1>
        <p style="font-size:18px;">Your intelligent assistant for the city of Lille.</p>
    </div>
    """,
    unsafe_allow_html=True
)


# --- Info sections ---
st.markdown("---")  # divider

st.markdown(
    f"""
    <div style="text-align:center; margin-top:30px;">
        <h2 style="color:{VILLE_RED};">Two Modes Available</h2>
        <div style="display:flex; justify-content:center; gap:40px; margin-top:20px;">
            <div style="border:2px solid {VILLE_RED}; border-radius:15px; padding:20px; width:250px;">
                <h3 style="color:{VILLE_RED};">Admin Mode</h3>
                <p>Feed the knowledge base with legal documents and keep LillIA up to date. 
                Perfect for maintaining and expanding the bot's expertise.</p>
            </div>
            <div style="border:2px solid {VILLE_RED}; border-radius:15px; padding:20px; width:250px;">
                <h3 style="color:{VILLE_RED};">Bot Mode</h3>
                <p>Interact with LillIA, the commercial chat assistant. Ask questions and get instant legal guidance based on the knowledge base.</p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

