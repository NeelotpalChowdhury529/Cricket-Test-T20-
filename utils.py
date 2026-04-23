import streamlit as st

def init_state():
    defaults = {
        "player_pool": [],
        "team1": [],
        "team2": [],
        "captain1": "",
        "captain2": "",
        "toss_winner": "",
        "decision": "",
        "innings": {
            "team1_runs": 0,
            "team2_runs": 0,
            "team1_players": {},
            "team2_players": {},
        }
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value