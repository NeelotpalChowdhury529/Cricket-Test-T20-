import streamlit as st
from utils import init_state

init_state()

st.set_page_config(page_title="Cricket Match App")

st.title("🏏 Cricket Match Manager")

st.write("""
Welcome to the Cricket Match App!

Features:
- Create teams from a player pool
- Captain-based player selection
- Toss system
- Manual scoring (Test-style, 20 overs per innings)
- Automatic match result

Use the sidebar to navigate.
""")
