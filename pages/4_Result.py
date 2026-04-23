import streamlit as st
from utils import init_state

init_state()

st.title("🏆 Match Result & Awards")

# -------------------------------
# SAFETY CHECK
# -------------------------------
if "match_data" not in st.session_state or not st.session_state.match_data:
    st.warning("⚠️ No match data available!")
    st.stop()

# -------------------------------
# HELPERS
# -------------------------------
def get_runs(section):
    key = f"{section}_total"
    if key in st.session_state:
        return st.session_state[key]
    return st.session_state.match_data.get(section, {}).get("total_runs", 0)

def get_batting(section):
    return st.session_state.match_data.get(section, {}).get("batting", {})

def get_bowling(section):
    return st.session_state.match_data.get(section, {}).get("bowling", {})

# -------------------------------
# SECTION NAMES
# -------------------------------
sec1 = "Team 1 - 1st Innings Batting"
sec3 = "Team 2 - 1st Innings Batting"
sec5 = "Team 1 - 2nd Innings Batting"
sec7 = "Team 2 - 2nd Innings Batting"

sec2 = "Team 2 - 1st Innings Bowling"
sec4 = "Team 1 - 1st Innings Bowling"
sec6 = "Team 2 - 2nd Innings Bowling"
sec8 = "Team 1 - 2nd Innings Bowling"

# -------------------------------
# TOTAL SCORES
# -------------------------------
t1_total = get_runs(sec1) + get_runs(sec5)
t2_total = get_runs(sec3) + get_runs(sec7)

# -------------------------------
# 🏆 WINNER
# -------------------------------
st.header("🏆 Match Result")

if t1_total and t2_total:

    if t1_total > t2_total:
        st.success(f"Team 1 wins by {t1_total - t2_total} runs")
    elif t2_total > t1_total:
        st.success(f"Team 2 wins by {t2_total - t1_total} runs")
    else:
        st.info("Match Drawn")

else:
    st.warning("⚠️ Match not completed yet")

# -------------------------------
# 📊 PLAYER AGGREGATION
# -------------------------------
total_runs_player = {}
total_wickets_player = {}

# --- Batting aggregation ---
for sec in [sec1, sec3, sec5, sec7]:
    batting = get_batting(sec)
    for player, runs in batting.items():
        total_runs_player[player] = total_runs_player.get(player, 0) + runs

# --- Bowling aggregation ---
for sec in [sec2, sec4, sec6, sec8]:
    bowling = get_bowling(sec)
    for player, data in bowling.items():
        wickets = data.get("wickets", 0)
        total_wickets_player[player] = total_wickets_player.get(player, 0) + wickets

# -------------------------------
# 🥇 HIGHEST RUN SCORER
# -------------------------------
st.header("🥇 Top Performers")

if total_runs_player:
    top_batsman = max(total_runs_player, key=total_runs_player.get)
    st.write(f"🏏 Highest Run Scorer: **{top_batsman}** ({total_runs_player[top_batsman]} runs)")
else:
    st.write("No batting data yet")

# -------------------------------
# 🎯 HIGHEST WICKET TAKER
# -------------------------------
if total_wickets_player:
    top_bowler = max(total_wickets_player, key=total_wickets_player.get)
    st.write(f"🎯 Highest Wicket Taker: **{top_bowler}** ({total_wickets_player[top_bowler]} wickets)")
else:
    st.write("No bowling data yet")

# -------------------------------
# 📋 FULL SCORE SUMMARY
# -------------------------------
st.header("📋 Match Summary")

st.write(f"Team 1 Total: {t1_total}")
st.write(f"Team 2 Total: {t2_total}")