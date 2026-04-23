import streamlit as st
from utils import init_state

init_state()

# -------------------------------
# SAFETY CHECK
# -------------------------------
if not st.session_state.team1 or not st.session_state.team2:
    st.warning("⚠️ Please complete Team Selection first!")
    st.stop()

st.title("📊 Test Match Scoring (20 Overs Each Innings)")

# -------------------------------
# INIT STORAGE
# -------------------------------
if "match_data" not in st.session_state:
    st.session_state.match_data = {}

# -------------------------------
# HELPER FUNCTIONS
# -------------------------------
def get_saved(section, field, player=None, default=0):
    data = st.session_state.match_data.get(section, {})
    if player:
        return data.get(field, {}).get(player, default)
    return data.get(field, default)

# 🔥 IMPORTANT FIX → Always use LIVE values
def get_runs(section):
    key = f"{section}_total"
    if key in st.session_state:
        return st.session_state[key]
    return st.session_state.match_data.get(section, {}).get("total_runs", 0)

# -------------------------------
# SECTIONS
# -------------------------------
sections = [
    "Team 1 - 1st Innings Batting",
    "Team 2 - 1st Innings Bowling",

    "Team 2 - 1st Innings Batting",
    "Team 1 - 1st Innings Bowling",

    "Team 1 - 2nd Innings Batting",
    "Team 2 - 2nd Innings Bowling",

    "Team 2 - 2nd Innings Batting",
    "Team 1 - 2nd Innings Bowling",
]

section = st.selectbox("Select Section", sections)

# -------------------------------
# TEAM LOGIC
# -------------------------------
if "Team 1" in section:
    current_team = "Team 1"
    players = st.session_state.team1
else:
    current_team = "Team 2"
    players = st.session_state.team2

# -------------------------------
# 🏏 BATTING
# -------------------------------
if "Batting" in section:

    st.header(f"🏏 {section}")

    total_runs = st.number_input(
        "Total Runs",
        min_value=0,
        value=get_saved(section, "total_runs"),
        key=f"{section}_total"
    )

    batting_stats = {}
    total_batsman_runs = 0

    for p in players:
        runs = st.number_input(
            f"{p} Runs",
            min_value=0,
            value=get_saved(section, "batting", p),
            key=f"{section}_{p}_runs"
        )
        batting_stats[p] = runs
        total_batsman_runs += runs

    wides = total_runs - total_batsman_runs

    st.write(f"📌 Wides (Auto): {wides}")

    # AUTO SAVE
    st.session_state.match_data[section] = {
        "team": current_team,
        "total_runs": total_runs,
        "batting": batting_stats,
        "wides": wides
    }

# -------------------------------
# 🎯 BOWLING
# -------------------------------
if "Bowling" in section:

    st.header(f"🎯 {section}")

    bowling_stats = {}
    total_overs = 0
    total_wickets = 0

    for p in players:
        saved = get_saved(section, "bowling", p, {})

        overs = st.number_input(
            f"{p} Overs (max 5)",
            min_value=0.0,
            max_value=5.0,
            value=saved.get("overs", 0.0),
            key=f"{section}_{p}_overs"
        )

        wickets = st.number_input(
            f"{p} Wickets",
            min_value=0,
            value=saved.get("wickets", 0),
            key=f"{section}_{p}_wk"
        )

        bowling_stats[p] = {"overs": overs, "wickets": wickets}
        total_overs += overs
        total_wickets += wickets

    st.write(f"Total Overs: {total_overs}")
    st.write(f"Total Wickets: {total_wickets}")

    # AUTO SAVE
    st.session_state.match_data[section] = {
        "team": current_team,
        "bowling": bowling_stats,
        "total_overs": total_overs,
        "total_wickets": total_wickets
    }

# ===============================
# 📊 SCOREBOARD DISPLAY (LIVE)
# ===============================
st.header("📋 Match Scoreboard")

sec1 = "Team 1 - 1st Innings Batting"
sec3 = "Team 2 - 1st Innings Batting"
sec5 = "Team 1 - 2nd Innings Batting"
sec7 = "Team 2 - 2nd Innings Batting"

t1_i1 = get_runs(sec1)
t2_i1 = get_runs(sec3)
t1_i2 = get_runs(sec5)
t2_i2 = get_runs(sec7)

# -------------------------------
# 1st INNINGS
# -------------------------------
st.subheader("1️⃣ First Innings")

if t1_i1:
    st.write(f"Team 1: {t1_i1}")
if t2_i1:
    st.write(f"Team 2: {t2_i1}")

if t1_i1 and t2_i1:
    diff = t1_i1 - t2_i1
    if diff > 0:
        st.write(f"➡️ Team 1 leads by {diff}")
    elif diff < 0:
        st.write(f"➡️ Team 2 leads by {abs(diff)}")
    else:
        st.write("➡️ Scores level")

# -------------------------------
# 2nd INNINGS
# -------------------------------
st.subheader("2️⃣ Second Innings")

# Team 1 second innings
if t1_i2:

    st.write("Team 1 - 2nd Innings")

    diff = t1_i1 - t2_i1

    if diff > 0:
        st.write(f"Score: {diff + t1_i2}")
    elif diff < 0:
        trail = abs(diff)
        if t1_i2 < trail:
            st.write(f"Still trailing by {trail - t1_i2}")
        else:
            st.write(f"Now leading by {t1_i2 - trail}")
    else:
        st.write(f"Score: {t1_i2}")

# Target
target = None

if t1_i1 and t2_i1 and t1_i2:
    diff = t1_i1 - t2_i1

    if diff > 0:
        target = diff + t1_i2 + 1
    elif diff < 0:
        trail = abs(diff)
        if t1_i2 < trail:
            target = trail - t1_i2 + 1
        else:
            target = t1_i2 - trail + 1
    else:
        target = t1_i2 + 1

    st.write(f"🎯 Target: {target}")

# Team 2 chase
if t2_i2:
    st.write("Team 2 - 2nd Innings")

    if target:
        if t2_i2 < target:
            st.write(f"Score: {t2_i2}")
            st.write(f"Needs {target - t2_i2}")
        else:
            st.write(f"Score: {t2_i2}")
            st.write("Target achieved!")

# -------------------------------
# 🏆 RESULT (FULLY REACTIVE)
# -------------------------------
if t1_i1 and t2_i1 and t1_i2 and t2_i2:

    st.subheader("🏆 Result")

    team1_total = t1_i1 + t1_i2
    team2_total = t2_i1 + t2_i2

    if team1_total > team2_total:
        st.success(f"Team 1 wins by {team1_total - team2_total} runs")
    elif team2_total > team1_total:
        st.success(f"Team 2 wins by {team2_total - team1_total} runs")
    else:
        st.info("Match Drawn")