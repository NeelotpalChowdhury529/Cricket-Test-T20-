import streamlit as st
import random
from utils import init_state

init_state()

if not st.session_state.team1:
    st.warning("⚠️ Select teams first!")
    st.stop()

st.title("🪙 Toss")

if "toss_done" not in st.session_state:
    st.session_state.toss_done = False

captain_choice = st.radio("Choose Heads or Tails", ["Heads", "Tails"])

if st.button("Flip Coin"):
    result = random.choice(["Heads", "Tails"])
    st.write(f"Coin Result: **{result}**")

    if result == captain_choice:
        winner = "Team 1 Captain"
    else:
        winner = "Team 2 Captain"

    st.session_state.toss_winner = winner
    st.session_state.toss_done = True

if st.session_state.toss_done:
    st.success(f"{st.session_state.toss_winner} won the toss!")

    decision = st.radio("Choose to", ["Bat", "Bowl"])

    if st.button("Confirm Decision"):
        st.session_state.decision = decision
        st.success("Decision saved!")
        st.success("✅ Teams ready! Go to Toss page →")