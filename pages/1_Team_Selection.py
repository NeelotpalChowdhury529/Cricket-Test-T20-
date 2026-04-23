import streamlit as st
from utils import init_state

init_state()

st.title("👥 Team Selection")

# Initialize session state
if "player_pool" not in st.session_state:
    st.session_state.player_pool = []
if "team1" not in st.session_state:
    st.session_state.team1 = []
if "team2" not in st.session_state:
    st.session_state.team2 = []

# --- Player Pool ---
st.subheader("Enter Player Pool")
players_input = st.text_area("Enter player names (comma separated)")

if st.button("Save Player Pool"):
    st.session_state.player_pool = [p.strip() for p in players_input.split(",") if p.strip()]
    st.success("Player pool saved!")

# --- Captain Selection ---
st.subheader("Select Captains")

if len(st.session_state.player_pool) >= 2:
    captain1 = st.selectbox("Captain Team 1", st.session_state.player_pool)
    captain2 = st.selectbox("Captain Team 2", st.session_state.player_pool)

    if st.button("Confirm Captains"):
        if captain1 != captain2:
            st.session_state.team1 = [captain1]
            st.session_state.team2 = [captain2]
            st.session_state.player_pool.remove(captain1)
            st.session_state.player_pool.remove(captain2)
            st.success("Captains selected!")
        else:
            st.error("Captains must be different!")

# --- Player Draft ---
st.subheader("Draft Players")

turn = st.radio("Select Turn", ["Team 1", "Team 2"])

if st.session_state.player_pool:
    player_choice = st.selectbox("Choose Player", st.session_state.player_pool)

    if st.button("Add Player"):
        if turn == "Team 1":
            st.session_state.team1.append(player_choice)
        else:
            st.session_state.team2.append(player_choice)

        st.session_state.player_pool.remove(player_choice)

# --- Display Teams ---
st.subheader("Teams")

col1, col2 = st.columns(2)

with col1:
    st.write("**Team 1**")
    st.write(st.session_state.team1)

with col2:
    st.write("**Team 2**")
    st.write(st.session_state.team2)

if not st.session_state.player_pool and st.session_state.team1 and st.session_state.team2:
    st.success("All players selected!")
    st.success("✅ Teams ready! Go to Toss page →")